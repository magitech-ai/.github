#!/usr/bin/env python3
"""WCAG 2.1 relative-luminance contrast auditor and CSS parity verifier for Magitech tokens."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any


def srgb_channel_to_linear(channel_8bit: int) -> float:
    """Convert an 8-bit sRGB channel (0-255) to linearized luminance component."""
    c = channel_8bit / 255.0
    if c <= 0.04045:
        return c / 12.92
    return ((c + 0.055) / 1.055) ** 2.4


def relative_luminance(hex_color: str) -> float:
    """Compute WCAG 2.1 relative luminance for a #RRGGBB hex string."""
    cleaned = hex_color.strip().lstrip("#")
    if len(cleaned) != 6:
        raise ValueError(f"Expected #RRGGBB hex color, got {hex_color!r}")
    r = int(cleaned[0:2], 16)
    g = int(cleaned[2:4], 16)
    b = int(cleaned[4:6], 16)
    return (
        0.2126 * srgb_channel_to_linear(r)
        + 0.7152 * srgb_channel_to_linear(g)
        + 0.0722 * srgb_channel_to_linear(b)
    )


def contrast_ratio(fg_hex: str, bg_hex: str) -> float:
    """Compute exact WCAG 2.1 contrast ratio between two #RRGGBB colors."""
    l_fg = relative_luminance(fg_hex)
    l_bg = relative_luminance(bg_hex)
    lighter = max(l_fg, l_bg)
    darker = min(l_fg, l_bg)
    return (lighter + 0.05) / (darker + 0.05)


def resolve_token_ref(raw_value: Any, root: dict[str, Any]) -> str:
    """Resolve a DTCG token reference like '{color.primitive.carbonInk}' to its hex value."""
    if not isinstance(raw_value, str):
        raise TypeError(f"Expected string token value, got {raw_value!r}")
    if raw_value.startswith("{") and raw_value.endswith("}"):
        parts = raw_value[1:-1].split(".")
        node: Any = root
        for part in parts:
            node = node[part]
        return resolve_token_ref(node["$value"], root)
    return raw_value.upper()


def extract_css_vars(block_text: str) -> tuple[dict[str, str], list[str]]:
    """Extract --var: val declarations from a CSS block and detect duplicates."""
    vars_map: dict[str, str] = {}
    dups: list[str] = []
    for m in re.finditer(r"(--mg-[a-z0-9-]+)\s*:\s*([^;]+);", block_text):
        name, val = m.group(1), m.group(2).strip()
        if name in vars_map:
            dups.append(name)
        vars_map[name] = val
    return vars_map, dups


def resolve_css_var(value: str, raw_map: dict[str, str]) -> str:
    """Resolve var(--mg-raw-*) to uppercase #RRGGBB."""
    m = re.fullmatch(r"var\((--mg-[a-z0-9-]+)\)", value.strip())
    if m:
        return resolve_css_var(raw_map[m.group(1)], raw_map)
    return value.strip().upper()


def check_css_parity(tokens: dict[str, Any], css_text: str) -> list[str]:
    """Verify tokens.css theme variables match resolved tokens.json values."""
    errors: list[str] = []

    raw_block = re.search(r":root\s*\{(.*?)\n\}", css_text, re.DOTALL)
    light_block = re.search(
        r':root\[data-theme="light"\],\s*\[data-theme="light"\]\s*\{(.*?)\n\}',
        css_text,
        re.DOTALL,
    )
    dark_block = re.search(
        r':root\[data-theme="dark"\],\s*\[data-theme="dark"\]\s*\{(.*?)\n\}',
        css_text,
        re.DOTALL,
    )
    media_dark_block = re.search(
        r'@media \(prefers-color-scheme: dark\)\s*\{\s*:root:not\(\[data-theme="light"\]\)\s*\{(.*?)\n\s*\}\s*\}',
        css_text,
        re.DOTALL,
    )
    if not raw_block or not light_block or not dark_block or not media_dark_block:
        return [
            "Missing required :root, light, dark, or prefers-color-scheme dark theme block in tokens.css"
        ]

    root_vars, root_dups = extract_css_vars(raw_block.group(1))
    light_vars, light_dups = extract_css_vars(light_block.group(1))
    dark_vars, dark_dups = extract_css_vars(dark_block.group(1))
    media_dark_vars, media_dark_dups = extract_css_vars(media_dark_block.group(1))

    for blk, dups in [
        (":root", root_dups),
        ("light", light_dups),
        ("dark", dark_dups),
        ("prefers-color-scheme:dark", media_dark_dups),
    ]:
        for dup in dups:
            errors.append(f"{blk}: duplicate CSS custom property {dup}")

    expected_focus_w = tokens["border"]["width"]["focus"]["$value"]
    if root_vars.get("--mg-border-focus-width") != expected_focus_w:
        errors.append(
            f":root --mg-border-focus-width mismatch "
            f"(css={root_vars.get('--mg-border-focus-width')}, json={expected_focus_w})"
        )

    token_to_css = {
        "surface.canvas": "--mg-surface-canvas",
        "surface.elevated": "--mg-surface-elevated",
        "surface.recessed": "--mg-surface-recessed",
        "surface.seam": "--mg-surface-seam",
        "surface.accentTint": "--mg-surface-accent-tint",
        "surface.passTint": "--mg-surface-pass-tint",
        "surface.warnTint": "--mg-surface-warn-tint",
        "surface.dangerTint": "--mg-surface-danger-tint",
        "ink.primary": "--mg-ink-primary",
        "ink.secondary": "--mg-ink-secondary",
        "ink.muted": "--mg-ink-muted",
        "ink.onAccent": "--mg-ink-on-accent",
        "ink.onPass": "--mg-ink-on-pass",
        "ink.onWarn": "--mg-ink-on-warn",
        "ink.onDanger": "--mg-ink-on-danger",
        "accent.primary": "--mg-accent-primary",
        "accent.hover": "--mg-accent-hover",
        "accent.active": "--mg-accent-active",
        "accent.solar": "--mg-accent-solar",
        "accent.solarText": "--mg-accent-solar-text",
        "accent.tint": "--mg-accent-tint",
        "accent.border": "--mg-accent-border",
        "accent.focusRing": "--mg-accent-focus-ring",
        "status.pass.fg": "--mg-status-pass-fg",
        "status.pass.text": "--mg-status-pass-text",
        "status.pass.fill": "--mg-status-pass-fill",
        "status.pass.onFill": "--mg-status-pass-on-fill",
        "status.pass.tint": "--mg-status-pass-tint",
        "status.pass.border": "--mg-status-pass-border",
        "status.warn.fg": "--mg-status-warn-fg",
        "status.warn.text": "--mg-status-warn-text",
        "status.warn.fill": "--mg-status-warn-fill",
        "status.warn.onFill": "--mg-status-warn-on-fill",
        "status.warn.tint": "--mg-status-warn-tint",
        "status.warn.border": "--mg-status-warn-border",
        "status.danger.fg": "--mg-status-danger-fg",
        "status.danger.text": "--mg-status-danger-text",
        "status.danger.fill": "--mg-status-danger-fill",
        "status.danger.onFill": "--mg-status-danger-on-fill",
        "status.danger.tint": "--mg-status-danger-tint",
        "status.danger.border": "--mg-status-danger-border",
        "border.subtle": "--mg-border-subtle",
        "border.interactive": "--mg-border-interactive",
        "border.focus": "--mg-border-focus",
    }

    for block_label, theme_name, css_map in [
        ("light", "light", light_vars),
        ("dark", "dark", dark_vars),
        ("prefers-color-scheme:dark", "dark", media_dark_vars),
    ]:
        theme_node = tokens["color"]["themes"][theme_name]
        for json_path, css_var in token_to_css.items():
            node: Any = theme_node
            for key in json_path.split("."):
                node = node[key]
            expected_hex = resolve_token_ref(node["$value"], tokens)
            if css_var not in css_map:
                errors.append(f"{block_label}: missing {css_var} in tokens.css")
                continue
            actual_hex = resolve_css_var(css_map[css_var], root_vars)
            if actual_hex != expected_hex:
                errors.append(
                    f"{block_label}: {css_var} mismatch (css={actual_hex}, json={expected_hex})"
                )
            if block_label == "light":
                default_hex = resolve_css_var(root_vars[css_var], root_vars)
                if default_hex != expected_hex:
                    errors.append(
                        f":root default {css_var} mismatch (css={default_hex}, json={expected_hex})"
                    )

    return errors


def flatten_theme(theme_node: dict[str, Any], root: dict[str, Any], prefix: str = "") -> dict[str, str]:
    """Flatten nested theme color tokens to dotted_key -> #RRGGBB."""
    flat: dict[str, str] = {}
    for k, v in theme_node.items():
        path = f"{prefix}.{k}" if prefix else k
        if isinstance(v, dict) and "$value" in v:
            flat[path] = resolve_token_ref(v["$value"], root)
        elif isinstance(v, dict):
            flat.update(flatten_theme(v, root, path))
    return flat


def run_audit(tokens_dir: Path) -> dict[str, Any]:
    """Run full WCAG 2.1 contrast and CSS parity audit."""
    tokens_path = tokens_dir / "tokens.json"
    css_path = tokens_dir / "tokens.css"
    tokens = json.loads(tokens_path.read_text(encoding="utf-8"))
    css_text = css_path.read_text(encoding="utf-8")

    css_parity_errors = check_css_parity(tokens, css_text)
    checks: list[dict[str, Any]] = []

    def record(
        theme: str,
        category: str,
        fg_tok: str,
        bg_tok: str,
        min_ratio: float,
        wcag_level: str,
        resolved: dict[str, str],
    ) -> None:
        fg_hex = resolved[fg_tok]
        bg_hex = resolved[bg_tok]
        ratio = round(contrast_ratio(fg_hex, bg_hex), 2)
        raw_ratio = contrast_ratio(fg_hex, bg_hex)
        checks.append(
            {
                "theme": theme,
                "category": category,
                "foreground_token": fg_tok,
                "foreground_hex": fg_hex,
                "background_token": bg_tok,
                "background_hex": bg_hex,
                "ratio": ratio,
                "min_required": min_ratio,
                "wcag_level": wcag_level,
                "pass": raw_ratio >= min_ratio,
            }
        )

    all_surfaces = [
        "surface.canvas",
        "surface.elevated",
        "surface.recessed",
        "surface.accentTint",
        "surface.passTint",
        "surface.warnTint",
        "surface.dangerTint",
    ]
    core_surfaces = ["surface.canvas", "surface.elevated", "surface.recessed"]

    for theme_name in ("light", "dark"):
        resolved = flatten_theme(tokens["color"]["themes"][theme_name], tokens)

        # Primary body ink >= 7.0 (AAA) on primary/elevated/recessed and semantic tints
        for bg in all_surfaces:
            record(theme_name, "primary_body_text", "ink.primary", bg, 7.0, "AAA", resolved)

        # Secondary & muted text >= 4.5 (AA) on all surfaces
        for fg in ("ink.secondary", "ink.muted"):
            for bg in all_surfaces:
                record(theme_name, "secondary_and_caption_text", fg, bg, 4.5, "AA", resolved)

        # Accent text & states >= 4.5 (AA) on core surfaces + accentTint
        for fg in ("accent.primary", "accent.hover", "accent.active"):
            for bg in (*core_surfaces, "surface.accentTint"):
                record(theme_name, "accent_text_and_link", fg, bg, 4.5, "AA", resolved)
            for bg in core_surfaces:
                record(theme_name, "accent_graphical_mark", fg, bg, 3.0, "AA_LARGE_UI", resolved)

        # Solar core text & graphic contrast
        solar_bgs = ("surface.canvas",) if theme_name == "light" else (*core_surfaces, "surface.accentTint")
        for bg in solar_bgs:
            record(theme_name, "solar_text", "accent.solarText", bg, 4.5, "AA", resolved)
        if theme_name == "dark":
            record(theme_name, "solar_core_mark", "accent.solar", "surface.canvas", 12.0, "AAA", resolved)
        else:
            # Light mode Spark eyes (#131215) inside Amber Core (#F0A824)
            record(theme_name, "solar_core_eye_cutout", "ink.primary", "accent.solar", 7.0, "AAA", resolved)

        # Button / badge text on solid accent & semantic fills >= 4.5 (AA)
        for bg in ("accent.primary", "accent.hover", "accent.active"):
            record(theme_name, "button_text", "ink.onAccent", bg, 4.5, "AA", resolved)
        record(theme_name, "badge_text", "status.pass.onFill", "status.pass.fill", 4.5, "AA", resolved)
        record(theme_name, "badge_text", "status.warn.onFill", "status.warn.fill", 4.5, "AA", resolved)
        record(theme_name, "badge_text", "status.danger.onFill", "status.danger.fill", 4.5, "AA", resolved)

        # Semantic pass text/fg pairs >= 4.5 (AA)
        pass_fg_bgs = (
            ("surface.canvas", "surface.elevated", "surface.passTint")
            if theme_name == "light"
            else (*core_surfaces, "surface.passTint")
        )
        for bg in pass_fg_bgs:
            record(theme_name, "semantic_pass_text", "status.pass.fg", bg, 4.5, "AA", resolved)
        for bg in (*core_surfaces, "surface.passTint"):
            record(theme_name, "semantic_pass_text", "status.pass.text", bg, 4.5, "AA", resolved)

        # Semantic warn & danger text pairs >= 4.5 (AA)
        for bg in (*core_surfaces, "surface.warnTint"):
            record(theme_name, "semantic_warn_text", "status.warn.text", bg, 4.5, "AA", resolved)
        for bg in (*core_surfaces, "surface.dangerTint"):
            record(theme_name, "semantic_danger_text", "status.danger.text", bg, 4.5, "AA", resolved)

        # Interactive border indicators & focus rings >= 3.0 (WCAG 1.4.11 Non-text Contrast)
        for fg in ("border.interactive", "border.focus", "accent.border"):
            for bg in core_surfaces:
                record(theme_name, "interactive_border_ui", fg, bg, 3.0, "UI_NON_TEXT", resolved)
        for fg, tint_bg in (
            ("status.pass.border", "surface.passTint"),
            ("status.warn.border", "surface.warnTint"),
            ("status.danger.border", "surface.dangerTint"),
        ):
            for bg in ("surface.canvas", "surface.elevated", tint_bg):
                record(theme_name, "semantic_border_ui", fg, bg, 3.0, "UI_NON_TEXT", resolved)

    passed = sum(1 for c in checks if c["pass"])
    failed = len(checks) - passed
    ratios = [c["ratio"] for c in checks]

    return {
        "summary": {
            "status": "PASS" if failed == 0 and not css_parity_errors else "FAIL",
            "total_checks": len(checks),
            "passed": passed,
            "failed": failed,
            "css_parity_errors": len(css_parity_errors),
            "min_ratio_observed": min(ratios) if ratios else 0.0,
            "max_ratio_observed": max(ratios) if ratios else 0.0,
        },
        "thresholds": {
            "AAA_primary_body": 7.0,
            "AA_body_secondary_caption_button_badge": 4.5,
            "UI_non_text_display_accent_border": 3.0,
        },
        "css_parity": {
            "status": "PASS" if not css_parity_errors else "FAIL",
            "errors": css_parity_errors,
        },
        "checks": checks,
    }


def main() -> int:
    tokens_dir = Path(__file__).resolve().parent
    report = run_audit(tokens_dir)
    out_path = tokens_dir / "contrast-audit.json"
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    s = report["summary"]
    print(
        f"Contrast Audit {s['status']}: {s['passed']}/{s['total_checks']} passed, "
        f"{s['failed']} failed, {s['css_parity_errors']} CSS parity errors "
        f"(min ratio {s['min_ratio_observed']:.2f}:1, max {s['max_ratio_observed']:.2f}:1)"
    )
    if s["failed"] > 0 or s["css_parity_errors"] > 0:
        for err in report["css_parity"]["errors"]:
            print("CSS PARITY ERROR:", err, file=sys.stderr)
        for c in report["checks"]:
            if not c["pass"]:
                print(
                    f"CONTRAST FAIL [{c['theme']}] {c['foreground_token']} ({c['foreground_hex']}) "
                    f"on {c['background_token']} ({c['background_hex']}): "
                    f"{c['ratio']:.2f}:1 < {c['min_required']}:1",
                    file=sys.stderr,
                )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
