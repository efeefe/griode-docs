#!/usr/bin/env python3
"""
Generate illustrated Kids & Beginners PDF editions of Griode in English,
designed especially for kids (~10 years old) and beginners with no music theory:

  - pdf/Griode-Kids-Guide.pdf   (Illustrated A4 portrait booklet in 8 Missions)
  - pdf/Griode-Kids-Poster.pdf  (2-page A4 landscape visual desk reference poster)

Requires: chromium
"""

import html
import os
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "pdf"

# Griode RGB Palette tuned for high contrast on screen & print
C = {
    "OFF": "#252936",
    "BLACK": "#252936",
    "GREY_LO": "#4b5563",
    "GREY_MD": "#cbd5e1",
    "WHITE": "#f8fafc",
    "ROSE": "#f9a8d4",
    "PINK_HI": "#ec4899",
    "PINK": "#f472b6",
    "RED_HI": "#ef4444",
    "RED_LO": "#991b1b",
    "AMBER_HI": "#f59e0b",
    "AMBER_LO": "#92400e",
    "AMBER_YELLOW": "#eab308",
    "YELLOW_HI": "#facc15",
    "YELLOW_LO": "#a16207",
    "LIME_GREEN": "#84cc16",
    "LIME": "#a3e635",
    "GREEN_HI": "#22c55e",
    "GREEN": "#16a34a",
    "GREEN_LO": "#166534",
    "SPRING": "#34d399",
    "CYAN_SKY": "#38bdf8",
    "SKY_HI": "#0ea5e9",
    "SKY_LO": "#075985",
    "BLUE_HI": "#3b82f6",
    "BLUE_LO": "#1e40af",
    "BLUE_ORCHID": "#818cf8",
    "ORCHID_HI": "#a855f7",
    "ORCHID_LO": "#6b21a8",
    "MAGENTA_HI": "#d946ef",
    "MAGENTA_LO": "#86198f",
    "MAGENTA_PINK": "#e879f9",
}

BAND_COLORS = [
    ("#ef4444", "1", "Red"),
    ("#f59e0b", "2", "Orange"),
    ("#facc15", "3", "Yellow"),
    ("#22c55e", "4", "Green"),
    ("#0ea5e9", "5", "Sky Blue"),
    ("#3b82f6", "6", "Blue"),
    ("#a855f7", "7", "Purple"),
    ("#d946ef", "8", "Magenta"),
    ("#991b1b", "9", "Dim Red"),
    ("#92400e", "10", "Dim Orange"),
    ("#a16207", "11", "Dim Yellow"),
    ("#166534", "12", "Dim Green"),
    ("#075985", "13", "Dim Sky"),
    ("#1e40af", "14", "Dim Blue"),
    ("#6b21a8", "15", "Dim Purple"),
    ("#86198f", "16", "Dim Mag."),
]


def text_color_for(bg_hex: str) -> str:
    h = bg_hex.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    lum = (0.299 * r + 0.587 * g + 0.114 * b) / 255.0
    return "#0f172a" if lum > 0.56 else "#f8fafc"


def render_launchpad_svg(
    title: str,
    subtitle: str = "",
    pads: dict | None = None,
    top_buttons: list | None = None,
    row_notes: dict | None = None,
    width: int = 330,
    compact: bool = False,
    rows: list | None = None,
    show_top: bool = True,
) -> str:
    pads = pads or {}
    row_list = rows if rows is not None else list(range(8, 0, -1))
    default_top = [
        ("OFF", "▲"), ("OFF", "▼"), ("OFF", "◀"), ("OFF", "▶"),
        ("ROSE", "M1"), ("ROSE", "M2"), ("ROSE", "M3"), ("ROSE", "M4"),
    ]
    top = top_buttons if top_buttons else default_top
    has_notes = bool(row_notes)

    pad_sz = 26 if compact else 30
    gap = 4 if compact else 5
    margin = 11 if compact else 14
    top_btn_r = 10 if compact else 12
    top_area = (top_btn_r * 2 + 10) if show_top else 0
    grid_w = 8 * pad_sz + 7 * gap
    grid_h = len(row_list) * pad_sz + (len(row_list) - 1) * gap
    frame_w = grid_w + 2 * margin
    frame_h = top_area + grid_h + 2 * margin
    note_w = (128 if compact else 168) if has_notes else 0
    total_w = frame_w + note_w + (8 if has_notes else 0)
    header_h = 0
    if title:
        header_h = (19 if compact else 25) + (12 if subtitle else 0)
    total_h = header_h + frame_h

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w} {total_h}" '
        f'width="{width}" style="max-width:100%;height:auto;display:block;">'
    ]

    if title:
        ty = 13 if compact else 17
        fs = 11.5 if compact else 13.5
        svg.append(
            f'<text x="0" y="{ty}" font-family="Bai Jamjuree, Inter, sans-serif" '
            f'font-size="{fs}" font-weight="700" fill="#0f172a">{html.escape(title)}</text>'
        )
        if subtitle:
            svg.append(
                f'<text x="0" y="{ty + 12}" font-family="Inter, sans-serif" '
                f'font-size="9.0" fill="#64748b">{html.escape(subtitle)}</text>'
            )

    fy = header_h
    svg.append(
        f'<rect x="0" y="{fy}" width="{frame_w}" height="{frame_h}" rx="13" '
        f'fill="#141722" stroke="#2c3245" stroke-width="1.3"/>'
    )

    if show_top:
        for idx, (ck, lbl) in enumerate(top):
            color = C.get(ck, ck)
            cx = margin + idx * (pad_sz + gap) + pad_sz / 2
            cy = fy + margin + top_btn_r
            tc = text_color_for(color)
            if ck not in ("OFF", "BLACK"):
                glow = f' stroke="{color}" stroke-opacity="0.45" stroke-width="2.2"'
            else:
                glow = ' stroke="#384056" stroke-width="0.8"'
            svg.append(
                f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{top_btn_r}" fill="{color}"{glow}/>'
            )
            fs_btn = 6.8 if len(lbl) > 3 else (7.3 if len(lbl) > 2 else (8.5 if compact else 9.5))
            svg.append(
                f'<text x="{cx:.1f}" y="{cy + 3.0:.1f}" text-anchor="middle" '
                f'font-family="Inter, sans-serif" font-size="{fs_btn}" font-weight="700" '
                f'fill="{tc}">{html.escape(lbl)}</text>'
            )

    grid_y0 = fy + margin + top_area
    for r_idx, row in enumerate(row_list):
        py = grid_y0 + r_idx * (pad_sz + gap)
        for col in range(1, 9):
            c_idx = col - 1
            px = margin + c_idx * (pad_sz + gap)
            ck, lbl = pads.get((row, col), ("OFF", ""))
            color = C.get(ck, ck)
            tc = text_color_for(color)
            stroke = "#363e54" if ck in ("OFF", "BLACK") else "rgba(255,255,255,0.22)"
            svg.append(
                f'<rect x="{px}" y="{py}" width="{pad_sz}" height="{pad_sz}" rx="5" '
                f'fill="{color}" stroke="{stroke}" stroke-width="0.7"/>'
            )
            if lbl:
                fs_p = 6.6 if len(lbl) >= 4 else (7.6 if len(lbl) == 3 else (8.8 if compact else 9.8))
                svg.append(
                    f'<text x="{px + pad_sz/2:.1f}" y="{py + pad_sz/2 + 3.0:.1f}" '
                    f'text-anchor="middle" font-family="DejaVu Sans Mono, Cousine, monospace" '
                    f'font-size="{fs_p}" font-weight="700" fill="{tc}">{html.escape(lbl)}</text>'
                )

        if row_notes and row in row_notes:
            nx = frame_w + 8
            ny = py + pad_sz / 2 + 3
            svg.append(
                f'<line x1="{frame_w - 3}" y1="{py + pad_sz/2:.1f}" '
                f'x2="{frame_w + 5}" y2="{py + pad_sz/2:.1f}" '
                f'stroke="#94a3b8" stroke-width="1"/>'
            )
            svg.append(
                f'<text x="{nx}" y="{ny:.1f}" font-family="Inter, sans-serif" '
                f'font-size="{8.0 if compact else 9.0}" font-weight="600" fill="#334155">'
                f'{html.escape(row_notes[row])}</text>'
            )

    svg.append("</svg>")
    return "".join(svg)


# ---------------------------------------------------------------------------
# Kids-Friendly Launchpad SVGs in English
# ---------------------------------------------------------------------------

def svg_cover_art() -> str:
    """Colorful musical rainbow heart on the Launchpad."""
    pads = {}
    heart = {
        (7, 2): "PINK_HI", (7, 3): "PINK_HI", (7, 6): "PINK_HI", (7, 7): "PINK_HI",
        (6, 1): "RED_HI",  (6, 2): "AMBER_HI", (6, 3): "YELLOW_HI", (6, 4): "PINK_HI",
        (6, 5): "PINK_HI", (6, 6): "GREEN_HI", (6, 7): "SKY_HI",    (6, 8): "ORCHID_HI",
        (5, 1): "RED_HI",  (5, 2): "AMBER_HI", (5, 3): "YELLOW_HI", (5, 4): "GREEN_HI",
        (5, 5): "SKY_HI",  (5, 6): "BLUE_HI",  (5, 7): "ORCHID_HI", (5, 8): "MAGENTA_HI",
        (4, 2): "AMBER_HI",(4, 3): "YELLOW_HI",(4, 4): "GREEN_HI",  (4, 5): "SKY_HI",
        (4, 6): "BLUE_HI", (4, 7): "ORCHID_HI",
        (3, 3): "YELLOW_HI",(3, 4): "GREEN_HI",(3, 5): "SKY_HI",    (3, 6): "BLUE_HI",
        (2, 4): "PINK_HI", (2, 5): "PINK_HI",
    }
    for (r, c), col in heart.items():
        pads[(r, c)] = (col, "")
    for pos, col in [((8, 1), "YELLOW_HI"), ((8, 8), "CYAN_SKY"), ((1, 1), "GREEN_HI"), ((1, 8), "MAGENTA_HI")]:
        pads[pos] = (col, "★")
    top = [
        ("RED_HI", "▲"), ("AMBER_HI", "▼"), ("GREEN_HI", "◀"), ("SKY_HI", "▶"),
        ("ROSE", "M1"), ("PINK_HI", "M2"), ("ROSE", "M3"), ("ROSE", "M4"),
    ]
    return render_launchpad_svg("", "", pads=pads, top_buttons=top, width=295)


def svg_full_piano(compact=False, width=285):
    major = {0, 2, 4, 5, 7, 9, 11}
    pads = {}
    for r in range(1, 9):
        for c in range(1, 9):
            n = (48 + 5 * (r - 1) + (c - 1)) % 12
            if n == 0:
                pads[(r, c)] = ("RED_HI", "★")
            elif n in major:
                pads[(r, c)] = ("GREY_MD", "")
            else:
                pads[(r, c)] = ("OFF", "")
    pads[(2, 4)] = ("PINK_HI", "♪")
    top = [
        ("RED_HI", "High"), ("RED_HI", "Low"), ("RED_HI", "◀"), ("RED_HI", "▶"),
        ("ROSE", "M1"), ("PINK_HI", "M2"), ("ROSE", "M3"), ("ROSE", "M4"),
    ]
    return render_launchpad_svg(
        "Mode 1: Full Piano",
        "★ = Home Note · Grey = Match · Pink = You playing!",
        pads=pads, top_buttons=top, compact=compact, width=width,
    )


def svg_magic_mode(compact=False, width=285):
    scale = [0, 2, 4, 5, 7, 9, 11]
    pads = {}
    for r in range(1, 9):
        for c in range(1, 9):
            idx = 3 * (r - 1) + (c - 1)
            n = scale[idx % len(scale)]
            if n == 0:
                pads[(r, c)] = ("GREEN_HI", "★")
            else:
                pads[(r, c)] = ("GREY_MD", "")
    pads[(4, 5)] = ("PINK_HI", "♪")
    top = [
        ("GREEN_HI", "High"), ("GREEN_HI", "Low"), ("GREEN_HI", "◀"), ("GREEN_HI", "▶"),
        ("ROSE", "M1"), ("PINK_HI", "M2"), ("ROSE", "M3"), ("ROSE", "M4"),
    ]
    return render_launchpad_svg(
        "Mode 2: Magic No-Wrong-Notes! (tap M2)",
        "ZERO unlit pads — every single square sounds great!",
        pads=pads, top_buttons=top, compact=compact, width=width,
    )


def svg_moods(compact=False, width=420):
    pads = {}
    for c in (1, 2, 4, 5, 6):
        pads[(8, c)] = ("MAGENTA_PINK", "")
    for c in range(1, 8):
        pads[(7, c)] = ("PINK_HI" if c == 1 else "MAGENTA_PINK", str(c))
    for c in (1, 2, 4, 5, 6):
        pads[(5, c)] = ("BLUE_ORCHID", "")
    for c in range(1, 8):
        pads[(4, c)] = ("PINK_HI", "")
    pads[(4, 8)] = ("GREY_LO", "▶!")
    modes = ["Hpy", "Jazz", "Myst", "Spc", "Rock", "Hero", "Spky"]
    for i, m in enumerate(modes, 1):
        pads[(2, i)] = ("PINK_HI" if i == 1 else "GREEN", m)
    extras = ["Drm", "Dsrt", "Mag", "Folk", "Egyt", "Blu"]
    for i, e in enumerate(extras, 1):
        pads[(1, i)] = ("GREEN", e)
    top = [
        ("OFF", "▲"), ("OFF", "▼"), ("OFF", "◀"), ("OFF", "▶"),
        ("PINK_HI", "M1"), ("ROSE", "M2"), ("ROSE", "M3"), ("ROSE", "M4"),
    ]
    notes = {
        8: "Pitch height (low / high)",
        7: "Pick starting home note (1–7)",
        5: "Turn extra notes on / off",
        4: "Lit notes · Col 8 = Listen!",
        2: "Moods 1: Happy to Spooky",
        1: "Moods 2: Desert, Egypt, Blues!",
    }
    return render_launchpad_svg(
        "Pick Your Music Mood (Press M1 Twice)",
        "Tap any green button at the bottom, then ▶! (Row 4, Col 8) to hear it!",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
    )


def svg_instrument_shop(compact=False, width=425):
    pads = {}
    for i, lbl in enumerate(["Snd1", "Snd2", "Drm1", "Drm2"], 1):
        pads[(8, i)] = ("PINK_HI" if i == 1 else "ROSE", lbl)
    fam7 = ["Pno", "Xyl", "Org", "Gtr", "Bas", "Vln", "Chr", "Trm"]
    fam6 = ["Sax", "Flt", "Syn", "Spc", "Sci", "Wld", "Prc", "FX!"]
    for i, lbl in enumerate(fam7, 1):
        pads[(7, i)] = ("PINK_HI" if i == 4 else "AMBER_YELLOW", lbl)
    for i, lbl in enumerate(fam6, 1):
        pads[(6, i)] = ("AMBER_YELLOW", lbl)
    for i in range(1, 9):
        pads[(5, i)] = ("PINK_HI" if i == 5 else "LIME_GREEN", str(i))
    for i in range(1, 3):
        pads[(4, i)] = ("PINK_HI" if i == 1 else "CYAN_SKY", f"V{i}")
    major = {0, 2, 4, 5, 7, 9, 11}
    for r in range(1, 4):
        for c in range(1, 9):
            n = (48 + 5 * (r - 1) + (c - 1)) % 12
            if n == 0:
                pads[(r, c)] = ("RED_HI", "★")
            elif n in major:
                pads[(r, c)] = ("GREY_MD", "")
    top = [
        ("RED_HI", "Prev"), ("RED_HI", "Next"), ("OFF", "Col-"), ("AMBER_HI", "Col+"),
        ("ROSE", "M1"), ("ROSE", "M2"), ("PINK_HI", "M3"), ("ROSE", "M4"),
    ]
    notes = {
        8: "Instruments or Drum Kits!",
        7: "Families 1–8 (Piano to Brass)",
        6: "Families 9–16 (Sax to FX!)",
        5: "Pick a sound in family (1–8)",
        4: "Sound variations (if lit)",
        2: "Mini-keyboard to TEST!",
    }
    return render_launchpad_svg(
        "Instrument Shop (Menu M3)",
        "Use ◀ / ▶ at the top to switch COLORS (another band member!)",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
    )


def svg_drums(compact=False, width=380, bottom_half_only=False):
    grid_labels = [
        ["Cr1", "Cr2", "Spl", "Chn", "Bel", "Rd2", "Rd1", ""],
        ["Tm1", "Tm2", "Tm3", "Tm4", "Fl1", "Fl2", "", "OHH"],
        ["ESn", "Snr", "Rim", "", "Clp", "Tmb", "", "CHH"],
        ["Kik", "Kk2", "", "", "Clv", "Cow", "", "PHH"],
    ]
    pads = {}
    for r_i, row_vals in enumerate(grid_labels):
        row = 4 - r_i
        for c_i, lbl in enumerate(row_vals):
            if lbl:
                pads[(row, c_i + 1)] = ("AMBER_HI", lbl)
    top = [
        ("AMBER_HI", "▲"), ("AMBER_HI", "▼"), ("AMBER_HI", "◀"), ("AMBER_HI", "▶"),
        ("ROSE", "M1"), ("PINK_HI", "M2"), ("ROSE", "M3"), ("ROSE", "M4"),
    ]
    notes = {
        4: "Cymbals (TSSH!)",
        3: "Toms + Open Hi-Hat",
        2: "Snare (POP!), Clap + Hi-Hat",
        1: "Kick (BOOM!) + Cowbell",
    }
    return render_launchpad_svg(
        "Drum Kit (Bottom 4 Rows)" if bottom_half_only else "Automatic Drum Kit (Menu M2)",
        "Appears when you pick Drm1/Drm2 in the Shop · M2 switches to 4×4",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
        rows=[4, 3, 2, 1] if bottom_half_only else None,
        show_top=not bottom_half_only,
    )


def svg_robot_setup(compact=False, width=420):
    pads = {}
    pads[(8, 1)] = ("PINK_HI", "ON")
    for i, lbl in enumerate(["1st", "Lst", "Up", "Dn", "Bnc"], 1):
        pads[(6, i)] = ("PINK_HI" if i == 5 else "ROSE", lbl)
    for i, lbl in enumerate(["8va", "Mel", "Fng"], 1):
        pads[(4, i)] = ("PINK_HI" if i == 2 else "ROSE", lbl)
    for i, lbl in enumerate(["1st", "Lst", "Low", "Hi", "Nxt"], 1):
        pads[(2, i)] = ("PINK_HI" if i == 1 else "ROSE", lbl)
    speeds = ["🐢", "2", "3", "4", "Norm", "6", "7", "🚀"]
    for i, lbl in enumerate(speeds, 1):
        pads[(1, i)] = ("OFF", lbl)
    top = [
        ("RED_HI", "▲"), ("RED_HI", "▼"), ("RED_HI", "◀"), ("RED_HI", "▶"),
        ("ROSE", "M1"), ("ROSE", "M2"), ("PINK_HI", "M3"), ("ROSE", "M4"),
    ]
    notes = {
        8: "Turn Robot ON / OFF!",
        6: "Order: Up, Down, Bouncing",
        4: "Power: Octaves / Melody Maker",
        2: "Start note (for Melodies)",
        1: "Speed (unlit! 🐢 → 🚀)",
    }
    return render_launchpad_svg(
        "Rhythm Robot — Power-On Screen (M3 × 2 → ▲)",
        "Light up the ON button at the very top-left corner!",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
    )


def svg_robot_steps(compact=False, width=320, show_notes=True):
    pat = [(4, 3, True), (1, 2, True), (3, 1, True), (1, 2, False)]
    pads = {}
    for col in range(1, 9):
        if col <= len(pat):
            v, g, has_m = pat[col - 1]
            pads[(1, col)] = ("PINK_HI" if col == 1 else "GREEN_HI", str(col))
            for r in range(2, 5):
                if g > r - 2:
                    pads[(r, col)] = ("SPRING" if has_m else "GREY_LO", "")
            for r in range(5, 9):
                if v > r - 5:
                    pads[(r, col)] = ("LIME" if has_m else "GREY_LO", "")
        else:
            pads[(1, col)] = ("GREY_LO", str(col))
    top = [
        ("RED_HI", "On"), ("RED_HI", "Melo"), ("RED_HI", "◀"), ("RED_HI", "▶"),
        ("ROSE", "M1"), ("ROSE", "M2"), ("PINK_HI", "M3"), ("ROSE", "M4"),
    ]
    notes = {
        7: "Loudness (soft / punchy)",
        3: "Note length (short / long)",
        1: "How many steps in the groove!",
    } if show_notes else None
    return render_launchpad_svg(
        "Robot: Steps & Groove" if not show_notes else "Rhythm Robot — Steps & Groove (Middle)",
        "Row 1 changes pattern length!" if not show_notes else "Tap Row 1 to change how many steps are in your groove!",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
    )


def svg_robot_melody(compact=False, width=320, show_notes=True):
    pads = {
        (1, 1): ("PINK_HI", "1"),
        (3, 2): ("GREEN_HI", "3"),
        (5, 3): ("GREEN_HI", "5"),
        (3, 4): ("GREEN_HI", "3"),
    }
    top = [
        ("RED_HI", "Step"), ("RED_HI", "▼"), ("RED_HI", "◀"), ("RED_HI", "▶"),
        ("ROSE", "M1"), ("ROSE", "M2"), ("PINK_HI", "M3"), ("ROSE", "M4"),
    ]
    notes = {
        8: "Super high note",
        5: "High note",
        3: "Middle note",
        1: "Home note (base)",
    } if show_notes else None
    return render_launchpad_svg(
        "Robot: Melody (▼)" if not show_notes else "Rhythm Robot — Draw Your Melody (▼)",
        "Move green lights up or down!" if not show_notes else "Each column = 1 step · Empty column = rest (silence)!",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
    )


def svg_glue_button(compact=False, width=230):
    pads = {(7, 2): ("PINK_HI", "GLUE")}
    top = [
        ("OFF", "▲"), ("OFF", "▼"), ("OFF", "◀"), ("OFF", "▶"),
        ("ROSE", "M1"), ("ROSE", "M2"), ("PINK_HI", "M3"), ("ROSE", "M4"),
    ]
    return render_launchpad_svg(
        "Glue Button (Press M3 Three Times)",
        "Tap (Row 7, Col 2) to play hands-free!",
        pads=pads, top_buttons=top, compact=compact, width=width,
    )


def svg_recorder(compact=False, width=410):
    pads = {}
    for r in range(1, 9):
        for c in range(1, 9):
            pads[(r, c)] = ("GREY_LO", "")
    pads[(8, 1)] = ("RED_HI", "Pno")
    pads[(8, 2)] = ("AMBER_HI", "Drm")
    pads[(7, 1)] = ("GREEN_HI", "Bas")
    top = [
        ("PINK_HI", "PLAY"), ("ROSE", "REC"), ("ROSE", "REW"), ("PINK_HI", "▶/❚❚"),
        ("PINK_HI", "M1"), ("ROSE", "M2"), ("ROSE", "M3"), ("ROSE", "M4"),
    ]
    notes = {
        8: "Slow blink=Play · Fast=Rec",
        7: "Each color = 1 instrument!",
        5: "Hold >1s → Edit / Beat Factory",
        4: "Hold + ◀ → Delete recording",
    }
    return render_launchpad_svg(
        "Song Recorder (Menu M1)",
        "64 recording slots to layer and loop instruments together!",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
    )


def svg_beat_factory(compact=False, width=405):
    pads = {}
    for r in (8, 7):
        for c in (1, 3, 5, 7):
            pads[(r, c)] = ("PINK_HI", "●")
        for c in (2, 4, 6, 8):
            pads[(r, c)] = ("WHITE", "·")
    pads[(8, 3)] = ("AMBER_HI", "▶")
    grid_labels = [
        ["Cr1", "Cr2", "Spl", "Chn", "Bel", "Rd2", "Rd1", ""],
        ["Tm1", "Tm2", "Tm3", "Tm4", "Fl1", "Fl2", "", "OHH"],
        ["ESn", "Snr", "Rim", "", "Clp", "Tmb", "", "CHH"],
        ["Kik", "Kk2", "", "", "Clv", "Cow", "", "PHH"],
    ]
    for r_i, row_vals in enumerate(grid_labels):
        row = 4 - r_i
        for c_i, lbl in enumerate(row_vals):
            if lbl:
                ck = "PINK_HI" if (row == 1 and c_i == 0) else "AMBER_HI"
                pads[(row, c_i + 1)] = (ck, lbl)
    top = [
        ("OFF", "Back"), ("OFF", "▼"), ("OFF", "◀"), ("OFF", "▶"),
        ("PINK_HI", "M1"), ("ROSE", "M2"), ("ROSE", "M3"), ("ROSE", "M4"),
    ]
    notes = {
        8: "Beat steps (Orange = Now)",
        7: "Pink = where Kick hits!",
        6: "White = other drum hits",
        2: "Pick your drum sound here!",
    }
    return render_launchpad_svg(
        "Beat Factory (Hold a Loop >1s → ▼)",
        "Pick a drum below and light up the steps on top!",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
    )


def svg_volume(compact=False, width=260):
    levels = [6, 7, 5, 8, 4, 6, 3, 5]
    colors = ["RED_HI", "AMBER_HI", "YELLOW_HI", "GREEN_HI", "SKY_HI", "BLUE_HI", "ORCHID_HI", "MAGENTA_HI"]
    pads = {}
    for col, (lvl, ck) in enumerate(zip(levels, colors), 1):
        for r in range(1, lvl + 1):
            pads[(r, col)] = (ck, str(col) if r == 1 else "")
    top = [
        ("OFF", "▲"), ("OFF", "▼"), ("OFF", "1–8"), ("OFF", "9–16"),
        ("ROSE", "M1"), ("ROSE", "M2"), ("ROSE", "M3"), ("PINK_HI", "M4"),
    ]
    return render_launchpad_svg(
        "Volume & Effects (M4 × 2)",
        "▲/▼ Volume ↔ Double ↔ Echo",
        pads=pads, top_buttons=top, compact=compact, width=width,
    )


def svg_speed(compact=False, width=260):
    NUMBERS = [
        "###  #  ### ### # # ### ### ### ### ###",
        "# #  #    #   # # # #   #     # # # # #",
        "# #  #  ### ### ### ### ###   # ### ###",
        "# #  #  #     #   #   # # #   # # #   #",
        "###  #  ### ###   # ### ###   # ### ###",
    ]
    pads = {}
    def draw_digit(d, row, col, ck):
        for line in range(5):
            dots = NUMBERS[line][4 * d : 4 * d + 3]
            for dot in range(3):
                if dots[dot] == "#":
                    pads[(row + 4 - line, col + dot)] = (ck, "")
    draw_digit(1, 3, 1, "RED_HI")
    draw_digit(2, 3, 3, "WHITE")
    draw_digit(0, 3, 6, "BLUE_HI")
    pads[(1, 1)] = ("PINK", "-10")
    pads[(1, 3)] = ("PINK", "-1")
    pads[(1, 6)] = ("PINK", "+1")
    pads[(1, 8)] = ("PINK", "+10")
    top = [
        ("OFF", "▲"), ("OFF", "▼"), ("OFF", "◀"), ("OFF", "▶"),
        ("ROSE", "M1"), ("ROSE", "M2"), ("ROSE", "M3"), ("PINK_HI", "M4"),
    ]
    return render_launchpad_svg(
        "Song Speed — BPM (M4 × 3)",
        "Left = slower · Right = faster!",
        pads=pads, top_buttons=top, compact=compact, width=width,
    )


def band_color_bar() -> str:
    chips = []
    for hex_c, num, name in BAND_COLORS:
        tc = text_color_for(hex_c)
        chips.append(
            f'<div class="ch-chip" style="background:{hex_c};color:{tc};">'
            f'<span class="ch-num">{num}</span><span class="ch-name">{name}</span></div>'
        )
    return '<div class="ch-bar">' + "".join(chips) + "</div>"


# ---------------------------------------------------------------------------
# PDF 1: Illustrated Kids Booklet (A4 Portrait)
# ---------------------------------------------------------------------------

def build_kids_book_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<title>Griode — Musical Guide for Young Explorers</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 16mm 15mm 16mm 15mm;
    @top-left {{
      content: "GRIODE · GUIDE FOR YOUNG EXPLORERS";
      font-family: "Bai Jamjuree", "Inter", sans-serif;
      font-size: 7.5pt;
      font-weight: 700;
      letter-spacing: 0.1em;
      color: #94a3b8;
    }}
    @top-right {{
      content: "Make music with lights!";
      font-family: "Inter", sans-serif;
      font-size: 7.5pt;
      color: #ec4899;
      font-weight: 600;
    }}
    @bottom-center {{
      content: "Page " counter(page) " of " counter(pages);
      font-family: "DejaVu Sans Mono", monospace;
      font-size: 8pt;
      color: #64748b;
    }}
  }}
  @page :first {{
    margin: 0;
    @top-left {{ content: none; }}
    @top-right {{ content: none; }}
    @bottom-center {{ content: none; }}
  }}

  * {{ box-sizing: border-box; }}
  body {{
    font-family: "Inter", "Roboto", sans-serif;
    font-size: 10pt;
    line-height: 1.55;
    color: #1e293b;
    margin: 0;
    padding: 0;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}

  /* Festive Cover */
  .cover {{
    width: 210mm;
    height: 297mm;
    background: linear-gradient(155deg, #131129 0%, #1d1844 50%, #2a143e 100%);
    color: #ffffff;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 22mm 20mm 18mm 20mm;
    page-break-after: always;
    position: relative;
    overflow: hidden;
  }}
  .rainbow-top {{
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 8px;
    background: linear-gradient(90deg, #ef4444, #f59e0b, #facc15, #22c55e, #0ea5e9, #a855f7, #ec4899);
  }}
  .cover-tag {{
    display: inline-block;
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 9.5pt;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    background: rgba(236, 72, 153, 0.22);
    border: 1px solid #f472b6;
    color: #fbcfe8;
    padding: 4px 12px;
    border-radius: 999px;
    margin-bottom: 12px;
  }}
  .cover h1 {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 52pt;
    font-weight: 700;
    line-height: 0.98;
    margin: 0 0 12px 0;
    letter-spacing: -0.02em;
  }}
  .cover .lead {{
    font-size: 14.5pt;
    color: #e2e8f0;
    max-width: 470px;
    line-height: 1.45;
    margin: 0;
  }}
  .cover-art {{
    display: flex;
    justify-content: center;
    margin: 10mm 0;
  }}
  .cover-art-box {{
    padding: 16px;
    border-radius: 22px;
    background: rgba(255, 255, 255, 0.05);
    border: 1.5px solid rgba(255, 255, 255, 0.12);
    box-shadow: 0 22px 55px rgba(0, 0, 0, 0.45);
  }}
  .badges {{
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 16px;
  }}
  .badge {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 9pt;
    font-weight: 700;
    padding: 5px 12px;
    border-radius: 999px;
    color: #0f172a;
  }}
  .cover-foot {{
    border-top: 1px solid rgba(255, 255, 255, 0.14);
    padding-top: 12px;
    display: flex;
    justify-content: space-between;
    font-size: 8.5pt;
    color: #cbd5e1;
  }}

  /* Mission Map (TOC) */
  .toc-page {{ page-break-after: always; }}
  .toc-title {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 24pt;
    font-weight: 700;
    color: #0f172a;
    margin: 0 0 5px 0;
  }}
  .toc-sub {{
    color: #475569;
    font-size: 10.2pt;
    margin: 0 0 18px 0;
  }}
  .mission-list {{
    display: flex;
    flex-direction: column;
    gap: 9px;
  }}
  .m-row {{
    display: flex;
    align-items: center;
    gap: 13px;
    padding: 10px 13px;
    border-radius: 12px;
    background: #f8fafc;
    border: 1.5px solid #e2e8f0;
  }}
  .m-num {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 11pt;
    font-weight: 700;
    color: #ffffff;
    border-radius: 9px;
    padding: 5px 11px;
    min-width: 84px;
    text-align: center;
    flex-shrink: 0;
  }}
  .m-info h3 {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 11.5pt;
    margin: 0 0 2px 0;
    color: #0f172a;
  }}
  .m-info p {{
    margin: 0;
    font-size: 8.8pt;
    color: #475569;
  }}

  /* Mission Sections */
  .mission {{
    page-break-before: always;
  }}
  .mission-banner {{
    border-radius: 13px;
    padding: 12px 16px;
    color: #ffffff;
    margin-bottom: 14px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  .mission-banner .kicker {{
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 8pt;
    font-weight: 700;
    letter-spacing: 0.14em;
    opacity: 0.9;
    text-transform: uppercase;
  }}
  .mission-banner h1 {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 19pt;
    margin: 2px 0 3px 0;
    line-height: 1.15;
  }}
  .mission-banner p {{
    margin: 0;
    font-size: 9.2pt;
    opacity: 0.93;
  }}

  h2 {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 13pt;
    font-weight: 700;
    color: #0f172a;
    margin: 14px 0 6px 0;
    padding-bottom: 3px;
    border-bottom: 2px solid #f1f5f9;
    break-after: avoid;
  }}
  p {{ margin: 0 0 8px 0; }}
  ul, ol {{ margin: 0 0 9px 0; padding-left: 20px; }}
  li {{ margin-bottom: 4px; }}

  .btn {{
    display: inline-block;
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 8.2pt;
    font-weight: 700;
    padding: 1px 6px;
    border-radius: 5px;
    background: #141722;
    color: #ffffff;
    vertical-align: baseline;
  }}
  .btn-pink {{
    background: #ec4899;
    color: #ffffff;
  }}
  code {{
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 8.4pt;
    background: #f1f5f9;
    padding: 1px 5px;
    border-radius: 4px;
    border: 0.6px solid #e2e8f0;
  }}

  .challenge {{
    background: #fef9c3;
    border: 1.5px solid #facc15;
    border-left: 5px solid #eab308;
    border-radius: 10px;
    padding: 10px 13px;
    margin: 10px 0 12px 0;
    break-inside: avoid;
  }}
  .challenge-title {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 10.5pt;
    font-weight: 700;
    color: #854d0e;
    margin: 0 0 5px 0;
  }}
  .tip {{
    background: #eff6ff;
    border: 1.5px solid #bfdbfe;
    border-left: 5px solid #3b82f6;
    border-radius: 10px;
    padding: 9px 13px;
    margin: 9px 0 11px 0;
    break-inside: avoid;
  }}
  .tip-title {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 10pt;
    font-weight: 700;
    color: #1d4ed8;
    margin: 0 0 4px 0;
  }}
  .adult-box {{
    background: #f8fafc;
    border: 1.5px dashed #94a3b8;
    border-radius: 10px;
    padding: 11px 14px;
    margin-top: 14px;
    font-size: 8.8pt;
    color: #334155;
    break-inside: avoid;
  }}
  .adult-box h3 {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 10.5pt;
    margin: 0 0 6px 0;
    color: #0f172a;
  }}

  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 8px 0 11px 0;
    font-size: 8.8pt;
  }}
  thead {{ display: table-header-group; }}
  tr {{ break-inside: avoid; }}
  th {{
    background: #141722;
    color: #ffffff;
    font-family: "Bai Jamjuree", sans-serif;
    text-align: left;
    padding: 6px 8px;
  }}
  td {{
    padding: 5.5px 8px;
    border: 1px solid #e2e8f0;
    vertical-align: top;
  }}
  tbody tr:nth-child(even) {{ background: #f8fafc; }}

  .svg-single {{
    background: #f8fafc;
    border: 1.5px solid #e2e8f0;
    border-radius: 12px;
    padding: 10px 14px;
    margin: 10px 0 12px 0;
    display: flex;
    justify-content: center;
    break-inside: avoid;
  }}
  .svg-row {{
    display: flex;
    gap: 12px;
    margin: 10px 0 12px 0;
    break-inside: avoid;
  }}
  .svg-card {{
    flex: 1;
    background: #f8fafc;
    border: 1.5px solid #e2e8f0;
    border-radius: 12px;
    padding: 10px;
    display: flex;
    justify-content: center;
  }}

  .ch-bar {{
    display: grid;
    grid-template-columns: repeat(8, 1fr);
    gap: 4px;
    margin: 8px 0 10px 0;
    break-inside: avoid;
  }}
  .ch-chip {{
    border-radius: 6px;
    padding: 5px 3px;
    text-align: center;
    font-size: 7.2pt;
    font-weight: 700;
    display: flex;
    flex-direction: column;
    line-height: 1.18;
  }}
  .ch-num {{ font-family: "DejaVu Sans Mono", monospace; font-size: 8.8pt; }}
  .ch-name {{ font-weight: 600; }}

  .genius-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
    margin: 10px 0 12px 0;
    break-inside: avoid;
  }}
  .g-card {{
    border-radius: 10px;
    padding: 10px 12px;
    text-align: center;
    font-size: 8.8pt;
  }}
  .g-card .g-title {{
    display: block;
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 11pt;
    font-weight: 700;
    margin-bottom: 4px;
  }}
</style>
</head>
<body>

<!-- ==================== COVER ==================== -->
<section class="cover">
  <div class="rainbow-top"></div>
  <div>
    <div class="cover-tag">Illustrated Guide · For Kids &amp; Beginners</div>
    <h1>Griode</h1>
    <p class="lead">
      Turn your Launchpad into a glowing band full of lights and sounds — no sheet music or music theory required!
    </p>
  </div>

  <div class="cover-art">
    <div class="cover-art-box">
      {svg_cover_art()}
    </div>
  </div>

  <div>
    <div class="badges">
      <span class="badge" style="background:#facc15;">Zero-Wrong-Notes Mode!</span>
      <span class="badge" style="background:#4ade80;">Drums + 100 Instruments</span>
      <span class="badge" style="background:#38bdf8;">Rhythm Robot</span>
      <span class="badge" style="background:#f472b6;">Beat Factory</span>
      <span class="badge" style="background:#c084fc;">Simon Says Game</span>
    </div>
    <div class="cover-foot">
      <span>Griode was invented by Jérôme Petazzoni so his young nephews could make music!</span>
      <span>8 Fun Missions</span>
    </div>
  </div>
</section>

<!-- ==================== MISSION MAP (TOC) ==================== -->
<section class="toc-page">
  <h1 class="toc-title">Your 8 Musical Missions</h1>
  <p class="toc-sub">You don't have to read it all at once! Pick a mission, plug in your Launchpad, and try it right away.</p>

  <div class="mission-list">
    <div class="m-row">
      <div class="m-num" style="background:#ec4899;">MISSION 1</div>
      <div class="m-info">
        <h3>Meet Your Glowing Grid</h3>
        <p>Discover the 64 colorful square pads, the 4 arrows, and the super simple rule of the 4 Menus up top.</p>
      </div>
    </div>
    <div class="m-row">
      <div class="m-num" style="background:#22c55e;">MISSION 2</div>
      <div class="m-info">
        <h3>Play Music With Zero Wrong Notes!</h3>
        <p>Turn on Magic Mode, play triangle chords, and pick cool moods (Happy, Spacey, Desert, Blues).</p>
      </div>
    </div>
    <div class="m-row">
      <div class="m-num" style="background:#f59e0b;">MISSION 3</div>
      <div class="m-info">
        <h3>The Instrument Shop &amp; Drum Kit</h3>
        <p>Swap piano for electric guitar, flute, space synths, wild sound effects, and full drum kits!</p>
      </div>
    </div>
    <div class="m-row">
      <div class="m-num" style="background:#0ea5e9;">MISSION 4</div>
      <div class="m-info">
        <h3>Build Your Own Band (16 Colors!)</h3>
        <p>Keep a different instrument in every color and jam together with friends using multiple Launchpads.</p>
      </div>
    </div>
    <div class="m-row">
      <div class="m-num" style="background:#a855f7;">MISSION 5</div>
      <div class="m-info">
        <h3>The Rhythm Robot &amp; Glue Button</h3>
        <p>Hold just 1 finger and let the robot play video-game grooves and melodies — even completely hands-free!</p>
      </div>
    </div>
    <div class="m-row">
      <div class="m-num" style="background:#ef4444;">MISSION 6</div>
      <div class="m-info">
        <h3>Song Recorder &amp; Beat Factory</h3>
        <p>Record layers of instruments in loops and draw tight drum beats right on the glowing squares.</p>
      </div>
    </div>
    <div class="m-row">
      <div class="m-num" style="background:#14b8a6;">MISSION 7</div>
      <div class="m-info">
        <h3>Simon Says Game (Repeat the Tune!)</h3>
        <p>Watch Griode play, wait for the yellow flash, and repeat the melody to light up the green win flash!</p>
      </div>
    </div>
    <div class="m-row">
      <div class="m-num" style="background:#6366f1;">MISSION 8</div>
      <div class="m-info">
        <h3>Volume, Stadium Echo &amp; Speed (+ Note for Adults)</h3>
        <p>Turn instruments up, add spacey echo, speed up or slow down the beat, plus handy tips for adults.</p>
      </div>
    </div>
  </div>
</section>

<!-- ==================== MISSION 1 ==================== -->
<section class="mission">
  <div class="mission-banner" style="background:linear-gradient(120deg, #be185d, #ec4899);">
    <div>
      <div class="kicker">Mission 01</div>
      <h1>Meet Your Glowing Grid</h1>
      <p>How the 64 colorful squares, the 4 arrows, and the 4 top menus work.</p>
    </div>
  </div>

  <p><strong>Griode</strong> uses two groups of buttons on your Launchpad:</p>
  <ul>
    <li><strong>The 64 square pads in the middle:</strong> your musical playground! Play piano, hit drums, pick instruments, and design rhythms. <em>(On a Launchpad Pro, tapping softly plays quietly and hitting harder plays louder!)</em></li>
    <li><strong>The 8 round buttons along the top:</strong> the first 4 on the left are the <strong>Arrows</strong> (<span class="btn">▲</span> <span class="btn">▼</span> <span class="btn">◀</span> <span class="btn">▶</span>), and the 4 on the right are the <strong>4 Menus</strong> (<span class="btn btn-pink">M1</span> <span class="btn btn-pink">M2</span> <span class="btn btn-pink">M3</span> <span class="btn btn-pink">M4</span>).</li>
  </ul>

  <table>
    <thead><tr><th>Launchpad Model</th><th>4 Arrows</th><th>M1</th><th>M2</th><th>M3</th><th>M4</th></tr></thead>
    <tbody>
      <tr><td><strong>Launchpad Pro</strong></td><td>▲ ▼ ◀ ▶</td><td><code>SESSION</code></td><td><code>NOTE</code></td><td><code>DEVICE</code></td><td><code>USER</code></td></tr>
      <tr><td><strong>Launchpad MK2 / S</strong></td><td>▲ ▼ ◀ ▶</td><td><code>SESSION</code></td><td><code>USER 1</code></td><td><code>USER 2</code></td><td><code>MIXER</code></td></tr>
      <tr><td><strong>Launchpad Mini</strong></td><td><code>1 2 3 4</code></td><td><code>5</code></td><td><code>6</code></td><td><code>7</code></td><td><code>8</code></td></tr>
    </tbody>
  </table>

  <h2>The Golden Rule of the 4 Menus</h2>
  <p>Look at the 4 menu buttons at the top right:</p>
  <ul>
    <li>The menu you're in right now glows <strong>bright pink</strong>. The other 3 glow <strong>pale pink</strong>.</li>
    <li><strong>To jump to another menu:</strong> press a different menu button!</li>
    <li><strong>To flip screens inside the same menu:</strong> press the <strong>bright pink</strong> button <strong>again</strong>!</li>
  </ul>

  <table>
    <thead><tr><th>Menu</th><th>What's inside? (press the same button again to flip!)</th></tr></thead>
    <tbody>
      <tr><td><span class="btn btn-pink">M1</span></td><td><strong>1. Song Recorder</strong> (and Beat Factory!) &nbsp;·&nbsp; <strong>2. Music Moods (Scales)</strong></td></tr>
      <tr><td><span class="btn btn-pink">M2</span> <em>(start)</em></td><td><strong>Keyboard to Play!</strong> Press <span class="btn btn-pink">M2</span> again to switch keyboard styles!</td></tr>
      <tr><td><span class="btn btn-pink">M3</span></td><td><strong>1. Instrument Shop</strong> &nbsp;·&nbsp; <strong>2. Rhythm Robot</strong> &nbsp;·&nbsp; <strong>3. Glue Button</strong></td></tr>
      <tr><td><span class="btn btn-pink">M4</span></td><td><strong>1. Color Rainbow</strong> &nbsp;·&nbsp; <strong>2. Volume &amp; Effects</strong> &nbsp;·&nbsp; <strong>3. Song Speed (BPM)</strong></td></tr>
    </tbody>
  </table>

  <div class="challenge">
    <div class="challenge-title">Quick Challenge — Try the 4 Menus Right Now!</div>
    <ol style="margin-bottom:0;">
      <li>Press <span class="btn btn-pink">M4</span> once: see the rainbow of colors? Press <span class="btn btn-pink">M4</span> again to see the volume bars, and once more to see the giant glowing <strong>120</strong>!</li>
      <li>Now press <span class="btn btn-pink">M2</span> to jump right back to your main keyboard. Easy!</li>
    </ol>
  </div>
</section>

<!-- ==================== MISSION 2 ==================== -->
<section class="mission">
  <div class="mission-banner" style="background:linear-gradient(120deg, #15803d, #22c55e);">
    <div>
      <div class="kicker">Mission 02</div>
      <h1>Play Music With Zero Wrong Notes!</h1>
      <p>Discover Magic Mode, Magic Triangle Chords, and 13 Musical Moods.</p>
    </div>
  </div>

  <p>When Griode turns on, you start right inside <span class="btn btn-pink">M2</span> ready to play! Press <span class="btn btn-pink">M2</span> <strong>again</strong> to cycle through <strong>3 ways to play</strong>:</p>

  <div class="svg-row">
    <div class="svg-card">{svg_full_piano(width=285)}</div>
    <div class="svg-card">{svg_magic_mode(width=285)}</div>
  </div>

  <ul>
    <li><strong>Mode 1 — Full Piano:</strong> Colored pads <strong>(★)</strong> are your "home note" (a great place to start and end!). <strong>Grey</strong> pads match the song. <strong>Unlit</strong> pads are extra notes.</li>
    <li><strong>Mode 2 — Magic No-Wrong-Notes (press <span class="btn btn-pink">M2</span> once):</strong> Griode <strong>hides every note that doesn't fit</strong>! Now <strong>ALL 64 squares</strong> sound great together — slide your fingers anywhere and never hit a clunker!</li>
    <li><strong>Mode 3 — Magic Triangles (press <span class="btn btn-pink">M2</span> twice):</strong> Press <strong>3 touching pads that form a triangle</strong> and hear a real musical chord!</li>
    <li><strong>Arrows on the keyboard:</strong> <span class="btn">▲</span> makes the sound higher, <span class="btn">▼</span> makes it deeper, and <span class="btn">◀</span> / <span class="btn">▶</span> nudge it just a tiny bit.</li>
  </ul>

  <h2>Picking Your Song's "Mood" (Press <span class="btn btn-pink">M1</span> Twice)</h2>
  <p>Want a happy song, a spooky mystery, a desert adventure, or a blues solo? Press <span class="btn btn-pink">M1</span> twice to open the <strong>Mood Picker</strong>:</p>

  <div class="svg-single">{svg_moods(width=435)}</div>

  <table>
    <thead><tr><th>Row 2 (Upper Green Row)</th><th>Vibe</th><th>Row 1 (Bottom Green Row)</th><th>Vibe</th></tr></thead>
    <tbody>
      <tr><td><strong>1. Happy</strong> (Major)</td><td>Bright, upbeat, pop!</td><td><strong>1. Dramatic</strong> (Harm. Minor)</td><td>Grand &amp; classical</td></tr>
      <tr><td><strong>2. Jazz / Funk</strong> (Dorian)</td><td>Groovy &amp; danceable</td><td><strong>2. Desert</strong> (Arabic)</td><td>Adventure in the dunes!</td></tr>
      <tr><td><strong>3. Mysterious</strong> (Phrygian)</td><td>Spanish / quest vibe</td><td><strong>3. Magical</strong> (Hung. Minor)</td><td>Enchanted mystery</td></tr>
      <tr><td><strong>4. Spacey</strong> (Lydian)</td><td>Dreamy sci-fi movie!</td><td><strong>4. Medieval</strong> (Hungarian)</td><td>Castles &amp; folklore</td></tr>
      <tr><td><strong>5. Rock</strong> (Mixolydian)</td><td>Pure road-trip energy</td><td><strong>5. Egypt</strong> (Freygish)</td><td>Pyramids &amp; flamenco</td></tr>
      <tr><td><strong>6. Heroic</strong> (Natural Minor)</td><td>Serious &amp; emotional</td><td><strong>6. Blues!</strong></td><td>Awesome for solos!</td></tr>
      <tr><td><strong>7. Spooky</strong> (Locrian)</td><td>Suspense movie!</td><td colspan="2"><em>Tap <strong>▶!</strong> (Row 4, Col 8) to preview the whole mood!</em></td></tr>
    </tbody>
  </table>

  <div class="challenge">
    <div class="challenge-title">Music Challenge — Become a Blues Star in 10 Seconds!</div>
    <ol style="margin-bottom:0;">
      <li>Press <span class="btn btn-pink">M1</span> <strong>twice</strong> and tap the <strong>6th green button on the bottom row</strong> (<strong>Blues</strong>).</li>
      <li>Tap <strong>▶!</strong> on Row 4, Col 8 to listen to the Blues mood!</li>
      <li>Press <span class="btn btn-pink">M2</span>, then <span class="btn btn-pink">M2</span> again (<strong>Magic No-Wrong-Notes Mode</strong>), and improvise your first solo!</li>
    </ol>
  </div>
</section>

<!-- ==================== MISSION 3 ==================== -->
<section class="mission">
  <div class="mission-banner" style="background:linear-gradient(120deg, #b45309, #f59e0b);">
    <div>
      <div class="kicker">Mission 03</div>
      <h1>The Instrument Shop &amp; Drum Kit</h1>
      <p>Hundreds of awesome sounds — from electric guitar and magic bells to full drum kits!</p>
    </div>
  </div>

  <p>Press <span class="btn btn-pink">M3</span> to open the <strong>Instrument Shop</strong>. The top rows pick your sound, and the <strong>bottom 3 rows</strong> work as a live mini-keyboard so you can test it right away!</p>

  <div class="svg-single">{svg_instrument_shop(width=445)}</div>

  <table>
    <thead><tr><th>Row 7 (Upper Yellow — Cols 1 to 8)</th><th>Row 6 (Lower Yellow — Cols 1 to 8)</th></tr></thead>
    <tbody>
      <tr><td><strong>1. Piano</strong> · <strong>2. Xylophone &amp; Bells</strong></td><td><strong>1. Saxophone</strong> · <strong>2. Flute &amp; Ocarina</strong></td></tr>
      <tr><td><strong>3. Organ &amp; Accordion</strong> · <strong>4. Guitar</strong></td><td><strong>3. Lead Synth</strong> · <strong>4. Spacey / Cloud Pad</strong></td></tr>
      <tr><td><strong>5. Bass</strong> (and 80s Bass!) · <strong>6. Violin &amp; Harp</strong></td><td><strong>5. Sci-Fi FX</strong> · <strong>6. World Instruments</strong></td></tr>
      <tr><td><strong>7. Choir &amp; Orchestra</strong> · <strong>8. Trumpet &amp; Brass</strong></td><td><strong>7. Percussion</strong> (Bells/Taiko) · <strong>8. Wild FX!</strong></td></tr>
    </tbody>
  </table>

  <div class="tip">
    <div class="tip-title">Secret Arrow Trick in the Shop</div>
    Use <span class="btn">▲</span> and <span class="btn">▼</span> to step straight from one sound to the next, one by one!
  </div>

  <h2>Playing Drums!</h2>
  <p>On <strong>Row 8</strong> (the pink top row), the first buttons are musical instruments (<code>Snd1</code>, <code>Snd2</code>) and the next ones are <strong>Drum Kits</strong> (<code>Drm1</code>, <code>Drm2</code>)! As soon as you tap a drum kit and return to <span class="btn btn-pink">M2</span>, your Launchpad turns into a <strong>drum kit</strong> on the bottom 4 rows:</p>

  <div class="svg-single">{svg_drums(width=430)}</div>

  <p><em>Cool trick:</em> While on drums, pressing <span class="btn btn-pink">M2</span> switches between the big 4×8 kit and a compact 4×4 kit in the bottom-left corner!</p>
</section>

<!-- ==================== MISSION 4 ==================== -->
<section class="mission">
  <div class="mission-banner" style="background:linear-gradient(120deg, #0369a1, #0ea5e9);">
    <div>
      <div class="kicker">Mission 04</div>
      <h1>Build Your Own Band (16 Colors!)</h1>
      <p>Every color saves its own instrument — you can have 16 band members ready at once!</p>
    </div>
  </div>

  <p>Griode has <strong>16 different colors</strong> (channels). Each color works like its own band member and remembers whichever instrument you gave it!</p>

  {band_color_bar()}

  <h2>How to Switch Colors (Band Members)</h2>
  <ol>
    <li>Press <span class="btn btn-pink">M3</span> to open the <strong>Instrument Shop</strong>.</li>
    <li>Press <span class="btn">▶</span> (Right) to go to the next color, or <span class="btn">◀</span> (Left) to go back!
      <br/><em>Notice that the <span class="btn">◀</span> and <span class="btn">▶</span> arrows light up in the neighbor's color!</em></li>
    <li>Pick an instrument for that color, then press <span class="btn btn-pink">M2</span> to play it.</li>
  </ol>

  <div class="challenge">
    <div class="challenge-title">4-Color Band Challenge!</div>
    <p>Try building this super fun band:</p>
    <ul style="margin-bottom:0;">
      <li><strong>Color 1 (Red):</strong> Piano or Electric Guitar (Row 7, Col 1 or 4)</li>
      <li><strong>Color 2 (Orange):</strong> Press <span class="btn">▶</span> in <span class="btn btn-pink">M3</span> and pick a <strong>Drum Kit</strong> (Row 8, Col 3)!</li>
      <li><strong>Color 3 (Yellow):</strong> Press <span class="btn">▶</span> and pick a <strong>Synth Bass</strong> (Row 7 Col 5 → Row 5 Col 7)!</li>
      <li><strong>Color 4 (Green):</strong> Press <span class="btn">▶</span> and pick a <strong>Spacey Synth</strong> (Row 6, Col 3 or 4)!</li>
    </ul>
  </div>

  <div class="tip">
    <div class="tip-title">Jam With Friends!</div>
    Plug <strong>2 or more Launchpads</strong> into the same computer or Raspberry Pi and each person can pick their own color (one on drums, one on bass, one on solo!) — everyone plays together in the same mood and speed!
  </div>
</section>

<!-- ==================== MISSION 5 ==================== -->
<section class="mission">
  <div class="mission-banner" style="background:linear-gradient(120deg, #6b21a8, #a855f7);">
    <div>
      <div class="kicker">Mission 05</div>
      <h1>The Rhythm Robot &amp; Glue Button</h1>
      <p>Play video-game beats and electronic melodies with one finger — or even hands-free!</p>
    </div>
  </div>

  <p>The <strong>Rhythm Robot</strong> (Arpeggiator) lives on the <strong>2nd screen of <span class="btn btn-pink">M3</span></strong> (press <span class="btn btn-pink">M3</span> twice). It has <strong>3 mini-screens</strong> you switch between using <span class="btn">▲</span> and <span class="btn">▼</span>:</p>

  <h2>1. Power-On Screen (<span class="btn">▲</span> Up)</h2>
  <div class="svg-single">{svg_robot_setup(width=435)}</div>

  <ul>
    <li><strong>ON Button (Row 8, Col 1):</strong> Make it glow <strong>bright pink</strong> to wake up the Robot!</li>
    <li><strong>Row 6 (Order):</strong> Hold multiple pads at once and the Robot plays them in sequence! Try <strong>3 (Up)</strong>, <strong>4 (Down)</strong>, or <strong>5 (Bouncing!)</strong>.</li>
    <li><strong>Row 4 (Superpower):</strong>
      <ul>
        <li><strong>Col 1 (8va):</strong> Jumps between low and high octaves (awesome for 80s synth music!).</li>
        <li><strong>Col 2 (Mel):</strong> <strong>Melody Maker!</strong> Hold just 1 pad on the keyboard and the Robot plays the tune you drew on the Melody Screen in your song's mood!</li>
      </ul>
    </li>
    <li><strong>Row 1 (Speed — unlit, but works!):</strong> From left (super slow 🐢) to right (turbo fast 🚀). Button 5 is normal speed!</li>
  </ul>

  <h2>2. Steps &amp; Melody Screens (<span class="btn">▼</span> Down)</h2>
  <div class="svg-row">
    <div class="svg-card">{svg_robot_steps(width=295)}</div>
    <div class="svg-card">{svg_robot_melody(width=295)}</div>
  </div>

  <h2>3. The Glue Button — Hands-Free! (Press <span class="btn btn-pink">M3</span> Three Times)</h2>
  <div class="svg-single">{svg_glue_button(width=235)}</div>
  <p>Light up <strong>(Row 7, Col 2)</strong> in bright pink! Now tap any note on the keyboard (<span class="btn btn-pink">M2</span>) and it <strong>sticks on and keeps playing by itself</strong> (and if the Robot is ON, the groove keeps going non-stop!). Tap the same note again to unstick it, or turn the Glue Button OFF to stop everything.</p>

  <div class="challenge">
    <div class="challenge-title">Ninja Challenge — Hands-Free Video-Game Soundtrack!</div>
    <ol style="margin-bottom:0;">
      <li>On Color 1, pick a <strong>Lead Synth</strong> (<span class="btn btn-pink">M3</span> → Row 6, Col 3).</li>
      <li>Press <span class="btn btn-pink">M3</span> again (Robot) → press <span class="btn">▲</span> → turn on <strong>ON</strong> <code>(8,1)</code> and <strong>Mel</strong> <code>(4,2)</code>.</li>
      <li>Press <span class="btn">▼</span> twice (Melody Screen) and draw a staircase going up and down!</li>
      <li>Press <span class="btn btn-pink">M3</span> once more and turn on the <strong>Glue Button</strong> <code>(7,2)</code>.</li>
      <li>Go to <span class="btn btn-pink">M2</span> and tap 1 note — your soundtrack is looping by itself! Now switch to Color 2 (<span class="btn btn-pink">M3</span> → <span class="btn">▶</span>) and play drums on top!</li>
    </ol>
  </div>
</section>

<!-- ==================== MISSION 6 ==================== -->
<section class="mission">
  <div class="mission-banner" style="background:linear-gradient(120deg, #b91c1c, #ef4444);">
    <div>
      <div class="kicker">Mission 06</div>
      <h1>Song Recorder &amp; Beat Factory</h1>
      <p>Record your own song layer by layer and draw tight drum beats on the glowing squares!</p>
    </div>
  </div>

  <p>Press <span class="btn btn-pink">M1</span> to open the <strong>Song Recorder</strong>! All 64 squares are slots where you can save recordings that play over and over in a loop.</p>

  <div class="svg-single">{svg_recorder(width=420)}</div>

  <div class="tip">
    <div class="tip-title">Heads-Up Before You Start!</div>
    Right after Griode boots up, <span class="btn btn-pink">M1</span> starts in <strong>Simon Says Game Mode</strong>. To record or play your loops, always press <span class="btn">▼</span> (<strong>REC</strong>) or <span class="btn">▲</span> (<strong>PLAY</strong>) first!
  </div>

  <h2>How to Make Your First Recording (Step by Step)</h2>
  <ol>
    <li>Press <span class="btn btn-pink">M1</span>, then press <span class="btn">▼</span> (<strong>REC Mode</strong>).</li>
    <li>Tap an empty grey square — it lights up in your instrument's color and <strong>blinks super fast</strong>!</li>
    <li>Press <span class="btn">◀</span> (rewind to start) and then <span class="btn">▶</span> (<strong>Play!</strong>).</li>
    <li>Press <span class="btn btn-pink">M2</span> and <strong>play whatever you like!</strong></li>
    <li>When done, go back to <span class="btn btn-pink">M1</span> and press <span class="btn">▶</span> to pause.</li>
    <li>To <strong>hear it loop</strong>: tap the same square again (stops fast blinking), press <span class="btn">▲</span> (<strong>PLAY Mode</strong>), tap it again (now it <strong>blinks slowly</strong>!), press <span class="btn">◀</span>, and hit <span class="btn">▶</span> (Play)!</li>
  </ol>
  <p><strong>Want to erase a mistake?</strong> Hold your finger on the square (briefly, under 1 second) and press <span class="btn">◀</span>!</p>

  <h2>The Beat Factory (Hold a Loop &gt; 1s → <span class="btn">▼</span>)</h2>
  <p>Want to build a super tight drum beat? Pick a <strong>Drum Kit</strong>, create a slot in the Recorder, <strong>hold your finger on it for more than 1 second</strong> (opens the Editor), and press <span class="btn">▼</span>!</p>

  <div class="svg-single">{svg_beat_factory(width=420)}</div>

  <ol>
    <li>Tap a drum piece in the <strong>bottom 4 rows</strong> (e.g. <strong>Kick</strong> at bottom-left — it turns bright pink!).</li>
    <li>Tap the steps in the <strong>top 4 rows</strong> where you want the kick ("BOOM!") to hit.</li>
    <li>Now pick the <strong>Snare</strong> below and place your "POP!" hits, then the <strong>Hi-Hat</strong> ("TSS!")!</li>
    <li>Press <span class="btn">▲</span> twice to go back to the Recorder, press <span class="btn">▲</span> (PLAY), turn on your beat, and hit <span class="btn">▶</span> (Play)! <em>(Pro tip: if it's already playing, you can edit your beat live while it loops!)</em></li>
  </ol>
</section>

<!-- ==================== MISSION 7 ==================== -->
<section class="mission">
  <div class="mission-banner" style="background:linear-gradient(120deg, #0f766e, #14b8a6);">
    <div>
      <div class="kicker">Mission 07</div>
      <h1>Simon Says Game (Repeat the Tune!)</h1>
      <p>Train your ears and learn real songs by playing a glowing game against Griode!</p>
    </div>
  </div>

  <p>Griode's creator invented this game especially so his young nephews could learn songs while having fun — just like classic <strong>Simon Says</strong>!</p>

  <div class="genius-grid">
    <div class="g-card" style="background:#fef9c3;border:2px solid #facc15;color:#854d0e;">
      <span class="g-title">1. Flashes YELLOW</span>
      Griode just played a short piece and lit up the pads for you to watch. Now it's <strong>YOUR TURN</strong> to repeat it!
    </div>
    <div class="g-card" style="background:#dcfce7;border:2px solid #22c55e;color:#166534;">
      <span class="g-title">2. Flashes GREEN!</span>
      <strong>WOOHOO! YOU NAILED IT!</strong> Griode automatically moves on to the next part of the song!
    </div>
    <div class="g-card" style="background:#fee2e2;border:2px solid #ef4444;color:#991b1b;">
      <span class="g-title">3. Flashes RED</span>
      Oops! Missed a note or took too long — Griode replays the same part so you can try again!
    </div>
  </div>

  <h2>How to Play</h2>
  <ol>
    <li>Right after Griode starts up, press <span class="btn btn-pink">M1</span> — it opens straight into <strong>Game Mode</strong> (neither <span class="btn">▲</span> nor <span class="btn">▼</span> is bright pink).</li>
    <li>Give a quick tap to any colored square that has a saved song!</li>
    <li>Griode jumps straight to the keyboard, plays the first phrase lighting pads in pale pink, and flashes <strong>yellow</strong> for you to copy.</li>
  </ol>

  <div class="tip">
    <div class="tip-title">Tip for Parents &amp; Teachers</div>
    You can turn any standard <code>.mid</code> song file into a Simon Says level using the included helper: <code>.venv/bin/python mid2loop.py song.mid 1 1 2</code> (saves to pad <code>1,1</code> in 2-bar phrases), then restart Griode!
  </div>
</section>

<!-- ==================== MISSION 8 ==================== -->
<section class="mission">
  <div class="mission-banner" style="background:linear-gradient(120deg, #4338ca, #6366f1);">
    <div>
      <div class="kicker">Mission 08</div>
      <h1>Volume, Magic Effects &amp; Speed</h1>
      <p>Make an instrument louder, add stadium echo, and speed up the song in menu M4!</p>
    </div>
  </div>

  <p>The last menu at the top right (<span class="btn btn-pink">M4</span>) has 3 fun screens — press <span class="btn btn-pink">M4</span> repeatedly to flip through them:</p>
  <ul>
    <li><strong>1st screen — Color Rainbow:</strong> Shows all 64 colors your Launchpad can light up!</li>
    <li><strong>2nd screen — Volume &amp; Magic Effects:</strong> Colorful level bars for every band color.</li>
    <li><strong>3rd screen — Song Speed (BPM):</strong> A giant glowing number (starts at <strong>120</strong>).</li>
  </ul>

  <div class="svg-row">
    <div class="svg-card">{svg_volume(width=225)}</div>
    <div class="svg-card">{svg_speed(width=225)}</div>
  </div>

  <h2>Using Volume &amp; Effects (<span class="btn btn-pink">M4</span> 2×)</h2>
  <ul>
    <li>Tap higher in a colored column to make it <strong>louder</strong>, or at the bottom to make it <strong>quieter / muted</strong>.</li>
    <li>Press <span class="btn">◀</span> for <strong>Colors 1–8</strong> and <span class="btn">▶</span> for <strong>Colors 9–16</strong>.</li>
    <li>Press <span class="btn">▼</span> to switch effects: <strong>Volume</strong> → <strong>Double Sound (Chorus)</strong> → <strong>Stadium Echo (Reverb)</strong>! (<span class="btn">▲</span> goes back up. <em>Tip: avoid pressing ▲ when already on Volume or ▼ when already on Echo!</em>)</li>
  </ul>

  <h2>Changing the Song Speed (<span class="btn btn-pink">M4</span> 3×)</h2>
  <p>On the bottom row, the 4 pink buttons change how fast the Rhythm Robot and Recorder play (from <strong>50</strong> super chill to <strong>199</strong> super fast!): <code>-10</code> (🐢) · <code>-1</code> · <code>+1</code> · <code>+10</code> (🐇).</p>

  <div class="adult-box">
    <h3>Quick Note for Adults (Parents &amp; Teachers)</h3>
    <ul style="margin-bottom:0;">
      <li><strong>Starting Griode:</strong> in a terminal inside the project folder, run <code>.venv/bin/python griode.py</code>. Press <code>Ctrl+C</code> to exit cleanly.</li>
      <li><strong>Hotplugging Launchpads:</strong> Griode scans for controllers automatically every second (Launchpad Pro, MK2, S, and Mini — including multiple controllers at once).</li>
      <li><strong>Auto-save:</strong> everything kids create is automatically saved as YAML files inside <code>state/</code>. To factory-reset, stop Griode and delete the files inside <code>state/</code> (keep <code>README.md</code>).</li>
      <li><strong>Silent metronome:</strong> on the Launchpad Pro, the side <code>Click</code> button blinks pink on every beat.</li>
      <li><strong>Complete technical user manual:</strong> see <code>pdf/Griode-User-Manual.pdf</code>.</li>
    </ul>
  </div>
</section>

</body>
</html>
"""


# ---------------------------------------------------------------------------
# PDF 2: 2-Page Kids Desk Reference Poster (A4 Landscape)
# ---------------------------------------------------------------------------

def build_kids_poster_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<title>Griode — Kids Musical Poster</title>
<style>
  @page {{
    size: A4 landscape;
    margin: 7mm 9mm 7mm 9mm;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: "Inter", "Roboto", sans-serif;
    font-size: 7.7pt;
    line-height: 1.33;
    color: #1e293b;
    margin: 0;
    padding: 0;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}

  .sheet {{
    width: 279mm;
    height: 194mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    page-break-after: always;
    overflow: hidden;
  }}
  .sheet:last-child {{ page-break-after: auto; }}

  .banner {{
    background: linear-gradient(120deg, #131129, #241744);
    color: #ffffff;
    border-radius: 10px;
    padding: 7px 14px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 3.5px solid #ec4899;
    flex-shrink: 0;
  }}
  .banner-left {{ display: flex; align-items: baseline; gap: 10px; }}
  .banner h1 {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 16pt;
    margin: 0;
  }}
  .banner .sub {{
    color: #f9a8d4;
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 8.5pt;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
  }}
  .banner-right {{ font-size: 7.5pt; color: #e2e8f0; text-align: right; }}

  .cols-3 {{
    display: grid;
    grid-template-columns: 1.04fr 1.04fr 1.2fr;
    gap: 8px;
    flex: 1;
    margin: 6px 0;
    min-height: 0;
  }}
  .cols-3-p2 {{
    display: grid;
    grid-template-columns: 1.12fr 1.14fr 1.04fr;
    gap: 8px;
    flex: 1;
    margin: 6px 0;
    min-height: 0;
  }}
  .col {{ display: flex; flex-direction: column; gap: 7px; min-height: 0; }}
  .card {{
    background: #f8fafc;
    border: 1.3px solid #e2e8f0;
    border-radius: 9px;
    padding: 6px 8px;
  }}
  .card h2 {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 9.2pt;
    font-weight: 700;
    color: #0f172a;
    margin: 0 0 4px 0;
    display: flex;
    align-items: center;
    gap: 5px;
  }}
  .tag {{
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 6.7pt;
    color: #ffffff;
    padding: 1.5px 6px;
    border-radius: 5px;
    font-weight: 700;
  }}

  table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 7.0pt;
  }}
  th {{
    background: #141722;
    color: #ffffff;
    text-align: left;
    padding: 3px 4.5px;
    font-family: "Bai Jamjuree", sans-serif;
  }}
  td {{
    padding: 2.5px 4.5px;
    border-bottom: 1px solid #e2e8f0;
    vertical-align: top;
  }}
  tr:nth-child(even) td {{ background: #ffffff; }}

  .mini-list {{
    margin: 3px 0 0 0;
    padding-left: 13px;
    font-size: 7.0pt;
    line-height: 1.3;
  }}
  .mini-list li {{ margin-bottom: 1.5px; }}

  .ch-bar {{
    display: grid;
    grid-template-columns: repeat(8, 1fr);
    gap: 3px;
  }}
  .ch-chip {{
    border-radius: 4px;
    padding: 2.5px 2px;
    text-align: center;
    font-size: 6.0pt;
    font-weight: 700;
    display: flex;
    flex-direction: column;
    line-height: 1.12;
  }}
  .ch-num {{ font-family: "DejaVu Sans Mono", monospace; font-size: 7.2pt; }}
  .ch-name {{ font-weight: 600; }}

  .foot {{
    display: flex;
    justify-content: space-between;
    font-size: 6.9pt;
    color: #64748b;
    border-top: 1px solid #e2e8f0;
    padding-top: 3px;
    flex-shrink: 0;
  }}
  .svg-center {{ display: flex; justify-content: center; }}
  .svg-pair {{ display: grid; grid-template-columns: 1fr 1fr; gap: 6px; align-items: start; justify-items: center; }}
</style>
</head>
<body>

<!-- ==================== SHEET 1 ==================== -->
<div class="sheet">
  <div class="banner">
    <div class="banner-left">
      <h1>GRIODE</h1>
      <span class="sub">Kids Musical Poster · Sheet 1 of 2</span>
    </div>
    <div class="banner-right">
      <strong>Menus · Magic Keyboard · Drum Kit · Music Moods</strong><br/>
      Bright pink menu = where you are · Press another menu to switch · Press the same menu again to flip screens!
    </div>
  </div>

  <div class="cols-3">
    <!-- Col 1 -->
    <div class="col">
      <div class="card">
        <h2><span class="tag" style="background:#ec4899;">TOP ROW</span> The 8 Round Buttons</h2>
        <table>
          <thead><tr><th>Model</th><th>Arrows</th><th>M1</th><th>M2</th><th>M3</th><th>M4</th></tr></thead>
          <tbody>
            <tr><td><strong>Pro</strong></td><td>▲ ▼ ◀ ▶</td><td>SESSION</td><td>NOTE</td><td>DEVICE</td><td>USER</td></tr>
            <tr><td><strong>MK2 / S</strong></td><td>▲ ▼ ◀ ▶</td><td>SESSION</td><td>USER 1</td><td>USER 2</td><td>MIXER</td></tr>
            <tr><td><strong>Mini</strong></td><td>1 2 3 4</td><td>5</td><td>6</td><td>7</td><td>8</td></tr>
          </tbody>
        </table>
      </div>

      <div class="card">
        <h2><span class="tag" style="background:#a855f7;">4 MENUS</span> Where Is Everything?</h2>
        <table>
          <thead><tr><th>Menu</th><th>Screens (press the same button again to flip!)</th></tr></thead>
          <tbody>
            <tr><td><strong>M1</strong></td><td><strong>1. Song Recorder</strong> <em>(hold &gt;1s → ▼ Beat Factory!)</em><br/><strong>2. Music Moods</strong> (Happy, Spacey, Blues...)</td></tr>
            <tr><td><strong>M2</strong> <em>(start)</em></td><td><strong>Keyboard!</strong> Press M2 again:<br/>Piano → <strong>Magic No-Wrong-Notes!</strong> → Triangles<br/>On Drums: Big Kit (4×8) → Mini Kit (4×4)</td></tr>
            <tr><td><strong>M3</strong></td><td><strong>1. Instrument Shop</strong> (and switch band color!)<br/><strong>2. Rhythm Robot</strong> <em>(▲/▼ = 3 screens)</em><br/><strong>3. Glue Button</strong> <em>(Row 7, Col 2)</em></td></tr>
            <tr><td><strong>M4</strong></td><td><strong>1. Color Rainbow</strong><br/><strong>2. Volume &amp; Effects</strong> (Volume / Double / Echo)<br/><strong>3. Song Speed</strong> (50 🐢 up to 199 🐇)</td></tr>
          </tbody>
        </table>
      </div>

      <div class="card">
        <h2><span class="tag" style="background:#0ea5e9;">16 COLORS</span> Your Band (switch in M3 → ◀ / ▶)</h2>
        {band_color_bar()}
      </div>
    </div>

    <!-- Col 2 -->
    <div class="col">
      <div class="card">
        <h2><span class="tag" style="background:#22c55e;">M2</span> Zero-Wrong-Notes Keyboard!</h2>
        <div class="svg-center">{svg_magic_mode(compact=True, width=206)}</div>
        <ul class="mini-list">
          <li><strong>Press M2 again:</strong> Full Piano → <strong>Magic Mode (all match!)</strong> → Triangles (press 3 together = chord!).</li>
          <li><strong>▲ / ▼</strong> Higher or deeper sound · <strong>◀ / ▶</strong> Tiny pitch nudge.</li>
          <li><strong>★ (band color)</strong> = Home Note (great spot to start &amp; finish!).</li>
        </ul>
      </div>

      <div class="card">
        <h2><span class="tag" style="background:#f59e0b;">M2</span> Drum Kit (Bottom 4 Rows)</h2>
        <div class="svg-center">{svg_drums(compact=True, width=285, bottom_half_only=True)}</div>
      </div>
    </div>

    <!-- Col 3 -->
    <div class="col">
      <div class="card">
        <h2><span class="tag" style="background:#14b8a6;">M1 × 2</span> Pick Your Music Mood</h2>
        <div class="svg-center">{svg_moods(compact=True, width=322)}</div>
        <table style="margin-top:5px;">
          <thead><tr><th>Row 2 (Upper Green Row)</th><th>Row 1 (Bottom Green Row)</th></tr></thead>
          <tbody>
            <tr><td><strong>1. Happy</strong> — Bright &amp; cheerful!</td><td><strong>1. Dramatic</strong> — Classical</td></tr>
            <tr><td><strong>2. Jazz / Funk</strong> — Groovy dancing</td><td><strong>2. Desert</strong> — Arabic / dunes</td></tr>
            <tr><td><strong>3. Mysterious</strong> — Quest / Spain</td><td><strong>3. Magical</strong> — Enchanted</td></tr>
            <tr><td><strong>4. Spacey</strong> — Dreamy sci-fi!</td><td><strong>4. Medieval</strong> — Castles</td></tr>
            <tr><td><strong>5. Rock</strong> — Pure energy</td><td><strong>5. Egypt</strong> — Pyramids / flamenco</td></tr>
            <tr><td><strong>6. Heroic</strong> — Emotional / epic</td><td><strong>6. Blues!</strong> — Awesome solos!</td></tr>
            <tr><td><strong>7. Spooky</strong> — Mystery suspense</td><td><em>Tap ▶! (Row 4, Col 8) to listen!</em></td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>

  <div class="foot">
    <span>Griode · Musical Guide for Young Explorers</span>
    <span>Cool tip: plug in 2 Launchpads at once to jam in a band with a friend in the same mood and speed!</span>
  </div>
</div>

<!-- ==================== SHEET 2 ==================== -->
<div class="sheet">
  <div class="banner">
    <div class="banner-left">
      <h1>GRIODE</h1>
      <span class="sub">Kids Musical Poster · Sheet 2 of 2</span>
    </div>
    <div class="banner-right">
      <strong>Instrument Shop · Rhythm Robot · Glue Button · Recorder &amp; Beats · Volume &amp; Speed</strong><br/>
      Everything saves automatically! · On Launchpad Pro, the side <code>Click</code> button blinks on the beat
    </div>
  </div>

  <div class="cols-3-p2">
    <!-- Col 1 -->
    <div class="col">
      <div class="card">
        <h2><span class="tag" style="background:#f59e0b;">M3</span> Instrument Shop</h2>
        <div class="svg-center">{svg_instrument_shop(compact=True, width=292)}</div>
        <table style="margin-top:4px;">
          <thead><tr><th>Row 7 (Cols 1–8)</th><th>Row 6 (Cols 1–8)</th></tr></thead>
          <tbody>
            <tr><td>1 Piano · 2 Xylophone/Bells</td><td>1 Sax · 2 Flute</td></tr>
            <tr><td>3 Organ · 4 Guitar</td><td>3 Lead Synth · 4 Spacey</td></tr>
            <tr><td>5 Bass · 6 Violin/Harp</td><td>5 Sci-Fi · 6 World</td></tr>
            <tr><td>7 Choir · 8 Trumpet</td><td>7 Percussion · 8 Wild FX!</td></tr>
          </tbody>
        </table>
        <ul class="mini-list">
          <li><strong>◀ / ▶</strong> Switch band COLOR (16 players!) · <strong>▲ / ▼</strong> Next sound.</li>
          <li><strong>Row 8:</strong> Snd1/Snd2 = Instruments · <strong>Drm1/Drm2 = Drum Kits!</strong></li>
        </ul>
      </div>

      <div class="card">
        <h2><span class="tag" style="background:#ec4899;">M3 × 3</span> Glue Button (Hands-Free!)</h2>
        <ul class="mini-list" style="margin-top:0;">
          <li>Light up <strong>(Row 7, Col 2)</strong> in bright pink.</li>
          <li>Tap 1 note in M2 and it keeps playing by itself! Tap again to unstick (or turn Glue OFF).</li>
        </ul>
      </div>
    </div>

    <!-- Col 2 -->
    <div class="col">
      <div class="card">
        <h2><span class="tag" style="background:#a855f7;">M3 × 2</span> Rhythm Robot — Power On (▲)</h2>
        <div class="svg-center">{svg_robot_setup(compact=True, width=285)}</div>
      </div>

      <div class="card">
        <h2><span class="tag" style="background:#a855f7;">M3 × 2</span> Steps (Middle) &amp; Melody (▼)</h2>
        <div class="svg-pair">
          <div>{svg_robot_steps(compact=True, width=148, show_notes=False)}</div>
          <div>{svg_robot_melody(compact=True, width=148, show_notes=False)}</div>
        </div>
        <ul class="mini-list">
          <li><strong>▲ / ▼</strong> Flip screen (On ↔ Steps ↔ Melody) · <strong>◀ / ▶</strong> Scroll steps.</li>
          <li><strong>Video-Game Sound:</strong> On Power screen, light <strong>ON</strong> <code>(8,1)</code> &amp; <strong>Mel</strong> <code>(4,2)</code> → draw a staircase on Melody → turn on the <strong>Glue Button</strong>!</li>
        </ul>
      </div>
    </div>

    <!-- Col 3 -->
    <div class="col">
      <div class="card">
        <h2><span class="tag" style="background:#ef4444;">M1</span> Recorder &amp; Beat Factory</h2>
        <div class="svg-center">{svg_beat_factory(compact=True, width=258)}</div>
        <ul class="mini-list">
          <li><strong>Recorder:</strong> ▲ PLAY · ▼ REC · ◀ Rewind · ▶ Play/Pause.</li>
          <li><strong>Record:</strong> ▼ REC → tap slot → ◀ → ▶ → play in M2!</li>
          <li><strong>Delete:</strong> Hold slot (&lt;1s) + ◀ · <strong>Beats:</strong> Hold &gt;1s → ▼!</li>
          <li><strong>Simon Says:</strong> Right after startup, tap a saved song (Yellow = your turn · Green = win · Red = try again!).</li>
        </ul>
      </div>

      <div class="card">
        <h2><span class="tag" style="background:#6366f1;">M4</span> Volume, Effects &amp; Speed</h2>
        <div class="svg-pair">
          <div>{svg_volume(compact=True, width=124)}</div>
          <div>{svg_speed(compact=True, width=124)}</div>
        </div>
        <ul class="mini-list">
          <li><strong>Volume (M4 × 2):</strong> ▲/▼ Volume ↔ Double ↔ Echo · ◀ 1–8 · ▶ 9–16.</li>
          <li><strong>Speed (M4 × 3):</strong> Pink buttons on bottom = −10, −1, +1, +10!</li>
        </ul>
      </div>
    </div>
  </div>

  <div class="foot">
    <span>Griode · Musical Guide for Young Explorers (English)</span>
    <span>Created by Jérôme Petazzoni · Have fun inventing your own songs!</span>
  </div>
</div>

</body>
</html>
"""


def render_pdf(html_path: Path, pdf_path: Path, profile_dir: Path):
    cmd = [
        "chromium",
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--disable-dev-shm-usage",
        "--disable-crash-reporter",
        "--no-pdf-header-footer",
        f"--user-data-dir={profile_dir}",
        f"--print-to-pdf={pdf_path}",
        f"file://{html_path}",
    ]
    env = os.environ.copy()
    env["XDG_CONFIG_HOME"] = str(profile_dir / "config")
    env["XDG_CACHE_HOME"] = str(profile_dir / "cache")
    subprocess.run(cmd, check=True, env=env)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        book_html = tmp_dir / "kids_book_en.html"
        poster_html = tmp_dir / "kids_poster_en.html"

        book_html.write_text(build_kids_book_html(), encoding="utf-8")
        poster_html.write_text(build_kids_poster_html(), encoding="utf-8")

        book_pdf = OUT_DIR / "Griode-Kids-Guide.pdf"
        poster_pdf = OUT_DIR / "Griode-Kids-Poster.pdf"

        print("Rendering Griode-Kids-Guide.pdf...")
        render_pdf(book_html, book_pdf, tmp_dir / "prof-book")
        print("Rendering Griode-Kids-Poster.pdf...")
        render_pdf(poster_html, poster_pdf, tmp_dir / "prof-poster")
        print("Done!")


if __name__ == "__main__":
    main()
