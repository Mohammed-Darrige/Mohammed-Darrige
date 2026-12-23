"""Generate dual-theme SVGs for Mohammed-Darrige GitHub Profile README."""

from __future__ import annotations

import html
import xml.etree.ElementTree as ET
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets" / "svg"

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

THEMES = {
    "dark": {
        "canvas": "#090B14",
        "panel": "#0F1322",
        "pill": "#151B2E",
        "border": "#1E2230",
        "line": "#2A3044",
        "text": "#F4F4F5",
        "muted": "#A1A7B8",
        "accent": "#E10600",
        "accent_text": "#F87171",
        "accent_soft": "#261117",
    },
    "light": {
        "canvas": "#FAFAFA",
        "panel": "#FFFFFF",
        "pill": "#F4F4F6",
        "border": "#E4E4E7",
        "line": "#D4D4D8",
        "text": "#090B14",
        "muted": "#525866",
        "accent": "#E10600",
        "accent_text": "#B91C1C",
        "accent_soft": "#FEF2F2",
    },
}

CONTACT_PILLS = [
    ("link-portfolio", "darrige.tech", 154),
    ("link-linkedin", "LinkedIn", 122),
    ("link-kaggle", "Kaggle", 108),
    ("link-diyak", "DIYAK", 104),
    ("link-email", "Email", 100),
]


def esc(v: str) -> str:
    return html.escape(v, quote=True)


def check_fit(
    text: str,
    font_size: float,
    max_width: float,
    kind: str = "sans",
    bold: bool = False,
    letter_spacing: float = 0.0,
    safety_margin: float = 12.0,
) -> float:
    """Conservative weight/case-aware width check so text never clips on Win/Linux/macOS."""
    if kind == "mono":
        factor = 0.62
    elif bold and text == text.upper() and any(c.isalpha() for c in text):
        factor = 0.72
    elif bold:
        factor = 0.68
    else:
        factor = 0.58
    est = len(text) * (font_size * factor + letter_spacing)
    if est > max_width - safety_margin:
        raise ValueError(
            f"Text overflow: {text!r} est={est:.1f}px > limit={max_width - safety_margin:.1f}px "
            f"(max_width={max_width}, font_size={font_size}, kind={kind}, bold={bold})"
        )
    return est


def write_svg(name: str, content: str) -> Path:
    ET.fromstring(content)
    data = content.encode("utf-8")
    if len(data) >= 15360:
        raise ValueError(f"{name} exceeds 15 KB ({len(data)} bytes)")
    ASSETS.mkdir(parents=True, exist_ok=True)
    out = ASSETS / name
    out.write_bytes(data)
    return out


def svg_hero(t: dict[str, str]) -> str:
    """Hero SVG (840x156) with transparent outer canvas and reduced-motion-safe pulse."""
    kicker = "FIRAT UNIVERSITY · CO-FOUNDER & RESEARCH LEAD @DIYAK · KAGGLE EXPERT"
    name = "Mohammed Darrige"
    sub = "Deep Learning · NLP & Retrieval · Computer Vision · Multimodal AI"
    check_fit(kicker, 11.0, 560, kind="mono", bold=True, letter_spacing=0.4)
    check_fit(name, 36.0, 560, kind="sans", bold=True)
    check_fit(sub, 14.5, 565, kind="sans", bold=False)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 156" width="840" height="156" role="img" aria-label="Mohammed Darrige - Deep Learning, NLP, Computer Vision, Multimodal AI">
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    @media (prefers-reduced-motion: no-preference) {{
      .pulse {{ animation: pulseDot 4.8s ease-in-out infinite; }}
      .pulse-delay {{ animation: pulseDot 4.8s ease-in-out 2.4s infinite; }}
      @keyframes pulseDot {{ 0%, 100% {{ opacity: 0.45; }} 50% {{ opacity: 1; }} }}
    }}
  </style>
  <rect x="0.5" y="0.5" width="839" height="155" rx="14" fill="{t['canvas']}" stroke="{t['border']}" />

  <rect x="26" y="24" width="4" height="4" fill="{t['accent']}" />
  <rect x="26" y="34" width="3" height="88" rx="1.5" fill="{t['accent']}" />
  <rect x="26" y="128" width="4" height="4" fill="{t['accent']}" />

  <text x="44" y="47" class="mono" font-size="11" font-weight="700" fill="{t['accent_text']}" letter-spacing="0.4">{esc(kicker)}</text>
  <text x="44" y="92" class="sans" font-size="36" font-weight="800" fill="{t['text']}" letter-spacing="-0.5">{esc(name)}</text>
  <text x="44" y="122" class="sans" font-size="14.5" font-weight="500" fill="{t['muted']}">{esc(sub)}</text>

  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
    <polyline points="622,136 690,136 726,100 778,100 812,66 838,66" stroke="{t['line']}" stroke-width="1.2" opacity="0.7" />
    <polyline points="638,124 682,124 718,88 770,88 806,52 838,52" stroke="{t['line']}" stroke-width="1.4" opacity="0.85" />
    <polyline points="616,112 674,112 710,76 762,76 798,40 838,40" stroke="{t['accent']}" stroke-width="2.2" />
    <polyline points="650,98 702,98 730,70 756,70" stroke="{t['line']}" stroke-width="1" opacity="0.55" />
    <polyline points="722,36 756,36 782,16 838,16" stroke="{t['line']}" stroke-width="1" opacity="0.5" />
    <line x1="744" y1="14" x2="744" y2="54" stroke="{t['line']}" stroke-width="1" opacity="0.45" />
  </g>
  <rect class="pulse" x="741.5" y="33.5" width="5" height="5" fill="{t['accent']}" />
  <rect class="pulse-delay" x="795.5" y="37.5" width="5" height="5" fill="{t['accent']}" />
  <rect x="708" y="74" width="4" height="4" fill="{t['text']}" opacity="0.8" />
</svg>"""


def svg_pill(
    t: dict[str, str],
    label: str,
    width: int,
    height: int = 32,
    accent_border: bool = False,
    safety_margin: float = 10.0,
) -> str:
    """Compact clickable pill SVG with transparent outer canvas and subtle arrow."""
    full_label = f"{label} ↗"
    text_budget = width - 26
    check_fit(full_label, 12.0, text_budget, kind="sans", bold=True, safety_margin=safety_margin)
    stroke = t["accent"] if accent_border else t["border"]
    bg = t["accent_soft"] if accent_border else t["panel"]
    dot_y = height / 2
    text_y = height / 2 + 4.2
    arrow_x = width - 14
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{esc(label)}">
  <style>.sans {{ font-family: {FONT_SANS}; }}</style>
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="8" fill="{bg}" stroke="{stroke}" />
  <circle cx="14" cy="{dot_y:.1f}" r="3" fill="{t['accent']}" />
  <text x="24" y="{text_y:.1f}" class="sans" font-size="12" font-weight="600" fill="{t['text']}">{esc(label)}</text>
  <text x="{arrow_x}" y="{text_y:.1f}" class="sans" font-size="11.5" font-weight="700" fill="{t['accent_text']}" text-anchor="end">↗</text>
</svg>"""


def main() -> None:
    outs: list[Path] = []
    for tn, th in THEMES.items():
        outs.append(write_svg(f"hero-{tn}.svg", svg_hero(th)))
        for stem, label, w in CONTACT_PILLS:
            outs.append(write_svg(f"{stem}-{tn}.svg", svg_pill(th, label, w, height=32)))
    print(f"Generated {len(outs)} SVGs (max {max(p.stat().st_size for p in outs)} bytes)")


if __name__ == "__main__":
    main()
