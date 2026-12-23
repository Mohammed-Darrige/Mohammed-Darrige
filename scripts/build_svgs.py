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

DEMO_PILLS = [
    ("demo-lora", "Live · Neural Style Lab", 242),
    ("demo-voice", "Live · Voice Agent", 202),
    ("demo-akinator", "Live · Bayesian Akinator", 250),
]

BENTO_CARDS = [
    (
        "spec-voice",
        "SPEECH · FAILOVER",
        "Multilingual Voice Agent",
        "TR/EN/AR voice core with 6-provider",
        "LLM failover & <1 ms pre-guard",
        ["Whisper / TTS", "Python", "Docker"],
    ),
    (
        "spec-lora",
        "VISION · LORA",
        "Neural Style Transfer",
        "SD 1.5 img2img with 3 verified",
        "rank-4 UNet LoRAs (3.08 MiB)",
        ["PyTorch", "Diffusers", "LoRA"],
    ),
    (
        "spec-akinator",
        "DECISION AI",
        "Bayesian Akinator v4",
        "2-step information-gain engine",
        "110 targets · 90 TR/EN/AR Qs",
        ["330/330 Runs", "7.11 Avg Q", "Zero-LLM"],
    ),
    (
        "spec-mask",
        "NLP · REPLICATION",
        "It's All in The [MASK] (TR)",
        "Turkish stance replication of",
        "arXiv:2502.03793 (ATP vs [CLS])",
        ["ModernBERT-TR", "TabiBERT", "BERTurk"],
    ),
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


def _render_tag_row(
    t: dict[str, str],
    tags: list[str],
    start_x: float,
    y: float,
    max_right: float,
    font_size: float = 11.0,
    height: float = 24.0,
    pad_x: float = 10.0,
    gap: float = 8.0,
) -> str:
    """Render horizontal rounded stack pills and assert they never exceed max_right."""
    parts: list[str] = []
    cur_x = start_x
    for tag in tags:
        text_w = len(tag) * font_size * 0.60
        pw = round(text_w + pad_x * 2)
        if cur_x + pw > max_right:
            raise ValueError(
                f"Tag pill overflow: {tag!r} ends at {cur_x + pw:.1f} > max_right={max_right}"
            )
        parts.append(
            f'  <rect x="{cur_x:.1f}" y="{y:.1f}" width="{pw}" height="{height:.1f}" rx="6" fill="{t["pill"]}" stroke="{t["border"]}" />\n'
            f'  <text x="{cur_x + pw / 2:.1f}" y="{y + height / 2 + 3.8:.1f}" class="mono" font-size="{font_size}" font-weight="600" fill="{t["muted"]}" text-anchor="middle">{esc(tag)}</text>'
        )
        cur_x += pw + gap
    return "\n".join(parts)


def svg_flagship_rag(t: dict[str, str]) -> str:
    """Full-width flagship card (840x128) for Turkish Customer NLU RAG."""
    kicker = "NLP · RETRIEVAL · FLAGSHIP SYSTEM"
    title = "Turkish Customer NLU RAG"
    summary = "Hybrid pgvector HNSW + Turkish tsvector RRF · 2-stage rerank"
    badge_line1 = "97.1% Recall@5"
    badge_line2 = "96.0% Abstention"
    check_fit(kicker, 11.0, 520, kind="mono", bold=True, letter_spacing=0.6)
    check_fit(title, 22.0, 520, kind="sans", bold=True)
    check_fit(summary, 13.0, 560, kind="sans", bold=False)
    check_fit(badge_line1, 14.0, 210, kind="mono", bold=True)
    check_fit(badge_line2, 12.0, 210, kind="mono", bold=False)
    tags_svg = _render_tag_row(
        t, ["PostgreSQL", "Hugging Face", "Docker", "Frozen Eval"], start_x=34, y=88, max_right=590
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 128" width="840" height="128" role="img" aria-label="Turkish Customer NLU RAG - 97.1% Recall@5 and 96.0% Abstention">
  <style>.sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }}</style>
  <rect x="0.5" y="0.5" width="839" height="127" rx="14" fill="{t['canvas']}" stroke="{t['border']}" />
  <rect x="18" y="20" width="4" height="88" rx="2" fill="{t['accent']}" />

  <text x="34" y="32" class="mono" font-size="11" font-weight="700" fill="{t['accent_text']}" letter-spacing="0.6">{esc(kicker)}</text>
  <text x="34" y="58" class="sans" font-size="22" font-weight="800" fill="{t['text']}" letter-spacing="-0.3">{esc(title)}</text>
  <text x="34" y="78" class="sans" font-size="13" font-weight="500" fill="{t['muted']}">{esc(summary)}</text>

{tags_svg}

  <rect x="610" y="30" width="208" height="68" rx="10" fill="{t['accent_soft']}" stroke="{t['accent']}" />
  <text x="714" y="58" class="mono" font-size="14" font-weight="700" fill="{t['text']}" text-anchor="middle">{esc(badge_line1)}</text>
  <text x="714" y="80" class="mono" font-size="12" font-weight="600" fill="{t['accent_text']}" text-anchor="middle">{esc(badge_line2)}</text>

  <text x="822" y="22" class="sans" font-size="14" font-weight="700" fill="{t['accent_text']}" text-anchor="end">↗</text>
</svg>"""


def svg_bento_card(
    t: dict[str, str],
    kicker: str,
    title: str,
    line1: str,
    line2: str,
    tags: list[str],
) -> str:
    """High-legibility 2x2 Bento card (412x164) with transparent canvas and ↗ affordance."""
    check_fit(kicker, 11.0, 340, kind="mono", bold=True, letter_spacing=0.6)
    check_fit(title, 18.0, 366, kind="sans", bold=True)
    check_fit(line1, 13.0, 366, kind="sans", bold=False)
    check_fit(line2, 13.0, 366, kind="sans", bold=False)
    tags_svg = _render_tag_row(
        t, tags, start_x=22, y=122, max_right=392, font_size=10.5, height=24, pad_x=9, gap=7
    )
    aria = f"{title} - {line1} {line2}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 412 164" width="412" height="164" role="img" aria-label="{esc(aria)}">
  <style>.sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }}</style>
  <rect x="0.5" y="0.5" width="411" height="163" rx="14" fill="{t['canvas']}" stroke="{t['border']}" />
  <rect x="16" y="18" width="3" height="20" rx="1.5" fill="{t['accent']}" />

  <text x="27" y="32" class="mono" font-size="11" font-weight="700" fill="{t['accent_text']}" letter-spacing="0.6">{esc(kicker)}</text>
  <text x="390" y="33" class="sans" font-size="14" font-weight="700" fill="{t['accent_text']}" text-anchor="end">↗</text>

  <text x="22" y="64" class="sans" font-size="18" font-weight="800" fill="{t['text']}" letter-spacing="-0.2">{esc(title)}</text>
  <text x="22" y="88" class="sans" font-size="13" font-weight="500" fill="{t['muted']}">{esc(line1)}</text>
  <text x="22" y="106" class="sans" font-size="13" font-weight="500" fill="{t['muted']}">{esc(line2)}</text>

{tags_svg}
</svg>"""


def _render_comp_card(
    t: dict[str, str],
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    subtitle: str,
    badge: str | None = None,
    highlight: bool = False,
) -> str:
    """Render one competition/experience row card with optional right-aligned rank pill."""
    fill = t["accent_soft"] if highlight else t["pill"]
    stroke = t["accent"] if highlight else t["border"]
    badge_svg = ""
    title_max = w - 28
    if badge:
        bw = round(len(badge) * 10.0 * 0.68 + 16)
        bx = x + w - 12 - bw
        by = y + 12
        b_fill = t["canvas"] if highlight else t["panel"]
        b_stroke = t["accent"] if highlight else t["line"]
        b_text = t["accent_text"] if highlight else t["muted"]
        badge_svg = (
            f'\n  <rect x="{bx:.1f}" y="{by:.1f}" width="{bw}" height="22" rx="6" fill="{b_fill}" stroke="{b_stroke}" />'
            f'\n  <text x="{bx + bw / 2:.1f}" y="{by + 14.8:.1f}" class="mono" font-size="10" font-weight="700" fill="{b_text}" text-anchor="middle">{esc(badge)}</text>'
        )
        title_max = w - 28 - bw - 8
    check_fit(title, 13.5, title_max, kind="sans", bold=True, safety_margin=4)
    check_fit(subtitle, 12.0, w - 28, kind="sans", bold=False, safety_margin=8)
    return (
        f'  <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="8" fill="{fill}" stroke="{stroke}" />'
        f'\n  <text x="{x + 14:.1f}" y="{y + 27:.1f}" class="sans" font-size="13.5" font-weight="700" fill="{t["text"]}">{esc(title)}</text>'
        f'{badge_svg}'
        f'\n  <text x="{x + 14:.1f}" y="{y + 49:.1f}" class="sans" font-size="12" font-weight="500" fill="{t["muted"]}">{esc(subtitle)}</text>'
    )


def svg_competitions(t: dict[str, str]) -> str:
    """Balanced 3x3 + full-width Kaggle footer diagram (840x336)."""
    left_cards = [
        ("TEKNOFEST 2026 · APEX Robotics", "85.33 PDR · ROS2, LiDAR & OpenCV vision", None, False),
        ("TEKNOFEST 2027 · Air Defense", "Real-time CV detection · in preparation", None, False),
        ("Alfa Asistans · DL & AI Intern", "Jul–Aug 2026 · Wav2Vec2 + BERTurk fusion", None, False),
    ]
    right_cards = [
        ("Datathon 2026", "Teknofest Club · ~70% to 78% data leap", "1ST PLACE", True),
        ("TEKNOFEST Project Writing", "CreaDive · DamlaTerazi (AgriTech PDR)", "2ND PLACE", True),
        ("FEBITEK Datathon", "Data-centric tabular & competitive ML", "4TH / 29", False),
    ]
    kaggle_l1 = "Kaggle Notebooks Expert · 17+ public notebooks · 3 datasets (4.9k+ downloads)"
    kaggle_l2 = "Challenges: TEKNOFEST x Trendyol E-Com 2026 · Name That LLM · Gemma 4"
    check_fit(kaggle_l1, 13.0, 776, kind="sans", bold=True)
    check_fit(kaggle_l2, 12.0, 776, kind="sans", bold=False)

    cards_svg: list[str] = []
    for i, (title, sub, badge, hl) in enumerate(left_cards):
        cards_svg.append(_render_comp_card(t, 32, 54 + i * 68, 366, 62, title, sub, badge, hl))
    for i, (title, sub, badge, hl) in enumerate(right_cards):
        cards_svg.append(_render_comp_card(t, 442, 54 + i * 68, 366, 62, title, sub, badge, hl))
    joined_cards = "\n".join(cards_svg)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 336" width="840" height="336" role="img" aria-label="Competitions and Applied Experience: APEX TEKNOFEST 2026, TEKNOFEST 2027 Air Defense, Alfa Asistans Internship, Datathon 2026 1st Place, TEKNOFEST Club Project Writing 2nd Place Team CreaDive DamlaTerazi, FEBITEK 4th of 29, Kaggle Notebooks Expert">
  <style>.sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }}</style>
  <rect x="0.5" y="0.5" width="839" height="335" rx="14" fill="{t['canvas']}" stroke="{t['border']}" />

  <rect x="18" y="16" width="394" height="248" rx="12" fill="{t['panel']}" stroke="{t['border']}" />
  <text x="34" y="40" class="mono" font-size="11.5" font-weight="700" fill="{t['accent_text']}" letter-spacing="0.8">TEAM &amp; INDUSTRY</text>

  <rect x="428" y="16" width="394" height="248" rx="12" fill="{t['panel']}" stroke="{t['border']}" />
  <text x="444" y="40" class="mono" font-size="11.5" font-weight="700" fill="{t['accent_text']}" letter-spacing="0.8">COMPETITIVE ML &amp; AWARDS</text>

{joined_cards}

  <rect x="18" y="274" width="804" height="46" rx="10" fill="{t['panel']}" stroke="{t['border']}" />
  <rect x="18" y="284" width="3" height="26" rx="1.5" fill="{t['accent']}" />
  <text x="34" y="294" class="sans" font-size="13" font-weight="700" fill="{t['text']}">{esc(kaggle_l1)}</text>
  <text x="34" y="311" class="sans" font-size="12" font-weight="500" fill="{t['muted']}">{esc(kaggle_l2)}</text>
</svg>"""


RESEARCH_PILLARS = [
    (
        "DIYAK · CO-FOUNDER",
        "R&D Coordinator",
        "Weekly paper breakdowns",
        "& open code replications",
    ),
    (
        "GRANT PROPOSAL",
        "TUBITAK 2209-A · XAI",
        "Explainable AI study",
        "Status: Under Review",
    ),
    (
        "PAPER STUDY TRACK",
        "6 Deep Paper Notes",
        "V-JEPA 2 · I-JEPA · R1",
        "[MASK] · Transformer · WSP",
    ),
]


def svg_research_snapshot(t: dict[str, str]) -> str:
    """Balanced 3-column Research & DIYAK snapshot (840x154), zero Track 1/2 clash."""
    cols: list[str] = []
    col_w = 260
    gap = 12
    start_x = 18
    for i, (kicker, title, l1, l2) in enumerate(RESEARCH_PILLARS):
        cx = start_x + i * (col_w + gap)
        check_fit(kicker, 10.5, col_w - 28, kind="mono", bold=True, letter_spacing=0.6)
        check_fit(title, 15.0, col_w - 28, kind="sans", bold=True)
        check_fit(l1, 12.5, col_w - 28, kind="sans", bold=False)
        check_fit(l2, 12.5, col_w - 28, kind="sans", bold=False)
        cols.append(
            f'  <rect x="{cx}" y="18" width="{col_w}" height="118" rx="12" fill="{t["panel"]}" stroke="{t["border"]}" />\n'
            f'  <rect x="{cx + 16}" y="34" width="3" height="16" rx="1.5" fill="{t["accent"]}" />\n'
            f'  <text x="{cx + 27}" y="46" class="mono" font-size="10.5" font-weight="700" fill="{t["accent_text"]}" letter-spacing="0.6">{esc(kicker)}</text>\n'
            f'  <text x="{cx + 16}" y="76" class="sans" font-size="15" font-weight="700" fill="{t["text"]}">{esc(title)}</text>\n'
            f'  <text x="{cx + 16}" y="99" class="sans" font-size="12.5" font-weight="500" fill="{t["muted"]}">{esc(l1)}</text>\n'
            f'  <text x="{cx + 16}" y="117" class="sans" font-size="12.5" font-weight="500" fill="{t["muted"]}">{esc(l2)}</text>'
        )
    joined_cols = "\n".join(cols)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 154" width="840" height="154" role="img" aria-label="Research and DIYAK: Co-Founder and R&amp;D Coordinator, TUBITAK 2209-A Explainable AI Under Review, 6 Deep Technical Paper Notes including V-JEPA 2, I-JEPA, DeepSeek-R1, MASK, Transformer, WSP">
  <style>.sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }}</style>
  <rect x="0.5" y="0.5" width="839" height="153" rx="14" fill="{t['canvas']}" stroke="{t['border']}" />
{joined_cols}
</svg>"""


TOOL_ROWS = [
    ("CORE & DEEP LEARNING", ["Python", "PyTorch", "TensorFlow", "Hugging Face", "Transformers", "Diffusers / LoRA"]),
    ("VISION, DATA & AUDIO", ["OpenCV", "NumPy", "Pandas", "Scikit-learn", "Matplotlib", "Whisper / TTS"]),
    ("SYSTEMS & INFRA", ["Jupyter", "Git", "GitHub", "Docker", "PostgreSQL", "GitHub Actions"]),
]


def svg_tools(t: dict[str, str]) -> str:
    """Unified Tech Stack SVG (840x248) matching exact brand palette and transparent canvas."""
    parts: list[str] = []
    pill_w = 126
    pill_h = 38
    gap = 7
    start_x = 24
    for r_idx, (group_label, tools) in enumerate(TOOL_ROWS):
        hy = 30 + r_idx * 78
        py = hy + 10
        check_fit(group_label, 11.5, 420, kind="mono", bold=True, letter_spacing=0.9)
        parts.append(
            f'  <text x="{start_x}" y="{hy}" class="mono" font-size="11.5" font-weight="700" fill="{t["accent_text"]}" letter-spacing="0.9">{esc(group_label)}</text>'
        )
        for c_idx, tool in enumerate(tools):
            tx = start_x + c_idx * (pill_w + gap)
            fs = 12.0 if len(tool) >= 14 else 13.0
            check_fit(tool, fs, pill_w - 6, kind="sans", bold=False, safety_margin=4)
            parts.append(
                f'  <rect x="{tx}" y="{py}" width="{pill_w}" height="{pill_h}" rx="8" fill="{t["pill"]}" stroke="{t["border"]}" />\n'
                f'  <text x="{tx + pill_w / 2:.1f}" y="{py + 23.5:.1f}" class="sans" font-size="{fs}" font-weight="600" fill="{t["text"]}" text-anchor="middle">{esc(tool)}</text>'
            )
    body = "\n".join(parts)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 248" width="840" height="248" role="img" aria-label="Tech Stack 18 Tools: Python, PyTorch, TensorFlow, Hugging Face, Transformers, Diffusers LoRA, OpenCV, NumPy, Pandas, Scikit-learn, Matplotlib, Whisper TTS, Jupyter, Git, GitHub, Docker, PostgreSQL, GitHub Actions">
  <style>.sans {{ font-family: {FONT_SANS}; }} .mono {{ font-family: {FONT_MONO}; }}</style>
  <rect x="0.5" y="0.5" width="839" height="247" rx="14" fill="{t['canvas']}" stroke="{t['border']}" />
{body}
</svg>"""


def main() -> None:
    outs: list[Path] = []
    for tn, th in THEMES.items():
        outs.append(write_svg(f"hero-{tn}.svg", svg_hero(th)))
        for stem, label, w in CONTACT_PILLS:
            outs.append(write_svg(f"{stem}-{tn}.svg", svg_pill(th, label, w, height=32)))
        outs.append(write_svg(f"spec-rag-{tn}.svg", svg_flagship_rag(th)))
        for stem, kicker, title, l1, l2, tags in BENTO_CARDS:
            outs.append(write_svg(f"{stem}-{tn}.svg", svg_bento_card(th, kicker, title, l1, l2, tags)))
        for stem, label, w in DEMO_PILLS:
            outs.append(
                write_svg(f"{stem}-{tn}.svg", svg_pill(th, label, w, height=30, accent_border=True))
            )
        outs.append(write_svg(f"competitions-{tn}.svg", svg_competitions(th)))
        outs.append(write_svg(f"research-snapshot-{tn}.svg", svg_research_snapshot(th)))
        outs.append(write_svg(f"tools-{tn}.svg", svg_tools(th)))
    print(f"Generated {len(outs)} SVGs (max {max(p.stat().st_size for p in outs)} bytes)")


if __name__ == "__main__":
    main()
