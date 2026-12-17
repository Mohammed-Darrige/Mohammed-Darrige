"""Generate updated dual-theme SVGs for Mohammed-Darrige GitHub Profile README."""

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
        "card": "#0E111D",
        "pill": "#15192A",
        "border": "#1E2230",
        "line": "#2A3044",
        "text": "#F4F4F5",
        "muted": "#A1A7B8",
        "accent": "#E10600",
        "accent_soft": "#2A1216",
    },
    "light": {
        "canvas": "#FAFAFA",
        "card": "#FFFFFF",
        "pill": "#F4F4F6",
        "border": "#E4E4E7",
        "line": "#D4D4D8",
        "text": "#090B14",
        "muted": "#525866",
        "accent": "#E10600",
        "accent_soft": "#FDECEC",
    },
}


def esc(v: str) -> str:
    return html.escape(v, quote=True)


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
    """Hero SVG (840x156) with github_banner.png rising red/gray circuit motif and zero D-box overlap."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 156" width="840" height="156" role="img" aria-label="Mohammed Darrige - Deep Learning, NLP, Computer Vision, Multimodal AI">
  <style>.sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }}</style>
  <rect x="0.5" y="0.5" width="839" height="155" rx="14" fill="{t['canvas']}" stroke="{t['border']}" />

  <!-- Left vertical red bar + square dot caps (github_banner motif) -->
  <rect x="26" y="24" width="4" height="4" fill="{t['accent']}" />
  <rect x="26" y="34" width="3" height="88" rx="1.5" fill="{t['accent']}" />
  <rect x="26" y="128" width="4" height="4" fill="{t['accent']}" />

  <!-- Text safely left of x=610 -->
  <text x="44" y="47" class="mono" font-size="11.5" font-weight="700" fill="{t['accent']}" letter-spacing="0.6">FIRAT UNIVERSITY · CO-FOUNDER &amp; RESEARCH LEAD @DIYAK-FIRAT · KAGGLE EXPERT</text>
  <text x="44" y="91" class="sans" font-size="36" font-weight="800" fill="{t['text']}" letter-spacing="-0.5">Mohammed Darrige</text>
  <text x="44" y="122" class="sans" font-size="16" font-weight="500" fill="{t['muted']}">Deep Learning · NLP &amp; Retrieval · Computer Vision · Multimodal AI</text>

  <!-- Right rising geometric circuit motif (inspired by github_banner.png) -->
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
    <polyline points="620,136 690,136 726,100 778,100 812,66 838,66" stroke="{t['line']}" stroke-width="1.2" opacity="0.7" />
    <polyline points="636,124 682,124 718,88 770,88 806,52 838,52" stroke="{t['line']}" stroke-width="1.4" opacity="0.85" />
    <polyline points="614,112 674,112 710,76 762,76 798,40 838,40" stroke="{t['accent']}" stroke-width="2.2" />
    <polyline points="650,98 702,98 730,70 756,70" stroke="{t['line']}" stroke-width="1" opacity="0.55" />
    <polyline points="722,36 756,36 782,16 838,16" stroke="{t['line']}" stroke-width="1" opacity="0.5" />
    <line x1="744" y1="14" x2="744" y2="54" stroke="{t['line']}" stroke-width="1" opacity="0.45" />
  </g>
  <!-- Tiny square accent nodes -->
  <rect x="742" y="34" width="5" height="5" fill="{t['accent']}" />
  <rect x="796" y="38" width="5" height="5" fill="{t['accent']}" />
  <rect x="708" y="74" width="4" height="4" fill="{t['text']}" opacity="0.8" />
</svg>"""


def svg_competitions(t: dict[str, str]) -> str:
    """2-column visual diagram (840x224) for Team/Industry & Competitive ML/Kaggle."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 224" width="840" height="224" role="img" aria-label="Competitions and Applied Experience diagram">
  <style>.sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }}</style>
  <rect x="0.5" y="0.5" width="839" height="223" rx="14" fill="{t['canvas']}" stroke="{t['border']}" />

  <!-- Left Panel: Team & Industry -->
  <rect x="18" y="18" width="394" height="188" rx="12" fill="{t['card']}" stroke="{t['border']}" />
  <text x="34" y="44" class="mono" font-size="12" font-weight="700" fill="{t['accent']}" letter-spacing="1.0">TEAM &amp; INDUSTRY</text>

  <rect x="34" y="58" width="362" height="42" rx="8" fill="{t['pill']}" stroke="{t['border']}" />
  <text x="48" y="77" class="sans" font-size="14" font-weight="700" fill="{t['text']}">TEKNOFEST 2026 · APEX Robotics</text>
  <text x="48" y="93" class="sans" font-size="12" fill="{t['muted']}">85.33 PDR · OpenCV QR &amp; line tracking</text>

  <rect x="34" y="106" width="362" height="42" rx="8" fill="{t['pill']}" stroke="{t['border']}" />
  <text x="48" y="125" class="sans" font-size="14" font-weight="700" fill="{t['text']}">TEKNOFEST 2027 · Air Defense</text>
  <text x="48" y="141" class="sans" font-size="12" fill="{t['muted']}">Real-time CV model training · in preparation</text>

  <rect x="34" y="154" width="362" height="42" rx="8" fill="{t['pill']}" stroke="{t['border']}" />
  <text x="48" y="173" class="sans" font-size="14" font-weight="700" fill="{t['text']}">Alfa Asistans · DL &amp; AI Intern</text>
  <text x="48" y="189" class="sans" font-size="12" fill="{t['muted']}">Wav2Vec2 + BERTurk multimodal fusion</text>

  <!-- Right Panel: Competitive ML & Kaggle -->
  <rect x="428" y="18" width="394" height="188" rx="12" fill="{t['card']}" stroke="{t['border']}" />
  <text x="444" y="44" class="mono" font-size="12" font-weight="700" fill="{t['accent']}" letter-spacing="1.0">COMPETITIVE ML &amp; KAGGLE</text>

  <rect x="444" y="58" width="362" height="42" rx="8" fill="{t['accent_soft']}" stroke="{t['accent']}" />
  <text x="458" y="77" class="sans" font-size="14" font-weight="700" fill="{t['text']}">Datathon 2026 · 1st Place</text>
  <text x="458" y="93" class="sans" font-size="12" fill="{t['muted']}">Teknofest Club · ~70% to 78% data leap</text>

  <rect x="444" y="106" width="362" height="42" rx="8" fill="{t['pill']}" stroke="{t['border']}" />
  <text x="458" y="125" class="sans" font-size="14" font-weight="700" fill="{t['text']}">FEBITEK Datathon · 4th / 29</text>
  <text x="458" y="141" class="sans" font-size="12" fill="{t['muted']}">Data-centric competitive ML</text>

  <rect x="444" y="154" width="362" height="42" rx="8" fill="{t['pill']}" stroke="{t['border']}" />
  <text x="458" y="173" class="sans" font-size="14" font-weight="700" fill="{t['text']}">Selected Kaggle Competitions</text>
  <text x="458" y="189" class="sans" font-size="12" fill="{t['muted']}">Trendyol E-Com · Name That LLM · Gemma 4</text>
</svg>"""


def main() -> None:
    outs = []
    for tn, th in THEMES.items():
        outs.append(write_svg(f"hero-{tn}.svg", svg_hero(th)))
        outs.append(write_svg(f"competitions-{tn}.svg", svg_competitions(th)))
    print(f"Generated {len(outs)} SVGs (max {max(p.stat().st_size for p in outs)} bytes)")


if __name__ == "__main__":
    main()
