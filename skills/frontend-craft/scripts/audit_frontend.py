#!/usr/bin/env python3
"""
Frontend Craft — Zero-Dependency Static Quality Auditor
Scans HTML, CSS, SCSS, JS, JSX, TS, TSX, Vue, Svelte files for mechanical
UI/Layout/Typography/Motion/A11y/Anti-Slop defects and prints a structured
scorecard (Markdown or JSON).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List, Dict, Iterable

SUPPORTED_EXTS = {".html", ".htm", ".css", ".scss", ".less", ".jsx", ".tsx", ".vue", ".svelte"}
SKIP_DIRS = {
    "node_modules", ".git", "dist", "build", ".next", ".nuxt", ".output",
    "coverage", ".cache", ".turbo", ".svelte-kit", "__pycache__", "vendor",
}
TOKEN_FILE_HINTS = ("token", "theme", "variable", "palette", "tailwind.config", "globals.css")

# Unicode emoji block (symbols/pictographs/emoticons/transport)
EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F64F"
    "\U0001F680-\U0001F6FF"
    "\U0001F900-\U0001F9FF"
    "\U00002600-\U000027BF"
    "]"
)


@dataclass
class Finding:
    severity: str       # P0, P1, P2, P3
    category: str       # Visual, Layout, Typography, Color, Motion, A11y
    rule: str
    file: str
    line: int
    snippet: str
    fix: str


def iter_files(targets: List[str]) -> Iterable[Path]:
    for t in targets:
        p = Path(t)
        if not p.exists():
            print(f"[warn] Path not found: {t}", file=sys.stderr)
            continue
        if p.is_file():
            if p.suffix.lower() in SUPPORTED_EXTS:
                yield p
        else:
            for root, dirs, files in os.walk(p):
                dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
                for name in sorted(files):
                    fp = Path(root) / name
                    if fp.suffix.lower() in SUPPORTED_EXTS:
                        yield fp


def is_comment_line(line: str) -> bool:
    s = line.strip()
    return s.startswith("//") or s.startswith("/*") or s.startswith("*") or s.startswith("<!--")


def short_snippet(line: str, max_len: int = 96) -> str:
    s = " ".join(line.strip().split())
    return s if len(s) <= max_len else s[: max_len - 1] + "…"


MOBILE_SIGNAL_RE = re.compile(
    r"viewport-fit\s*=\s*cover|safe-area-inset|100dvh|\bh-dvh\b|\bmin-h-dvh\b|"
    r"max-width\s*:\s*[3-7]\d{2}px|\b(sm|md):|touch-action\s*:",
    re.IGNORECASE,
)


def detect_scope(files: List[Path]) -> str:
    for fp in files:
        try:
            text = fp.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        if MOBILE_SIGNAL_RE.search(text):
            return "responsive"
    return "desktop"


def audit_file(path: Path, base_dir: Path, include_mobile: bool = True) -> List[Finding]:
    findings: List[Finding] = []
    try:
        content = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return findings

    rel = str(path.relative_to(base_dir)) if path.is_relative_to(base_dir) else str(path)
    ext = path.suffix.lower()
    is_style = ext in {".css", ".scss", ".less"}
    is_markup = ext in {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte"}
    is_token_file = any(h in path.name.lower() for h in TOKEN_FILE_HINTS)

    lines = content.splitlines()
    raw_hex_lines: List[int] = []
    has_animation_or_transition = False
    has_reduced_motion = "prefers-reduced-motion" in content
    has_focus_visible = "focus-visible" in content

    for idx, line in enumerate(lines, start=1):
        if is_comment_line(line):
            continue
        low = line.lower()

        # --- A11y / Viewport P0s ---
        if re.search(r"user-scalable\s*=\s*(no|0)|maximum-scale\s*=\s*1(\.0)?\b", low):
            findings.append(Finding(
                "P0", "A11y", "viewport-zoom-locked", rel, idx, short_snippet(line),
                "移除 user-scalable=no / maximum-scale=1，允许用户双指缩放（WCAG 1.4.4）"
            ))

        if re.search(r"outline\s*:\s*(none|0)\b", low) and "focus-visible" not in low and not has_focus_visible:
            findings.append(Finding(
                "P0", "A11y", "outline-none-without-focus-visible", rel, idx, short_snippet(line),
                "不要直接隐藏焦点环；改用 :focus-visible 提供清晰的 2px 品牌色外环"
            ))

        if is_markup and re.search(r"<(div|span)\b[^>]*\b(onClick|@click|v-on:click)\s*=", line):
            if not re.search(r'\brole\s*=\s*["\']button["\']|\btabIndex|\btabindex', line):
                findings.append(Finding(
                    "P1", "A11y", "clickable-non-semantic-element", rel, idx, short_snippet(line),
                    "优先使用原生 <button type=\"button\"> 或 <a>；若必须用 div/span，需补齐 role、tabIndex 与键盘 Enter/Space 监听"
                ))

        if is_markup and re.search(r"<img\b(?![^>]*\balt\s*=)[^>]*>", line, re.IGNORECASE):
            findings.append(Finding(
                "P1", "A11y", "img-missing-alt", rel, idx, short_snippet(line),
                "为有意义的图片添加描述性 alt；纯装饰图片设置 alt=\"\""
            ))

        if is_markup and re.search(r"<img\b", line, re.IGNORECASE):
            has_dims = bool(re.search(r"\b(width|height)\s*=|aspect-|aspect-ratio|\bfill\b", line, re.IGNORECASE))
            if not has_dims:
                findings.append(Finding(
                    "P2", "Motion", "img-missing-dimensions-cls", rel, idx, short_snippet(line),
                    "为 <img> 声明 width/height 或 aspect-ratio，防止图片加载导致 CLS 布局抖动"
                ))

        # --- Layout & Responsive Traps ---
        if re.search(r"\bwidth\s*:\s*100vw\b|\bw-\[100vw\]|\bw-screen\b", low):
            findings.append(Finding(
                "P1", "Layout", "full-width-100vw", rel, idx, short_snippet(line),
                "改用 width: 100%（或 w-full）；100vw 包含桌面滚动条宽度，极易触发横向滚动条"
            ))

        if include_mobile and re.search(r"\b(min-)?height\s*:\s*100vh\b|\bh-screen\b|\bmin-h-screen\b", low):
            if "dvh" not in low and "svh" not in low:
                findings.append(Finding(
                    "P2", "Layout", "viewport-100vh-mobile", rel, idx, short_snippet(line),
                    "移动端全屏容器优先改用 100dvh（Tailwind: h-dvh / min-h-dvh），防止手机地址栏遮挡底部操作"
                ))

        if re.search(r"overflow-x\s*:\s*hidden\b|\boverflow-x-hidden\b", low):
            findings.append(Finding(
                "P2", "Layout", "overflow-x-hidden-bandaid", rel, idx, short_snippet(line),
                "核查是否用 overflow-x: hidden 掩盖溢出（且会破坏内部 position: sticky）；优先修复子项 min-width: 0 / minmax(0, 1fr)"
            ))

        if include_mobile and re.search(r"env\(\s*safe-area-inset-", low) and is_markup and "viewport-fit=cover" not in content:
            findings.append(Finding(
                "P1", "Layout", "safe-area-without-viewport-fit", rel, idx, short_snippet(line),
                "在 <meta name=\"viewport\"> 中补充 viewport-fit=cover，否则 env(safe-area-inset-*) 恒为 0"
            ))

        # --- Motion & Frame Budget ---
        if re.search(r"\btransition(-property)?\s*:\s*all\b|\btransition-all\b", low):
            has_animation_or_transition = True
            findings.append(Finding(
                "P1", "Motion", "transition-all-banned", rel, idx, short_snippet(line),
                "禁止 transition: all；显式列出需要过渡的属性（如 transform, opacity, background-color）"
            ))
        elif re.search(r"\b(transition|animation|@keyframes)\b", low):
            has_animation_or_transition = True

        if re.search(r"transition[^;]*\b(width|height|top|left|right|bottom|margin|padding)\b", low):
            findings.append(Finding(
                "P1", "Motion", "animating-layout-property", rel, idx, short_snippet(line),
                "避免过渡布局属性（width/height/top/left/margin/padding），改用 transform (translate/scale) 与 opacity"
            ))

        if re.search(r"\bscale\(\s*0(\.0+)?\s*\)|\bscale-0\b", low):
            findings.append(Finding(
                "P2", "Motion", "animate-from-scale-zero", rel, idx, short_snippet(line),
                "不要从 scale(0) 凭空弹出；改为 scale(0.95) + opacity: 0 入场更自然"
            ))

        if re.search(r"transition[^;]*\bease-in\b|\bease-in\b(?!-out)", low) and ("transition" in low or "duration" in low):
            findings.append(Finding(
                "P2", "Motion", "ui-ease-in-sluggish", rel, idx, short_snippet(line),
                "UI 交互慎用 ease-in（起手慢显迟钝）；改用强张力 ease-out（cubic-bezier(0.23, 1, 0.32, 1)）"
            ))

        # --- Typography & CJK ---
        if re.search(r"\bline-height\s*:\s*\d+(\.\d+)?(px|rem|em)\b", low):
            findings.append(Finding(
                "P2", "Typography", "line-height-with-unit", rel, idx, short_snippet(line),
                "改用无单位 line-height（如中文正文 1.7、英文 1.55、标题 1.25），确保随字号缩放"
            ))

        if re.search(r"\bletter-spacing\s*:\s*-?\d+(\.\d+)?px\b", low):
            findings.append(Finding(
                "P3", "Typography", "letter-spacing-in-px", rel, idx, short_snippet(line),
                "字距建议改用 em 单位（如 -0.015em），随字号同比例缩放"
            ))

        if re.search(r"text-align\s*:\s*justify\b|\btext-justify\b", low):
            findings.append(Finding(
                "P2", "Typography", "text-align-justify-in-ui", rel, idx, short_snippet(line),
                "应用界面避免 text-align: justify（易产生松散词缝）；改为 text-align: start"
            ))

        if re.search(r"user-select\s*:\s*none\b|\bselect-none\b", low) and re.search(r"(body|html|main|article|p\b|prose)", low):
            findings.append(Finding(
                "P2", "Typography", "user-select-none-on-content", rel, idx, short_snippet(line),
                "不要在页面根节点或正文区域禁用文本选择，仅用于拖拽/手势控件"
            ))

        if include_mobile and is_markup and re.search(r"<(input|textarea|select)\b", line, re.IGNORECASE):
            if re.search(r"\btext-(xs|sm)\b|font-size\s*:\s*(1[0-5])px", low) and "sm:text-" not in low and "md:text-" not in low:
                findings.append(Finding(
                    "P1", "Typography", "mobile-input-below-16px", rel, idx, short_snippet(line),
                    "移动端输入框字号 < 16px 会触发 iOS Safari 自动放大；改为 text-base sm:text-sm（至少移动端 16px）"
                ))

        # --- Visual Craft & Anti-Slop ---
        if re.search(r"bg-clip-text|background-clip\s*:\s*text", low):
            findings.append(Finding(
                "P2", "Visual", "gradient-text-slop", rel, idx, short_snippet(line),
                "谨慎使用渐变文字（高频 AI 塑料感特征）；优先用字号、字重与留白建立标题层次"
            ))

        if is_markup and re.search(r"<(button|a|nav|li|span)[^>]*>", line) and EMOJI_RE.search(line):
            # Ignore obvious prose paragraphs unless inside button/nav/icon slot
            if re.search(r"<(button|nav)\b|icon|badge|menu|tab", low):
                findings.append(Finding(
                    "P2", "Visual", "emoji-used-as-ui-icon", rel, idx, short_snippet(line),
                    "避免用 Emoji 充当系统导航/按钮图标；改用统一描边的矢量 SVG 图标库（如 Lucide）并设 currentColor"
                ))

        if is_markup and re.search(r"<(path|circle|rect|line|polyline|polygon)\b[^>]*\b(fill|stroke)\s*=\s*[\"']#[0-9a-fA-F]{3,8}[\"']", line):
            findings.append(Finding(
                "P3", "Visual", "svg-hardcoded-color", rel, idx, short_snippet(line),
                "功能性 SVG 图标建议用 fill/stroke=\"currentColor\"，以便自动跟随主题色与交互态变化"
            ))

        # Collect hardcoded hex colors outside token files
        if not is_token_file and (is_style or is_markup):
            if not re.search(r"href\s*=|#[a-zA-Z_-]+\s*\{", line):
                hex_matches = re.findall(r"(?<![&\w])#[0-9a-fA-F]{3,8}\b", line)
                for _ in hex_matches:
                    raw_hex_lines.append(idx)

    # File-level checks
    if has_animation_or_transition and is_style and not has_reduced_motion and not is_token_file:
        findings.append(Finding(
            "P2", "A11y", "missing-prefers-reduced-motion", rel, 1,
            "Stylesheet defines animations/transitions without prefers-reduced-motion",
            "添加 @media (prefers-reduced-motion: reduce) 为晕动症用户提供平滑降级"
        ))

    if len(raw_hex_lines) >= 6:
        sample_lines = ", ".join(str(n) for n in raw_hex_lines[:5])
        findings.append(Finding(
            "P1", "Color", "systemic-hardcoded-colors", rel, raw_hex_lines[0],
            f"检测到 {len(raw_hex_lines)} 处硬编码 Hex 色值（行 {sample_lines}…）",
            "将颜色收拢到语义化 CSS Token（如 var(--bg-surface) / var(--text-primary)），避免组件直写色值"
        ))

    return findings


def compute_scores(findings: List[Finding]) -> Dict[str, int]:
    penalties = {"P0": 3, "P1": 2, "P2": 1, "P3": 0}
    cat_map = {
        "Visual": "视觉与去 AI 味",
        "Typography": "排版与 CJK",
        "Color": "色彩与主题 Token",
        "Layout": "布局与响应式",
        "Motion": "动效与零 CLS",
        "A11y": "无障碍与语义",
    }
    # Map 6 internal categories to 5 dimensions (4 pts each = 20 pts total)
    dim_buckets = {
        "视觉与平面秩序": ["Visual"],
        "排版与色彩系统": ["Typography", "Color"],
        "布局与响应式": ["Layout"],
        "动效、性能与零 CLS": ["Motion"],
        "无障碍与工程完整度": ["A11y"],
    }
    scores: Dict[str, int] = {}
    for dim, cats in dim_buckets.items():
        deduct = sum(penalties.get(f.severity, 0) for f in findings if f.category in cats)
        scores[dim] = max(0, 4 - min(4, deduct))
    return scores


def render_markdown(findings: List[Finding], scanned_count: int, scope: str) -> str:
    scores = compute_scores(findings)
    total = sum(scores.values())
    if total >= 18:
        band = "卓越（机械底线优秀，请继续人工视觉评审）"
    elif total >= 14:
        band = "良好（优先修复 P0/P1 短板）"
    elif total >= 10:
        band = "及格（存在多处工程或 AI 味缺陷）"
    else:
        band = "不合格（建议按清单系统整改）"

    counts = {sev: sum(1 for f in findings if f.severity == sev) for sev in ("P0", "P1", "P2", "P3")}
    viewport_hint = (
        "1280px / 1440px / 1920px 桌面端"
        if scope == "desktop"
        else ("320px / 390px 移动端" if scope == "mobile" else "320px / 390px / 1440px 双端")
    )
    lines = [
        "# Frontend Craft 静态质检报告",
        "",
        f"- **扫描文件数**：{scanned_count}",
        f"- **检查端别（Scope）**：`{scope}`" + ("（已跳过移动端专属规则）" if scope == "desktop" else ""),
        f"- **机械底线健康分**：**{total}/20** — {band}",
        f"- **问题汇总**：P0={counts['P0']} · P1={counts['P1']} · P2={counts['P2']} · P3={counts['P3']}",
        "",
        "## 分维度评分（静态机械底线）",
        "",
        "| 维度 | 得分 |",
        "| :--- | :---: |",
    ]
    for dim, sc in scores.items():
        lines.append(f"| {dim} | {sc}/4 |")
    lines.append(f"| **总计** | **{total}/20** |")
    lines.append("")

    if not findings:
        lines.append(f"✅ 未发现静态机械缺陷。请继续结合真实浏览器 {viewport_hint} 截图执行视觉与交互评审。")
        return "\n".join(lines)

    sev_order = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}
    sorted_findings = sorted(findings, key=lambda f: (sev_order[f.severity], f.file, f.line))

    lines.extend([
        "## 问题明细（按严重度排序）",
        "",
        "| 级别 | 类别 | 位置 | 规则 | 现状片段 | 建议修法 |",
        "| :---: | :--- | :--- | :--- | :--- | :--- |",
    ])
    for f in sorted_findings:
        snip = f.snippet.replace("|", "\\|").replace("`", "'")
        fix = f.fix.replace("|", "\\|")
        lines.append(f"| **{f.severity}** | {f.category} | `{f.file}:{f.line}` | `{f.rule}` | `{snip}` | {fix} |")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Frontend Craft static UI/UX quality auditor")
    parser.add_argument("targets", nargs="+", help="File(s) or directory(ies) to scan")
    parser.add_argument(
        "--scope",
        choices=("auto", "desktop", "responsive", "mobile"),
        default="auto",
        help="Target viewport scope: desktop skips mobile-only checks; auto infers from source (default: auto)",
    )
    parser.add_argument("--json", action="store_true", dest="as_json", help="Output JSON format")
    parser.add_argument("--fail-on-p0", action="store_true", help="Exit with code 1 if any P0 finding exists")
    args = parser.parse_args()

    files = list(iter_files(args.targets))
    base_dir = Path(args.targets[0]).resolve() if len(args.targets) == 1 and Path(args.targets[0]).is_dir() else Path.cwd()
    effective_scope = detect_scope(files) if args.scope == "auto" else args.scope
    include_mobile = effective_scope in ("responsive", "mobile")

    all_findings: List[Finding] = []
    for fp in files:
        all_findings.extend(audit_file(fp.resolve(), base_dir, include_mobile=include_mobile))

    if args.as_json:
        scores = compute_scores(all_findings)
        payload = {
            "scanned_files": len(files),
            "scope": effective_scope,
            "total_score": sum(scores.values()),
            "max_score": 20,
            "scores": scores,
            "counts": {s: sum(1 for f in all_findings if f.severity == s) for s in ("P0", "P1", "P2", "P3")},
            "findings": [asdict(f) for f in all_findings],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(render_markdown(all_findings, len(files), effective_scope))

    if args.fail_on_p0 and any(f.severity == "P0" for f in all_findings):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
