#!/usr/bin/env python3
"""
Build publication-grade PDF versions of the Griode user documentation:
  - pdf/Griode-User-Manual.pdf         (Complete illustrated A4 portrait manual)
  - pdf/Griode-Quick-Reference-Poster.pdf (2-page A4 landscape visual desk reference)

Requires: pandoc, chromium
"""

import html
import os
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "en"
OUT_DIR = ROOT / "pdf"

# Griode RGB Palette (hex approximations tuned for high-contrast print & screen)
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

CHANNEL_COLORS_HI = [
    ("#ef4444", "1", "Red"),
    ("#f59e0b", "2", "Amber"),
    ("#facc15", "3", "Yellow"),
    ("#22c55e", "4", "Green"),
    ("#0ea5e9", "5", "Sky"),
    ("#3b82f6", "6", "Blue"),
    ("#a855f7", "7", "Orchid"),
    ("#d946ef", "8", "Magenta"),
]
CHANNEL_COLORS_LO = [
    ("#991b1b", "9", "Dim Red"),
    ("#92400e", "10", "Dim Amber"),
    ("#a16207", "11", "Dim Yellow"),
    ("#166534", "12", "Dim Green"),
    ("#075985", "13", "Dim Sky"),
    ("#1e40af", "14", "Dim Blue"),
    ("#6b21a8", "15", "Dim Orchid"),
    ("#86198f", "16", "Dim Magenta"),
]


def text_color_for(bg_hex: str) -> str:
    """Return dark or light text color based on perceived luminance."""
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
    """
    Render a crisp hardware-style Launchpad SVG.
      pads: {(row 1..8, col 1..8): (color_key_or_hex, label)}
      top_buttons: list of 8 tuples (color_key_or_hex, label) for UP,DOWN,LEFT,RIGHT,M1,M2,M3,M4
      row_notes: {row 1..8: "side annotation"}
      rows: list of row numbers top-to-bottom (default [8,7,6,5,4,3,2,1])
    """
    pads = pads or {}
    row_list = rows if rows is not None else list(range(8, 0, -1))
    default_top = [
        ("OFF", "▲"),
        ("OFF", "▼"),
        ("OFF", "◀"),
        ("OFF", "▶"),
        ("ROSE", "M1"),
        ("ROSE", "M2"),
        ("ROSE", "M3"),
        ("ROSE", "M4"),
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
    note_w = (122 if compact else 155) if has_notes else 0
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
    # Hardware body
    svg.append(
        f'<rect x="0" y="{fy}" width="{frame_w}" height="{frame_h}" rx="12" '
        f'fill="#141722" stroke="#2c3245" stroke-width="1.2"/>'
    )

    # Top 8 round buttons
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
            fs_btn = 7.2 if len(lbl) > 2 else (8.5 if compact else 9.5)
            svg.append(
                f'<text x="{cx:.1f}" y="{cy + 3.1:.1f}" text-anchor="middle" '
                f'font-family="Inter, sans-serif" font-size="{fs_btn}" font-weight="700" '
                f'fill="{tc}">{html.escape(lbl)}</text>'
            )

    # Pads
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
                f'<rect x="{px}" y="{py}" width="{pad_sz}" height="{pad_sz}" rx="4.5" '
                f'fill="{color}" stroke="{stroke}" stroke-width="0.7"/>'
            )
            if lbl:
                fs_p = 7.0 if len(lbl) >= 4 else (7.8 if len(lbl) == 3 else (8.8 if compact else 9.8))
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
# Pre-built Griode Screen SVGs (100% faithful to source code!)
# ---------------------------------------------------------------------------

def svg_chromatic_notepicker(compact=False, width=320):
    names = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
    major = {0, 2, 4, 5, 7, 9, 11}
    pads = {}
    for r in range(1, 9):
        for c in range(1, 9):
            n = (48 + 5 * (r - 1) + (c - 1)) % 12
            if n == 0:
                pads[(r, c)] = ("RED_HI", "C")
            elif n in major:
                pads[(r, c)] = ("GREY_MD", names[n])
            else:
                pads[(r, c)] = ("OFF", names[n])
    # Highlight one played note (E) in PINK_HI for visual teaching
    pads[(1, 5)] = ("PINK_HI", "E")
    top = [
        ("RED_HI", "+Oct"), ("RED_HI", "-Oct"), ("RED_HI", "-1"), ("RED_HI", "+1"),
        ("ROSE", "M1"), ("PINK_HI", "M2"), ("ROSE", "M3"), ("ROSE", "M4"),
    ]
    return render_launchpad_svg(
        "Note Picker — Chromatic (C Major, Ch 1)",
        "+1 semitone right · +5 semitones (4th) up · Pink = played",
        pads=pads, top_buttons=top, compact=compact, width=width,
    )


def svg_diatonic_notepicker(compact=False, width=320):
    scale = [0, 2, 4, 5, 7, 9, 11]
    names = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
    pads = {}
    for r in range(1, 9):
        for c in range(1, 9):
            idx = 3 * (r - 1) + (c - 1)
            n = scale[idx % len(scale)]
            if n == 0:
                pads[(r, c)] = ("GREEN_HI", "C")
            else:
                pads[(r, c)] = ("GREY_MD", names[n])
    top = [
        ("GREEN_HI", "+Oct"), ("GREEN_HI", "-Oct"), ("GREEN_HI", "-1"), ("GREEN_HI", "+1"),
        ("ROSE", "M1"), ("PINK_HI", "M2"), ("ROSE", "M3"), ("ROSE", "M4"),
    ]
    return render_launchpad_svg(
        "Note Picker — Diatonic Mode (Ch 4)",
        "Out-of-scale notes removed · Every pad is in key!",
        pads=pads, top_buttons=top, compact=compact, width=width,
    )


def svg_drumkit_notepicker(compact=False, width=330, bottom_half_only=False):
    grid_labels = [
        ["Cr1", "Cr2", "Spl", "Chn", "RBl", "Rd2", "Rd1", ""],
        ["HTm", "HMt", "LMt", "LTm", "HFt", "LFt", "", "OHH"],
        ["ESn", "Snr", "Stk", "", "Clp", "Tmb", "", "CHH"],
        ["Kik", "AKk", "", "", "Clv", "Cow", "", "PHH"],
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
        4: "Cymbals & Rides",
        3: "Toms + Open HH",
        2: "Snares, Clap, Closed HH",
        1: "Kicks, Claves, Cowbell",
    }
    return render_launchpad_svg(
        "Drumkit — 4×8 Layout (Bottom 4 Rows)" if bottom_half_only else "Drumkit — 4×8 Default Layout",
        "Auto-enabled for drumkits · Press M2 for 4×4" if bottom_half_only else "Auto-enabled when a drumkit is picked · Press M2 for 4×4",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
        rows=[4, 3, 2, 1] if bottom_half_only else None,
        show_top=not bottom_half_only,
    )


def svg_scalepicker(compact=False, width=410):
    pads = {}
    # Root key rows 7 & 8 (C selected)
    sharps = {1: "C#", 2: "D#", 4: "F#", 5: "G#", 6: "A#"}
    whites = {1: "C", 2: "D", 3: "E", 4: "F", 5: "G", 6: "A", 7: "B"}
    for c, lbl in sharps.items():
        pads[(8, c)] = ("MAGENTA_PINK", lbl)
    for c, lbl in whites.items():
        pads[(7, c)] = ("PINK_HI" if c == 1 else "MAGENTA_PINK", lbl)
    # Custom scale intervals rows 4 & 5 (Major active)
    isharps = {1: "b2", 2: "b3", 4: "b5", 5: "b6", 6: "b7"}
    iwhites = {1: "1", 2: "2", 3: "3", 4: "4", 5: "5", 6: "6", 7: "7"}
    for c, lbl in isharps.items():
        pads[(5, c)] = ("BLUE_ORCHID", lbl)
    for c, lbl in iwhites.items():
        pads[(4, c)] = ("PINK_HI", lbl)
    pads[(4, 8)] = ("GREY_LO", "▶!")
    # Row 2 modes
    modes = ["Maj", "Dor", "Phr", "Lyd", "Mix", "Aeo", "Loc"]
    for i, m in enumerate(modes, 1):
        pads[(2, i)] = ("PINK_HI" if i == 1 else "GREEN", m)
    # Row 1 extra scales
    extras = ["Min", "Ara", "HM", "Hun", "Fre", "Blu"]
    for i, e in enumerate(extras, 1):
        pads[(1, i)] = ("GREEN", e)
    top = [
        ("OFF", "▲"), ("OFF", "▼"), ("OFF", "◀"), ("OFF", "▶"),
        ("PINK_HI", "M1"), ("ROSE", "M2"), ("ROSE", "M3"), ("ROSE", "M4"),
    ]
    notes = {
        8: "Root Key (sharps)",
        7: "Root Key (C–B)",
        5: "Custom intervals (b)",
        4: "Intervals + Col 8 Play",
        2: "7 Greek Modes",
        1: "Minor, World & Blues",
    }
    return render_launchpad_svg(
        "Scale Picker (M1 → 2nd Screen)",
        "Global key & scale · Tap Col 8 on Row 4 to audition",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
    )


def svg_instrumentpicker(compact=False, width=410):
    pads = {}
    # Row 8: 2 SoundFonts (Mel 0, Mel 1, Drm 0, Drm 1)
    for i, lbl in enumerate(["SF0", "SF1", "DR0", "DR1"], 1):
        pads[(8, i)] = ("PINK_HI" if i == 1 else "ROSE", lbl)
    # Rows 7 & 6: 16 GM families (Bass selected at 7,5)
    fam7 = ["Pno", "CPr", "Org", "Gtr", "Bas", "Str", "Ens", "Brs"]
    fam6 = ["Red", "Pip", "SLd", "SPd", "SFx", "Eth", "Prc", "SFX"]
    for i, lbl in enumerate(fam7, 1):
        pads[(7, i)] = ("PINK_HI" if i == 5 else "AMBER_YELLOW", lbl)
    for i, lbl in enumerate(fam6, 1):
        pads[(6, i)] = ("AMBER_YELLOW", lbl)
    # Row 5: 8 instruments in family (7 = Synth Bass 1 selected)
    for i in range(1, 9):
        pads[(5, i)] = ("PINK_HI" if i == 7 else "LIME_GREEN", str(i))
    # Row 4: variations
    for i in range(1, 3):
        pads[(4, i)] = ("PINK_HI" if i == 1 else "CYAN_SKY", f"V{i}")
    # Rows 1-3: mini keyboard preview
    major = {0, 2, 4, 5, 7, 9, 11}
    for r in range(1, 4):
        for c in range(1, 9):
            n = (48 + 5 * (r - 1) + (c - 1)) % 12
            if n == 0:
                pads[(r, c)] = ("RED_HI", "C")
            elif n in major:
                pads[(r, c)] = ("GREY_MD", "")
    top = [
        ("RED_HI", "Prev"), ("RED_HI", "Next"), ("OFF", "Ch-"), ("AMBER_HI", "Ch+"),
        ("ROSE", "M1"), ("ROSE", "M2"), ("PINK_HI", "M3"), ("ROSE", "M4"),
    ]
    notes = {
        8: "SoundFont & Mel/Drum",
        7: "GM Families 1–8",
        6: "GM Families 9–16",
        5: "Instrument (1–8)",
        4: "Bank / Variation",
        2: "Live Test Keyboard",
    }
    return render_launchpad_svg(
        "Instrument Picker (M3 → 1st Screen)",
        "◀/▶ switch MIDI channel (1–16) · ▲/▼ step instruments",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
    )


def svg_arpsetup(compact=False, width=410):
    pads = {}
    pads[(8, 1)] = ("PINK_HI", "ON")
    for i, lbl in enumerate(["1st", "Lst", "Asc", "Dsc", "Bnc"], 1):
        pads[(6, i)] = ("PINK_HI" if i == 1 else "ROSE", lbl)
    for i, lbl in enumerate(["Off", "Scl", "Buf"], 1):
        pads[(4, i)] = ("PINK_HI" if i == 2 else "ROSE", lbl)
    for i, lbl in enumerate(["1st", "Lst", "Low", "Hi", "Nxt"], 1):
        pads[(2, i)] = ("PINK_HI" if i == 1 else "ROSE", lbl)
    # Row 1: unlit pads with labels showing hidden speed slots
    speeds = ["1/4", "2/3", "1/8", "8T", "1/16", "16T", "32", "32T"]
    for i, lbl in enumerate(speeds, 1):
        pads[(1, i)] = ("OFF", lbl)
    top = [
        ("RED_HI", "▲"), ("RED_HI", "▼"), ("RED_HI", "◀"), ("RED_HI", "▶"),
        ("ROSE", "M1"), ("ROSE", "M2"), ("PINK_HI", "M3"), ("ROSE", "M4"),
    ]
    notes = {
        8: "Enable Arpeggiator",
        6: "Note Order (1–5)",
        4: "Motif Mode (Off/Scl/Buf)",
        2: "Scale Root (for Scale)",
        1: "Speed (unlit! Col 5=1/16)",
    }
    return render_launchpad_svg(
        "Arpeggiator — Page 1: ARPSETUP (▲)",
        "Enable arp, pick note order, Motif Mode & step speed",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
    )


def svg_velogate(compact=False, width=360, show_notes=True):
    # Default 4-step pattern: [4,3], [1,2], [3,1], [1,2]
    pat = [(4, 3, True), (1, 2, True), (3, 1, True), (1, 2, False)]
    pads = {}
    for col in range(1, 9):
        if col <= len(pat):
            v, g, has_m = pat[col - 1]
            pads[(1, col)] = ("PINK_HI" if col == 1 else "GREEN_HI", f"S{col}")
            for r in range(2, 5):
                if g > r - 2:
                    pads[(r, col)] = ("SPRING" if has_m else "GREY_LO", "")
            for r in range(5, 9):
                if v > r - 5:
                    pads[(r, col)] = ("LIME" if has_m else "GREY_LO", "")
        else:
            pads[(1, col)] = ("GREY_LO", f"S{col}")
    top = [
        ("RED_HI", "Setup"), ("RED_HI", "Motif"), ("RED_HI", "◀"), ("RED_HI", "▶"),
        ("ROSE", "M1"), ("ROSE", "M2"), ("PINK_HI", "M3"), ("ROSE", "M4"),
    ]
    notes = {
        7: "Velocity (Rows 5–8)",
        3: "Gate Length (Rows 2–4)",
        1: "Pattern Length & Playhead",
    } if show_notes else None
    return render_launchpad_svg(
        "Page 2: VELOGATE" if not show_notes else "Arpeggiator — Page 2: VELOGATE (Default)",
        "Rows 5–8 Velo · 2–4 Gate · 1 Len" if not show_notes else "Tap Row 1 to change length · Grey = muted/rest step",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
    )


def svg_motif(compact=False, width=360, show_notes=True):
    # 80s octave bass example: Step 1 = Row 1, Step 2 = rest, Step 3 = Row 2 (+1 oct), Step 4 = rest
    pads = {
        (1, 1): ("PINK_HI", "0"),
        (2, 3): ("GREEN_HI", "+1"),
    }
    top = [
        ("RED_HI", "VG"), ("RED_HI", "▼"), ("RED_HI", "◀"), ("RED_HI", "▶"),
        ("ROSE", "M1"), ("ROSE", "M2"), ("PINK_HI", "M3"), ("ROSE", "M4"),
    ]
    notes = {
        8: "Step +7 (Octave)",
        5: "Step +4 (5th)",
        3: "Step +2 (3rd)",
        2: "Step +1 (+1 Oct / 2nd)",
        1: "Step 0 (Root)",
    } if show_notes else None
    return render_launchpad_svg(
        "Page 3: MOTIF" if not show_notes else "Arpeggiator — Page 3: MOTIF (▼)",
        "80s octave bass (low, –, +1, –)" if not show_notes else "Example: 80s octave bass (low, rest, high, rest)",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
    )


def svg_latch(compact=False, width=260):
    pads = {(7, 2): ("PINK_HI", "ON")}
    top = [
        ("OFF", "▲"), ("OFF", "▼"), ("OFF", "◀"), ("OFF", "▶"),
        ("ROSE", "M1"), ("ROSE", "M2"), ("PINK_HI", "M3"), ("ROSE", "M4"),
    ]
    return render_launchpad_svg(
        "Latch (M3 → 3rd Screen)",
        "Tap (Row 7, Col 2) to toggle Hold",
        pads=pads, top_buttons=top, compact=compact, width=width,
    )


def svg_loopcontroller(compact=False, width=360):
    pads = {}
    for r in range(1, 9):
        for c in range(1, 9):
            pads[(r, c)] = ("GREY_LO", "")
    # Example recorded loops
    pads[(8, 1)] = ("RED_HI", "PL")
    pads[(8, 2)] = ("AMBER_HI", "REC")
    pads[(7, 1)] = ("GREEN_HI", "Ch4")
    pads[(7, 2)] = ("SKY_HI", "Ch5")
    top = [
        ("PINK_HI", "PLAY"), ("ROSE", "REC"), ("ROSE", "REW"), ("PINK_HI", "▶/❚❚"),
        ("PINK_HI", "M1"), ("ROSE", "M2"), ("ROSE", "M3"), ("ROSE", "M4"),
    ]
    notes = {
        8: "Slow blink=Play, Fast=Rec",
        7: "Colored by MIDI channel",
        5: "Hold pad >1s → Loop Editor",
        4: "Hold pad + ◀ → Delete",
    }
    return render_launchpad_svg(
        "Loop Controller (M1 → 1st Screen)",
        "64 loop slots · Press ▲ (PLAY) or ▼ (REC) before tapping",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
    )


def svg_stepsequencer(compact=False, width=380):
    pads = {}
    # Top 4 rows: 32 steps (4 bars of 1/8)
    # Example 4-on-the-floor kick on beats 1,3,5,7 (cols 1,3,5,7)
    for r in (8, 7):
        for c in (1, 3, 5, 7):
            pads[(r, c)] = ("PINK_HI", "●")
        for c in (2, 4, 6, 8):
            pads[(r, c)] = ("WHITE", "·")
    pads[(8, 3)] = ("AMBER_HI", "▶")
    # Bottom 4 rows: 4x8 drumkit with Kick (1,1) selected in PINK_HI
    grid_labels = [
        ["Cr1", "Cr2", "Spl", "Chn", "RBl", "Rd2", "Rd1", ""],
        ["HTm", "HMt", "LMt", "LTm", "HFt", "LFt", "", "OHH"],
        ["ESn", "Snr", "Stk", "", "Clp", "Tmb", "", "CHH"],
        ["Kik", "AKk", "", "", "Clv", "Cow", "", "PHH"],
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
        8: "Bar 1 (Amber=Playhead)",
        7: "Bar 2 (Pink=Selected note)",
        6: "Bar 3 (White=Other notes)",
        2: "Pick Note / Drum (Rows 1–4)",
    }
    return render_launchpad_svg(
        "Step Sequencer (Hold Loop → ▼)",
        "Top 4 rows = 32 eighth-note steps · Bottom 4 = note/drum picker",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
    )


def svg_mixer_faders(compact=False, width=320):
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
        "Mixer Faders (M4 → 2nd Screen)",
        "▲/▼ Volume ↔ Chorus ↔ Reverb · ◀ Ch 1–8 · ▶ Ch 9–16",
        pads=pads, top_buttons=top, compact=compact, width=width,
    )


def svg_bpmsetter(compact=False, width=300):
    # Draw "120" using exact clock.py digit bitmaps!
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
        "Tempo / BPM Setter (M4 → 3rd Screen)",
        "Range 50–199 BPM · Tap bottom row to adjust",
        pads=pads, top_buttons=top, compact=compact, width=width,
    )


def svg_cover_hero() -> str:
    """Stylized glowing Launchpad artwork for the cover page."""
    pads = {}
    # Colorful diagonal wave of channel colors + active pink highlights
    palette_wave = [
        "RED_HI", "AMBER_HI", "YELLOW_HI", "GREEN_HI",
        "SKY_HI", "BLUE_HI", "ORCHID_HI", "MAGENTA_HI",
    ]
    for r in range(1, 9):
        for c in range(1, 9):
            dist = (r + c) % 8
            if (r, c) in {(4, 4), (4, 5), (5, 4), (5, 5)}:
                pads[(r, c)] = ("PINK_HI", "")
            elif (r + c) % 3 == 0:
                pads[(r, c)] = (palette_wave[dist], "")
            elif (r + c) % 2 == 0:
                pads[(r, c)] = ("GREY_LO", "")
            else:
                pads[(r, c)] = ("OFF", "")
    top = [
        ("RED_HI", "▲"), ("AMBER_HI", "▼"), ("GREEN_HI", "◀"), ("SKY_HI", "▶"),
        ("ROSE", "M1"), ("PINK_HI", "M2"), ("ROSE", "M3"), ("ROSE", "M4"),
    ]
    return render_launchpad_svg("", "", pads=pads, top_buttons=top, width=290)


def channel_swatch_bar() -> str:
    items = []
    for hex_c, num, name in CHANNEL_COLORS_HI + CHANNEL_COLORS_LO:
        tc = text_color_for(hex_c)
        items.append(
            f'<div class="ch-chip" style="background:{hex_c};color:{tc};">'
            f'<span class="ch-num">{num}</span><span class="ch-name">{name}</span></div>'
        )
    return '<div class="ch-bar">' + "".join(items) + "</div>"


# ---------------------------------------------------------------------------
# Markdown -> HTML via pandoc + SVG diagram injection
# ---------------------------------------------------------------------------

def md_to_html(md_path: Path) -> str:
    res = subprocess.run(
        ["pandoc", "-f", "gfm", "-t", "html5", str(md_path)],
        check=True,
        capture_output=True,
        text=True,
    )
    body = res.stdout
    # Remove trailing "Next: ..." navigation paragraph (only useful in multi-file web browsing)
    body = re.sub(r"<hr\s*/?>\s*<p><strong>Next:</strong>.*?</p>\s*$", "", body, flags=re.S)
    # Strip the top <h1> because we render a styled chapter banner header
    body = re.sub(r"^\s*<h1[^>]*>.*?</h1>\s*", "", body, count=1, flags=re.S)
    # Convert internal .md links into harmless styled references or internal chapter anchors
    def fix_link(m):
        href, label = m.group(1), m.group(2)
        if href.startswith(("http://", "https://")):
            return f'<a href="{href}">{label}</a>'
        chapter_map = {
            "getting-started.md": "#ch-1",
            "concepts-and-navigation.md": "#ch-2",
            "playing-and-scales.md": "#ch-3",
            "instruments-and-sound.md": "#ch-4",
            "arpeggiator.md": "#ch-5",
            "looper-and-sequencer.md": "#ch-6",
            "troubleshooting-and-customization.md": "#ch-7",
            "resources.md": "#ch-8",
            "quick-reference.md": "#ch-2",
        }
        base = href.split("#")[0]
        if base in chapter_map:
            return f'<a href="{chapter_map[base]}">{label}</a>'
        return f"<span>{label}</span>"
    body = re.sub(r'<a href="([^"]+)">(.*?)</a>', fix_link, body, flags=re.S)
    return body


def build_manual_html() -> str:
    chapters = [
        ("01", "Getting Started & Installation", "Hardware requirements, Linux & Raspberry Pi setup, SoundFonts, systemd auto-boot, and USB audio.", "getting-started.md", {}),
        ("02", "Core Concepts & Navigation", "Pads vs. round buttons, gridgets, the 4-menu system, 16 MIDI channels, hotplugging, and persistence.", "concepts-and-navigation.md", {
            "after_channel_colors": f'<div class="diagram-box">{channel_swatch_bar()}</div>',
        }),
        ("03", "Playing Notes, Scales & Drumkits", "Chromatic, Diatonic & Magic Tone keyboards, GM drumkit pad maps, and the Scale Picker.", "playing-and-scales.md", {
            "after_layouts": (
                '<div class="svg-row">'
                f'<div class="svg-card">{svg_chromatic_notepicker(width=285)}</div>'
                f'<div class="svg-card">{svg_diatonic_notepicker(width=285)}</div>'
                "</div>"
            ),
            "after_drumkit": f'<div class="svg-single">{svg_drumkit_notepicker(width=420)}</div>',
            "after_scale": f'<div class="svg-single">{svg_scalepicker(width=440)}</div>',
        }),
        ("04", "Instruments, Latch, Mixer & Tempo", "General MIDI Instrument Picker, Latch hold mode, 16-channel Mixer Faders, BPM Setter, and Color Picker.", "instruments-and-sound.md", {
            "after_inst": f'<div class="svg-single">{svg_instrumentpicker(width=440)}</div>',
            "after_latch": f'<div class="svg-single">{svg_latch(width=245)}</div>',
            "after_mixer": f'<div class="svg-single">{svg_mixer_faders(width=300)}</div>',
            "after_bpm": f'<div class="svg-single">{svg_bpmsetter(width=295)}</div>',
        }),
        ("05", "Arpeggiator & Riff Maker", "All 3 Arpeggiator pages plus step-by-step recipes for 80s synth basslines and generative riffs.", "arpeggiator.md", {
            "after_arpsetup": f'<div class="svg-single">{svg_arpsetup(width=440)}</div>',
            "after_velogate": f'<div class="svg-single">{svg_velogate(width=410)}</div>',
            "after_motif": f'<div class="svg-single">{svg_motif(width=410)}</div>',
        }),
        ("06", "Looper, Step Sequencer & Learn Mode", "64-slot multi-track looper, Loop Editor trimming, 32-step sequencer, and Simon-Says song learning.", "looper-and-sequencer.md", {
            "after_looper": f'<div class="svg-single">{svg_loopcontroller(width=420)}</div>',
            "after_stepseq": f'<div class="svg-single">{svg_stepsequencer(width=430)}</div>',
        }),
        ("07", "Troubleshooting & Customization", "Debug logging, YAML state resets, LED color palettes, audio/Pi tips, MIDI keyboards, and known quirks.", "troubleshooting-and-customization.md", {}),
        ("08", "Videos, Talks & Resources", "Jérôme Petazzoni's story, YouTube tutorial guide, slides, talks, and developer architecture.", "resources.md", {}),
    ]

    toc_items = []
    chapter_blocks = []

    for num, title, desc, fname, extras in chapters:
        cid = f"ch-{int(num)}"
        toc_items.append(
            f'<a class="toc-item" href="#{cid}">'
            f'<span class="toc-num">{num}</span>'
            f'<span class="toc-meta"><span class="toc-title">{html.escape(title)}</span>'
            f'<span class="toc-desc">{html.escape(desc)}</span></span></a>'
        )
        body = md_to_html(DOCS / fname)

        # Inject rich SVG diagrams in natural places (replacing ASCII art boxes where appropriate)
        if fname == "concepts-and-navigation.md" and "after_channel_colors" in extras:
            body = body.replace(
                '<h3 id="channel-colors">Channel Colors</h3>',
                '<h3 id="channel-colors">Channel Colors</h3>' + extras["after_channel_colors"],
            )
        if fname == "playing-and-scales.md":
            body = body.replace(
                '<h3 id="cycling-keyboard-layouts-press-m2-again">',
                extras["after_layouts"] + '<h3 id="cycling-keyboard-layouts-press-m2-again">',
            )
            body = body.replace(
                '<h3 id="layout-1-four_eight-48-full-kit--default">',
                extras["after_drumkit"] + '<h3 id="layout-1-four_eight-48-full-kit--default">',
            )
            # Replace plain ASCII scale picker diagram with our color SVG
            body = re.sub(
                r'(<h3 id="visual-layout">Visual Layout</h3>\s*)<pre[^>]*><code>.*?</code></pre>',
                r"\1" + extras["after_scale"],
                body,
                count=1,
                flags=re.S,
            )
        if fname == "instruments-and-sound.md":
            body = re.sub(
                r'(<h3 id="visual-layout">Visual Layout</h3>\s*<p>.*?</p>\s*)<pre[^>]*><code>.*?</code></pre>',
                r"\1" + extras["after_inst"],
                body,
                count=1,
                flags=re.S,
            )
            body = re.sub(
                r'(<h2 id="latch-m3[^"]*">.*?<ol[^>]*>.*?</ol>\s*)<pre[^>]*><code>.*?</code></pre>',
                r"\1" + extras["after_latch"],
                body,
                count=1,
                flags=re.S,
            )
            body = re.sub(
                r'(<h3 id="visual-layout-1">Visual Layout</h3>\s*<p>.*?</p>\s*)<pre[^>]*><code>.*?</code></pre>',
                r"\1" + extras["after_mixer"],
                body,
                count=1,
                flags=re.S,
            )
            body = re.sub(
                r'(<h2 id="tempo[^"]*bpm[^"]*">.*?<ol[^>]*>.*?</ol>\s*)<pre[^>]*><code>.*?</code></pre>',
                r"\1" + extras["after_bpm"],
                body,
                count=1,
                flags=re.S,
            )
        if fname == "arpeggiator.md":
            body = re.sub(
                r'(<h2 id="page-1-arpsetup[^"]*">.*?</h2>\s*)<pre[^>]*><code>.*?</code></pre>',
                r"\1" + extras["after_arpsetup"],
                body,
                count=1,
                flags=re.S,
            )
            body = re.sub(
                r'(<h2 id="page-2-velogate[^"]*">.*?<p>.*?</p>\s*)<pre[^>]*><code>.*?</code></pre>',
                r"\1" + extras["after_velogate"],
                body,
                count=1,
                flags=re.S,
            )
            body = re.sub(
                r'(<h2 id="page-3-motif[^"]*">.*?<p>.*?</p>\s*)<pre[^>]*><code>.*?</code></pre>',
                r"\1" + extras["after_motif"],
                body,
                count=1,
                flags=re.S,
            )
        if fname == "looper-and-sequencer.md":
            body = body.replace(
                '<h3 id="arrow-controls-on-the-loop-controller">',
                extras["after_looper"] + '<h3 id="arrow-controls-on-the-loop-controller">',
            )
            body = re.sub(
                r'(<h3 id="visual-layout-1">Visual Layout</h3>\s*<p>.*?</p>\s*)<pre[^>]*><code>.*?</code></pre>',
                r"\1" + extras["after_stepseq"],
                body,
                count=1,
                flags=re.S,
            )

        chapter_blocks.append(f"""
        <section class="chapter" id="{cid}">
          <div class="chapter-header">
            <div class="chapter-badge">CHAPTER {num}</div>
            <h1>{html.escape(title)}</h1>
            <p class="chapter-lead">{html.escape(desc)}</p>
          </div>
          <div class="chapter-body">
            {body}
          </div>
        </section>
        """)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<title>Griode — Complete User Manual</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 18mm 16mm 18mm 16mm;
    @top-left {{
      content: "GRIODE USER MANUAL";
      font-family: "Bai Jamjuree", "Inter", sans-serif;
      font-size: 7.5pt;
      font-weight: 700;
      letter-spacing: 0.12em;
      color: #94a3b8;
    }}
    @top-right {{
      content: "github.com/jpetazzo/griode";
      font-family: "Inter", sans-serif;
      font-size: 7.5pt;
      color: #94a3b8;
    }}
    @bottom-center {{
      content: counter(page) " / " counter(pages);
      font-family: "B612 Mono", monospace;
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
    font-size: 9.6pt;
    line-height: 1.56;
    color: #1e293b;
    margin: 0;
    padding: 0;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}

  /* Cover Page */
  .cover {{
    width: 210mm;
    height: 297mm;
    background: linear-gradient(155deg, #0f121d 0%, #171c2e 55%, #1e1530 100%);
    color: #f8fafc;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 24mm 22mm 20mm 22mm;
    page-break-after: always;
    position: relative;
    overflow: hidden;
  }}
  .cover-accent-bar {{
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 6px;
    background: linear-gradient(90deg, #ef4444, #f59e0b, #facc15, #22c55e, #0ea5e9, #a855f7, #ec4899);
  }}
  .cover-eyebrow {{
    font-family: "B612 Mono", monospace;
    font-size: 9pt;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #f472b6;
    margin-bottom: 10px;
  }}
  .cover-title {{
    font-family: "Bai Jamjuree", "Inter", sans-serif;
    font-size: 54pt;
    font-weight: 700;
    letter-spacing: -0.02em;
    line-height: 1.0;
    margin: 0 0 12px 0;
    color: #ffffff;
  }}
  .cover-subtitle {{
    font-size: 15pt;
    font-weight: 400;
    color: #cbd5e1;
    max-width: 460px;
    line-height: 1.45;
    margin: 0;
  }}
  .cover-center {{
    display: flex;
    justify-content: center;
    align-items: center;
    margin: 14mm 0;
  }}
  .cover-hero-wrap {{
    padding: 16px;
    border-radius: 20px;
    background: rgba(255, 255, 255, 0.035);
    border: 1px solid rgba(255, 255, 255, 0.09);
    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.45);
  }}
  .cover-pills {{
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 18px;
  }}
  .pill {{
    font-family: "B612 Mono", monospace;
    font-size: 8pt;
    padding: 4px 10px;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.07);
    border: 1px solid rgba(255, 255, 255, 0.14);
    color: #e2e8f0;
  }}
  .cover-footer {{
    border-top: 1px solid rgba(255, 255, 255, 0.12);
    padding-top: 14px;
    display: flex;
    justify-content: space-between;
    font-size: 8.5pt;
    color: #94a3b8;
  }}

  /* Table of Contents */
  .toc-page {{
    page-break-after: always;
  }}
  .toc-heading {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 24pt;
    font-weight: 700;
    color: #0f172a;
    margin: 0 0 6px 0;
  }}
  .toc-sub {{
    color: #64748b;
    font-size: 10pt;
    margin: 0 0 22px 0;
  }}
  .toc-grid {{
    display: flex;
    flex-direction: column;
    gap: 10px;
  }}
  .toc-item {{
    display: flex;
    align-items: flex-start;
    gap: 14px;
    padding: 11px 14px;
    border-radius: 10px;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    text-decoration: none;
    color: inherit;
  }}
  .toc-num {{
    font-family: "B612 Mono", monospace;
    font-size: 11pt;
    font-weight: 700;
    color: #ec4899;
    background: #fdf2f8;
    border: 1px solid #fbcfe8;
    border-radius: 7px;
    padding: 4px 9px;
    flex-shrink: 0;
  }}
  .toc-meta {{ display: flex; flex-direction: column; }}
  .toc-title {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 12pt;
    font-weight: 700;
    color: #0f172a;
  }}
  .toc-desc {{
    font-size: 8.8pt;
    color: #475569;
    margin-top: 2px;
  }}

  /* Chapters */
  .chapter {{
    page-break-before: always;
  }}
  .chapter-header {{
    border-bottom: 2px solid #0f172a;
    padding-bottom: 10px;
    margin-bottom: 16px;
  }}
  .chapter-badge {{
    font-family: "B612 Mono", monospace;
    font-size: 8pt;
    font-weight: 700;
    letter-spacing: 0.14em;
    color: #ec4899;
    margin-bottom: 4px;
  }}
  .chapter-header h1 {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 21pt;
    font-weight: 700;
    color: #0f172a;
    margin: 0 0 6px 0;
    line-height: 1.15;
  }}
  .chapter-lead {{
    font-size: 9.8pt;
    color: #475569;
    margin: 0;
  }}

  h2 {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 13.5pt;
    font-weight: 700;
    color: #0f172a;
    margin: 18px 0 7px 0;
    padding-bottom: 3px;
    border-bottom: 1px solid #e2e8f0;
    break-after: avoid;
  }}
  h3 {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 11pt;
    font-weight: 700;
    color: #1e293b;
    margin: 14px 0 5px 0;
    break-after: avoid;
  }}
  h4 {{
    font-size: 9.8pt;
    font-weight: 700;
    color: #334155;
    margin: 11px 0 4px 0;
    break-after: avoid;
  }}
  p {{ margin: 0 0 8px 0; }}
  ul, ol {{ margin: 0 0 9px 0; padding-left: 19px; }}
  li {{ margin-bottom: 3.5px; }}
  a {{ color: #be185d; text-decoration: none; font-weight: 500; }}
  hr {{ border: none; border-top: 1px solid #e2e8f0; margin: 14px 0; }}

  /* Code & Blockquotes */
  code {{
    font-family: "DejaVu Sans Mono", "Cousine", monospace;
    font-size: 8.1pt;
    background: #f1f5f9;
    color: #0f172a;
    padding: 1px 4.5px;
    border-radius: 4px;
    border: 0.6px solid #e2e8f0;
  }}
  pre {{
    background: #0f172a;
    color: #e2e8f0;
    padding: 9px 12px;
    border-radius: 8px;
    overflow-x: hidden;
    white-space: pre-wrap;
    word-break: break-word;
    margin: 7px 0 10px 0;
    break-inside: avoid;
    border-left: 3.5px solid #ec4899;
  }}
  pre code {{
    background: transparent;
    color: inherit;
    border: none;
    padding: 0;
    font-size: 7.9pt;
    line-height: 1.46;
  }}
  blockquote {{
    margin: 9px 0 11px 0;
    padding: 8px 12px;
    background: #fdf2f8;
    border-left: 3.5px solid #ec4899;
    border-radius: 0 8px 8px 0;
    color: #334155;
    break-inside: avoid;
  }}
  blockquote p:last-child {{ margin-bottom: 0; }}

  /* Tables */
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 8px 0 11px 0;
    font-size: 8.5pt;
  }}
  thead {{ display: table-header-group; }}
  tr {{ break-inside: avoid; }}
  thead th {{
    background: #141722;
    color: #f8fafc;
    font-family: "Bai Jamjuree", sans-serif;
    font-weight: 700;
    text-align: left;
    padding: 6px 8px;
    border: 1px solid #1e2436;
  }}
  tbody td {{
    padding: 5.5px 8px;
    border: 1px solid #e2e8f0;
    vertical-align: top;
  }}
  tbody tr:nth-child(even) {{
    background: #f8fafc;
  }}

  /* SVG Diagram Containers */
  .svg-row {{
    display: flex;
    justify-content: space-between;
    gap: 12px;
    margin: 10px 0 14px 0;
    break-inside: avoid;
  }}
  .svg-card {{
    flex: 1;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
    padding: 10px;
    display: flex;
    justify-content: center;
  }}
  .svg-single {{
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
    padding: 10px 14px;
    margin: 10px 0 14px 0;
    display: flex;
    justify-content: center;
    break-inside: avoid;
  }}
  .diagram-box {{
    margin: 8px 0 12px 0;
    break-inside: avoid;
  }}
  .ch-bar {{
    display: grid;
    grid-template-columns: repeat(8, 1fr);
    gap: 4px;
  }}
  .ch-chip {{
    border-radius: 5px;
    padding: 4px 5px;
    text-align: center;
    font-size: 7.3pt;
    font-weight: 700;
    display: flex;
    flex-direction: column;
    line-height: 1.2;
  }}
  .ch-num {{
    font-family: "B612 Mono", monospace;
    font-size: 8.5pt;
  }}
  .ch-name {{ font-weight: 500; opacity: 0.92; }}
</style>
</head>
<body>

  <!-- COVER PAGE -->
  <section class="cover">
    <div class="cover-accent-bar"></div>
    <div>
      <div class="cover-eyebrow">Complete User Manual</div>
      <h1 class="cover-title">Griode</h1>
      <p class="cover-subtitle">
        The open-source, plug-and-play musical instrument for Launchpad controllers &amp; Linux / Raspberry Pi.
      </p>
    </div>

    <div class="cover-center">
      <div class="cover-hero-wrap">
        {svg_cover_hero()}
      </div>
    </div>

    <div>
      <div class="cover-pills">
        <span class="pill">Launchpad Pro · MK2 · S · Mini</span>
        <span class="pill">16 MIDI Channels</span>
        <span class="pill">FluidSynth &amp; SoundFonts</span>
        <span class="pill">Arpeggiator &amp; Riff Maker</span>
        <span class="pill">64-Slot Looper &amp; Step Sequencer</span>
      </div>
      <div class="cover-footer">
        <span>Created by Jérôme Petazzoni · Open Source (Python + mido + FluidSynth)</span>
        <span>github.com/jpetazzo/griode</span>
      </div>
    </div>
  </section>

  <!-- TABLE OF CONTENTS -->
  <section class="toc-page">
    <h1 class="toc-heading">Contents</h1>
    <p class="toc-sub">Everything you need to install, navigate, play, arpeggiate, loop, and customize Griode.</p>
    <div class="toc-grid">
      {"".join(toc_items)}
    </div>
  </section>

  <!-- CHAPTERS -->
  {"".join(chapter_blocks)}

</body>
</html>
"""


def build_poster_html() -> str:
    """Build a crisp, printable 2-page A4 Landscape Visual Quick Reference Poster."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<title>Griode — Quick Reference Poster</title>
<style>
  @page {{
    size: A4 landscape;
    margin: 7mm 9mm 7mm 9mm;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: "Inter", "Roboto", sans-serif;
    font-size: 7.7pt;
    line-height: 1.34;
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
    background: #141722;
    color: #f8fafc;
    border-radius: 9px;
    padding: 7px 13px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 3px solid #ec4899;
    flex-shrink: 0;
  }}
  .banner-left {{
    display: flex;
    align-items: baseline;
    gap: 10px;
  }}
  .banner h1 {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 15pt;
    margin: 0;
    letter-spacing: -0.01em;
  }}
  .banner .sub {{
    color: #f472b6;
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 7.5pt;
    letter-spacing: 0.08em;
    text-transform: uppercase;
  }}
  .banner-right {{
    font-size: 7.4pt;
    color: #cbd5e1;
    text-align: right;
  }}

  .cols-3 {{
    display: grid;
    grid-template-columns: 1.06fr 1.04fr 1.18fr;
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
  .col {{
    display: flex;
    flex-direction: column;
    gap: 7px;
    min-height: 0;
  }}
  .card {{
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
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
    background: #ec4899;
    color: #ffffff;
    padding: 1px 5px;
    border-radius: 4px;
  }}
  .tag-dark {{
    background: #141722;
    color: #f8fafc;
  }}

  table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 7.0pt;
  }}
  th {{
    background: #141722;
    color: #f8fafc;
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
    font-size: 6.4pt;
    font-weight: 700;
    display: flex;
    flex-direction: column;
    line-height: 1.12;
  }}
  .ch-num {{ font-family: "DejaVu Sans Mono", monospace; font-size: 7.3pt; }}
  .ch-name {{ font-weight: 500; }}

  .foot {{
    display: flex;
    justify-content: space-between;
    font-size: 6.8pt;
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

<!-- ==================== PAGE 1: NAVIGATION, PLAYING & SCALES ==================== -->
<div class="sheet">
  <div class="banner">
    <div class="banner-left">
      <h1>GRIODE</h1>
      <span class="sub">Quick Reference Poster · Sheet 1 of 2</span>
    </div>
    <div class="banner-right">
      <strong>Navigation · Playing Notes · Drumkits · Scales</strong><br/>
      Press another Menu button to switch · Press the active (bright pink) Menu button again to cycle gridgets
    </div>
  </div>

  <div class="cols-3">
    <!-- Col 1: Top buttons + 4 Menus + Channels -->
    <div class="col">
      <div class="card">
        <h2><span class="tag">TOP ROW</span> 8 Round Buttons</h2>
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
        <h2><span class="tag">MENUS</span> Complete Cycle Map</h2>
        <table>
          <thead><tr><th>Menu</th><th>Gridgets (tap again to cycle)</th></tr></thead>
          <tbody>
            <tr><td><strong>M1</strong><br/>Session / 5</td><td><strong>1. Loop Controller</strong> <em>(hold &gt;1s → Editor → ▼ Step Seq)</em><br/><strong>2. Scale Picker</strong></td></tr>
            <tr><td><strong>M2</strong> <em>(start)</em><br/>Note / 6</td><td><strong>Note Picker</strong> — tap M2 to cycle:<br/>Melodic: Chromatic → Diatonic → Magic Tone<br/>Drumkit: 4×8 Kit → 4×4 Kit</td></tr>
            <tr><td><strong>M3</strong><br/>Device / 7</td><td><strong>1. Instrument Picker</strong><br/><strong>2. Arpeggiator</strong> <em>(▲/▼ = 3 pages)</em><br/><strong>3. Latch</strong> <em>(pad Row 7, Col 2)</em></td></tr>
            <tr><td><strong>M4</strong><br/>User / 8</td><td><strong>1. Color Picker</strong> (0–63 test)<br/><strong>2. Mixer Faders</strong> (Vol / Cho / Rev)<br/><strong>3. Tempo (BPM)</strong> (50–199)</td></tr>
          </tbody>
        </table>
      </div>

      <div class="card">
        <h2><span class="tag tag-dark">16 CHANNELS</span> Switch via M3 → ◀ / ▶</h2>
        {channel_swatch_bar()}
      </div>
    </div>

    <!-- Col 2: Note Picker & Compact Drumkit -->
    <div class="col">
      <div class="card">
        <h2><span class="tag">M2</span> Playing Notes</h2>
        <div class="svg-center">{svg_chromatic_notepicker(compact=True, width=210)}</div>
        <ul class="mini-list">
          <li><strong>▲ / ▼</strong> Transpose ±1 octave · <strong>◀ / ▶</strong> Transpose ±1 semitone.</li>
          <li><strong>Chromatic:</strong> +1 right, +5 (4th) up. <strong>Diatonic:</strong> in-scale pads only!</li>
          <li><strong>Magic Tone (Tonnetz):</strong> +4 up, +7/−5 right (triangles = triads).</li>
          <li><strong>Colors:</strong> Channel = Root · Grey = Scale · Pink = You · Rose = Looper.</li>
        </ul>
      </div>

      <div class="card">
        <h2><span class="tag">M2</span> Drumkit Mode (Auto-Switched)</h2>
        <div class="svg-center">{svg_drumkit_notepicker(compact=True, width=285, bottom_half_only=True)}</div>
      </div>
    </div>

    <!-- Col 3: Scale Picker -->
    <div class="col">
      <div class="card">
        <h2><span class="tag">M1 × 2</span> Scale Picker (Global Key &amp; Scale)</h2>
        <div class="svg-center">{svg_scalepicker(compact=True, width=320)}</div>
        <table style="margin-top:5px;">
          <thead><tr><th>Row 2 — 7 Greek Modes</th><th>Row 1 — Extra Scales</th></tr></thead>
          <tbody>
            <tr><td><strong>1</strong> Major (Ionian) · <code>C D E F G A B</code></td><td><strong>1</strong> Harmonic Minor · <code>C D Eb F G Ab B</code></td></tr>
            <tr><td><strong>2</strong> Dorian · <code>C D Eb F G A Bb</code></td><td><strong>2</strong> Arabic (Dbl Harm Maj) · <code>C Db E F G Ab B</code></td></tr>
            <tr><td><strong>3</strong> Phrygian · <code>C Db Eb F G Ab Bb</code></td><td><strong>3</strong> Hungarian Minor · <code>C D Eb F# G Ab B</code></td></tr>
            <tr><td><strong>4</strong> Lydian · <code>C D E F# G A B</code></td><td><strong>4</strong> Hungarian · <code>C D Eb F# G Ab Bb</code></td></tr>
            <tr><td><strong>5</strong> Mixolydian · <code>C D E F G A Bb</code></td><td><strong>5</strong> Freygish (Phryg Dom) · <code>C Db E F G Ab Bb</code></td></tr>
            <tr><td><strong>6</strong> Aeolian (Nat Min) · <code>C D Eb F G Ab Bb</code></td><td><strong>6</strong> Blues · <code>C Eb F F# G Bb</code></td></tr>
            <tr><td><strong>7</strong> Locrian · <code>C Db Eb F Gb Ab Bb</code></td><td><em>Rows 4–5 toggle custom notes · (4,8) plays scale</em></td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>

  <div class="foot">
    <span>Griode User Documentation · github.com/jpetazzo/griode</span>
    <span>Tip: Plug multiple Launchpads at once — each gets its own active menu &amp; channel while sharing global scale, tempo &amp; looper!</span>
  </div>
</div>

<!-- ==================== PAGE 2: INSTRUMENTS, ARP, LOOPER & MIXER ==================== -->
<div class="sheet">
  <div class="banner">
    <div class="banner-left">
      <h1>GRIODE</h1>
      <span class="sub">Quick Reference Poster · Sheet 2 of 2</span>
    </div>
    <div class="banner-right">
      <strong>Instruments · Arpeggiator &amp; Riff Maker · Latch · Looper &amp; Step Sequencer · Mixer &amp; BPM</strong><br/>
      Settings auto-save as YAML in <code>state/</code> · Launchpad Pro blinks <code>Click</code> button on every beat
    </div>
  </div>

  <div class="cols-3-p2">
    <!-- Col 1: Instrument Picker + GM Table + Latch -->
    <div class="col">
      <div class="card">
        <h2><span class="tag">M3</span> Instrument Picker</h2>
        <div class="svg-center">{svg_instrumentpicker(compact=True, width=292)}</div>
        <table style="margin-top:4px;">
          <thead><tr><th>Row 7 (Col 1–8)</th><th>Row 6 (Col 1–8)</th></tr></thead>
          <tbody>
            <tr><td>1 Piano · 2 Chrom Perc</td><td>1 Reed · 2 Pipe</td></tr>
            <tr><td>3 Organ · 4 Guitar</td><td>3 Synth Lead · 4 Synth Pad</td></tr>
            <tr><td>5 Bass · 6 Strings</td><td>5 Synth FX · 6 Ethnic</td></tr>
            <tr><td>7 Ensemble · 8 Brass</td><td>7 Percussive · 8 Sound FX</td></tr>
          </tbody>
        </table>
        <ul class="mini-list">
          <li><strong>◀ / ▶</strong> Change MIDI Channel (1–16) · <strong>▲ / ▼</strong> Prev/Next instrument.</li>
          <li><strong>Rows 1–3:</strong> Live test keyboard right inside the picker.</li>
        </ul>
      </div>

      <div class="card">
        <h2><span class="tag">M3 × 3</span> Latch (Hold Mode)</h2>
        <ul class="mini-list" style="margin-top:0;">
          <li>Tap <strong>(Row 7, Col 2)</strong> to toggle Latch ON (bright pink) / OFF (rose).</li>
          <li>Notes stay held until tapped again — great with the Arpeggiator! Turning Latch OFF stops all held notes.</li>
        </ul>
      </div>
    </div>

    <!-- Col 2: Arpeggiator -->
    <div class="col">
      <div class="card">
        <h2><span class="tag">M3 × 2</span> Arpeggiator — Setup (▲)</h2>
        <div class="svg-center">{svg_arpsetup(compact=True, width=285)}</div>
      </div>

      <div class="card">
        <h2><span class="tag">M3 × 2</span> VELOGATE (Default) &amp; MOTIF (▼)</h2>
        <div class="svg-pair">
          <div>{svg_velogate(compact=True, width=148, show_notes=False)}</div>
          <div>{svg_motif(compact=True, width=148, show_notes=False)}</div>
        </div>
        <ul class="mini-list">
          <li><strong>▲ / ▼</strong> Switch pages (Setup ↔ VeloGate ↔ Motif) · <strong>◀ / ▶</strong> Scroll &gt;8 steps.</li>
          <li><strong>80s Bass:</strong> Enable Arp, Motif=Off (octaves), step 1=Row 1, step 3=Row 2.</li>
          <li><strong>Riff Maker:</strong> Motif Mode = <strong>Scale</strong> (Row 4, Col 2), draw melody, enable Latch!</li>
        </ul>
      </div>
    </div>

    <!-- Col 3: Looper + Step Seq + Mixer/BPM -->
    <div class="col">
      <div class="card">
        <h2><span class="tag">M1</span> Looper &amp; Step Sequencer</h2>
        <div class="svg-center">{svg_stepsequencer(compact=True, width=255)}</div>
        <ul class="mini-list">
          <li><strong>Loop Controller:</strong> ▲ PLAY · ▼ REC · ◀ Rewind · ▶ Play/Pause.</li>
          <li><strong>Record:</strong> ▼ REC → tap pad (fast blink) → ◀ → ▶ → play on M2!</li>
          <li><strong>Delete:</strong> Hold pad (&lt;1s) + ◀ · <strong>Edit:</strong> Hold pad &gt;1s (pink In/Out) → ▼ Step Seq.</li>
          <li><strong>Learn Mode:</strong> Default on M1 — tap an existing loop for Simon-Says.</li>
        </ul>
      </div>

      <div class="card">
        <h2><span class="tag">M4</span> Mixer Faders &amp; Tempo (BPM)</h2>
        <div class="svg-pair">
          <div>{svg_mixer_faders(compact=True, width=124)}</div>
          <div>{svg_bpmsetter(compact=True, width=124)}</div>
        </div>
        <ul class="mini-list">
          <li><strong>Faders (M4 × 2):</strong> ▲/▼ Vol ↔ Cho ↔ Rev · ◀ Ch 1–8 · ▶ Ch 9–16.</li>
          <li><strong>BPM (M4 × 3):</strong> Row 1 pads = −10, −1, +1, +10 (50–199 BPM).</li>
        </ul>
      </div>
    </div>
  </div>

  <div class="foot">
    <span>Griode User Documentation · Inspired by Jérôme Petazzoni &amp; Elodie Trinh's PyCon poster</span>
    <span>Quick Start: <code>.venv/bin/python griode.py</code> · Debug: <code>LOG_LEVEL=DEBUG</code></span>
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
        manual_html = tmp_dir / "manual.html"
        poster_html = tmp_dir / "poster.html"

        manual_html.write_text(build_manual_html(), encoding="utf-8")
        poster_html.write_text(build_poster_html(), encoding="utf-8")

        manual_pdf = OUT_DIR / "Griode-User-Manual.pdf"
        poster_pdf = OUT_DIR / "Griode-Quick-Reference-Poster.pdf"

        print("Rendering Griode-User-Manual.pdf...")
        render_pdf(manual_html, manual_pdf, tmp_dir / "prof-manual")
        print("Rendering Griode-Quick-Reference-Poster.pdf...")
        render_pdf(poster_html, poster_pdf, tmp_dir / "prof-poster")
        print("Done!")


if __name__ == "__main__":
    main()
