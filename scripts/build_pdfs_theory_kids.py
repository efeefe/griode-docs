#!/usr/bin/env python3
"""
Generate illustrated Music Theory Quest PDFs for 10-year-olds in both languages:
  - pdf/Griode-Music-Theory-for-Kids.pdf          (English)
  - pdf/Griode-Teoria-Musical-para-Criancas.pdf   (Brazilian Portuguese)

Focuses strictly on basic music theory fundamentals (pitch, half/whole steps,
octaves, pulse/rhythm, scales, major/minor moods, intervals, triads, 4-chord
progressions & song form) with bite-sized, game-based 10-minute levels designed
for easily distracted children.

Requires: chromium
"""

import html
import os
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "pdf"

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
    "AMBER_HI": "#f59e0b",
    "YELLOW_HI": "#facc15",
    "GREEN_HI": "#22c55e",
    "GREEN": "#16a34a",
    "SPRING": "#34d399",
    "CYAN_SKY": "#38bdf8",
    "SKY_HI": "#0ea5e9",
    "BLUE_HI": "#3b82f6",
    "BLUE_ORCHID": "#818cf8",
    "ORCHID_HI": "#a855f7",
    "MAGENTA_HI": "#d946ef",
    "MAGENTA_PINK": "#e879f9",
}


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
        ("ROSE", "M1"), ("PINK_HI", "M2"), ("ROSE", "M3"), ("ROSE", "M4"),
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
    note_w = (130 if compact else 190) if has_notes else 0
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
            stroke = "#363e54" if ck in ("OFF", "BLACK") else "rgba(255,255,255,0.25)"
            svg.append(
                f'<rect x="{px}" y="{py}" width="{pad_sz}" height="{pad_sz}" rx="5" '
                f'fill="{color}" stroke="{stroke}" stroke-width="0.7"/>'
            )
            if lbl:
                fs_p = 6.5 if len(lbl) >= 4 else (7.5 if len(lbl) == 3 else (8.8 if compact else 9.8))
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
# Custom Theory Teaching SVGs (100% faithful to Griode's exact grid math!)
# ---------------------------------------------------------------------------

def svg_cover_art() -> str:
    """Glowing Launchpad artwork with diagonal octave staircase + Sun & Moon chord triangles."""
    pads = {}
    # Background subtle scale dots
    for r in range(1, 9):
        for c in range(1, 9):
            if (r + c) % 4 == 0:
                pads[(r, c)] = ("GREY_LO", "")
    # Octave staircase (diagonal)
    pads[(1, 1)] = ("RED_HI", "C")
    pads[(2, 2)] = ("GREY_MD", "")
    pads[(3, 3)] = ("RED_HI", "C")
    # Sun Major L-triangle (C-E-G)
    pads[(3, 5)] = ("YELLOW_HI", "C")
    pads[(4, 5)] = ("AMBER_HI", "E")
    pads[(3, 6)] = ("AMBER_HI", "G")
    # Moon Minor 7-triangle (A-C-E) shifted up-right
    pads[(6, 4)] = ("SKY_HI", "A")
    pads[(6, 5)] = ("ORCHID_HI", "E")
    pads[(5, 5)] = ("SKY_HI", "C")
    # Musical sparkles
    pads[(8, 1)] = ("PINK_HI", "♪")
    pads[(8, 8)] = ("GREEN_HI", "★")
    pads[(1, 8)] = ("CYAN_SKY", "♫")
    pads[(7, 7)] = ("RED_HI", "C")
    top = [
        ("RED_HI", "▲"), ("AMBER_HI", "▼"), ("GREEN_HI", "◀"), ("SKY_HI", "▶"),
        ("ROSE", "M1"), ("PINK_HI", "M2"), ("OFF", "M3"), ("OFF", "M4"),
    ]
    return render_launchpad_svg("", "", pads=pads, top_buttons=top, width=290)


def svg_level1_steps(lang: str) -> str:
    names = ["C", "C#", "D", "D#", "E", "F", "F#", "G"]
    pads = {}
    for c in range(1, 9):
        if c == 1:
            pads[(1, c)] = ("RED_HI", "C")
        elif c == 2:
            pads[(1, c)] = ("PINK_HI", "+1")
        elif c == 3:
            pads[(1, c)] = ("GREEN_HI", "+2")
        elif names[c - 1] in ("E", "F", "G"):
            pads[(1, c)] = ("GREY_MD", names[c - 1])
        else:
            pads[(1, c)] = ("OFF", names[c - 1])
    # Row 2 dimly shown for context
    for c in range(1, 9):
        n = (48 + 5 + (c - 1)) % 12
        if n == 0:
            pads[(2, c)] = ("RED_HI", "C")
        elif n in {0, 2, 4, 5, 7, 9, 11}:
            pads[(2, c)] = ("GREY_LO", "")
    if lang == "en":
        title = "Level 1 — Row 1: Half-Step (+1) vs. Whole-Step (+2)"
        sub = "Red = Start (C) · Pink (+1) = Shark Half-Step · Green (+2) = Frog Whole-Step"
        notes = {2: "Higher row (ignore for now)", 1: "PLAY HERE! Slide left ↔ right"}
    else:
        title = "Fase 1 — Fileira 1: Semitom (+1) vs. Tom Inteiro (+2)"
        sub = "Vermelho = Início (C) · Rosa (+1) = Tubarão · Verde (+2) = Pulo de Sapo"
        notes = {2: "Fileira acima (ignore agora)", 1: "TOQUE AQUI! Deslize ◀ ▶"}
    return render_launchpad_svg(
        title, sub, pads=pads, row_notes=notes, width=420, rows=[2, 1], show_top=False
    )


def svg_level2_octaves(lang: str) -> str:
    major = {0, 2, 4, 5, 7, 9, 11}
    pads = {}
    for r in range(1, 9):
        for c in range(1, 9):
            n = (48 + 5 * (r - 1) + (c - 1)) % 12
            if n == 0:
                pads[(r, c)] = ("RED_HI", "C")
            elif n in major:
                pads[(r, c)] = ("GREY_MD", "")
            else:
                pads[(r, c)] = ("OFF", "")
    # Highlight the diagonal twin staircase
    for pos, lbl in [((1, 1), "C3"), ((3, 3), "C4"), ((5, 5), "C5"), ((7, 7), "C6")]:
        pads[pos] = ("PINK_HI" if pos in ((1, 1), (3, 3)) else "RED_HI", lbl)
    top = [
        ("RED_HI", "+8va"), ("RED_HI", "-8va"), ("OFF", "◀"), ("OFF", "▶"),
        ("ROSE", "M1"), ("PINK_HI", "M2"), ("OFF", "M3"), ("OFF", "M4"),
    ]
    if lang == "en":
        title = "Level 2 — The Diagonal Twin Staircase (Octaves)"
        sub = "2 rows UP + 2 columns RIGHT = exact higher Twin (+12 half-steps)!"
        notes = {
            7: "C6 (super high twin!)",
            5: "C5 (high twin)",
            3: "C4 (Twin of C3! Press both!)",
            1: "C3 (Home Note — start here)",
        }
    else:
        title = "Fase 2 — A Escadinha Diagonal de Gêmeas (Oitavas)"
        sub = "2 fileiras pra CIMA + 2 colunas pra DIREITA = Gêmea aguda (+12 semitons)!"
        notes = {
            7: "C6 (gêmea super aguda!)",
            5: "C5 (gêmea aguda)",
            3: "C4 (Gêmea de C3! Aperte junto!)",
            1: "C3 (Nota Casa — comece aqui)",
        }
    return render_launchpad_svg(title, sub, pads=pads, top_buttons=top, row_notes=notes, width=415)


def svg_level3_onepad(lang: str) -> str:
    pads = {(1, 1): ("RED_HI", "★")}
    top = [
        ("OFF", "▲"), ("OFF", "▼"), ("OFF", "◀"), ("OFF", "▶"),
        ("ROSE", "M1"), ("PINK_HI", "M2"), ("OFF", "M3"), ("ROSE", "M4"),
    ]
    if lang == "en":
        title = "Level 3 — One-Pad Rhythm Zone"
        sub = "Tap ONLY Red (1,1) to lock into the heartbeat!"
    else:
        title = "Fase 3 — Zona de Ritmo em 1 Só Pad"
        sub = "Bata SÓ no Vermelho (1,1) para sentir o pulso!"
    return render_launchpad_svg(title, sub, pads=pads, top_buttons=top, width=225, rows=[3, 2, 1], show_top=True)


def svg_level4_scale_builder(lang: str) -> str:
    pads = {}
    for c in (1, 2, 4, 5, 6):
        pads[(8, c)] = ("MAGENTA_PINK", "")
    for c in range(1, 8):
        pads[(7, c)] = ("PINK_HI" if c == 1 else "MAGENTA_PINK", ["C", "D", "E", "F", "G", "A", "B"][c - 1])
    for c, lbl in {1: "b2", 2: "b3", 4: "b5", 5: "b6", 6: "b7"}.items():
        pads[(5, c)] = ("BLUE_ORCHID", lbl)
    for c in range(1, 8):
        pads[(4, c)] = ("PINK_HI", str(c))
    pads[(4, 8)] = ("GREEN_HI", "▶!")
    for c in range(1, 8):
        pads[(2, c)] = ("PINK_HI" if c == 1 else "GREEN", ["Maj", "Dor", "Phr", "Lyd", "Mix", "Min", "Loc"][c - 1])
    for c in range(1, 7):
        pads[(1, c)] = ("GREEN", ["HM", "Ara", "HgM", "Hun", "Fre", "Blu"][c - 1])
    top = [
        ("OFF", "▲"), ("OFF", "▼"), ("OFF", "◀"), ("OFF", "▶"),
        ("PINK_HI", "M1"), ("ROSE", "M2"), ("OFF", "M3"), ("OFF", "M4"),
    ]
    if lang == "en":
        title = "Level 4 — Scale Builder (Press M1 Twice)"
        sub = "Rows 4–5 = toggle notes ON/OFF · Tap green ▶! at (4,8) to hear your scale!"
        notes = {
            7: "Root Key (C selected)",
            5: "In-between notes (dark)",
            4: "Major 1–7 · Col 8 = PLAY!",
            2: "Preset Moods (Col 1=Major)",
        }
    else:
        title = "Fase 4 — Construtor de Escalas (Aperte M1 Duas Vezes)"
        sub = "Fileiras 4–5 = ligar/desligar notas · Aperte ▶! verde em (4,8) para ouvir!"
        notes = {
            7: "Nota Casa (C selecionado)",
            5: "Notas extras (escuras)",
            4: "Maior 1–7 · Col 8 = OUVIR!",
            2: "Escalas prontas (Col 1=Maior)",
        }
    return render_launchpad_svg(title, sub, pads=pads, top_buttons=top, row_notes=notes, width=420)


def svg_level5_moods(lang: str) -> str:
    # Diatonic mode highlighting 1-2-3-1 on Row 1
    pads = {}
    scale = [1, 2, 3, 4, 5, 6, 7]
    for r in range(1, 5):
        for c in range(1, 9):
            deg = scale[(3 * (r - 1) + (c - 1)) % 7]
            if r == 1 and c in (1, 2, 3):
                pads[(r, c)] = ("PINK_HI" if c == 3 else ("RED_HI" if c == 1 else "AMBER_HI"), str(deg))
            elif deg == 1:
                pads[(r, c)] = ("RED_HI", "1")
            else:
                pads[(r, c)] = ("GREY_MD", str(deg))
    if lang == "en":
        title = "Level 5 — Diatonic Mode (Press M2 Once): Play 1 → 2 → 3 → 1!"
        sub = "All pads lit! Switch Major (Row 2 Col 1) ↔ Minor (Row 2 Col 6) & replay the SAME 3 pads!"
        notes = {
            3: "Every single pad is in key!",
            1: "Play 1–2–3–1 (3 is the Magic Mood Note!)",
        }
    else:
        title = "Fase 5 — Modo Diatônico (Aperte M2 1×): Toque 1 → 2 → 3 → 1!"
        sub = "Tudo aceso! Troque Maior (Fil. 2 Col 1) ↔ Menor (Fil. 2 Col 6) e repita os MESMOS pads!"
        notes = {
            3: "Absolutamente todo pad está no tom!",
            1: "Toque 1–2–3–1 (o 3 é a Nota Mágica do Clima!)",
        }
    return render_launchpad_svg(title, sub, pads=pads, row_notes=notes, width=425, rows=[4, 3, 2, 1], show_top=False)


def svg_level6_intervals(lang: str) -> str:
    major = {0, 2, 4, 5, 7, 9, 11}
    pads = {}
    for r in range(1, 5):
        for c in range(1, 9):
            n = (48 + 5 * (r - 1) + (c - 1)) % 12
            if n == 0:
                pads[(r, c)] = ("RED_HI", "C")
            elif n in major:
                pads[(r, c)] = ("GREY_MD", "")
            else:
                pads[(r, c)] = ("OFF", "")
    pads[(1, 1)] = ("RED_HI", "1")
    pads[(2, 1)] = ("SKY_HI", "4th" if lang == "en" else "4ª")
    pads[(2, 3)] = ("YELLOW_HI", "5th" if lang == "en" else "5ª")
    pads[(3, 3)] = ("PINK_HI", "8va")
    if lang == "en":
        title = "Level 6 — 3 Superhero Jumps (M2 Chromatic)"
        sub = "From Red (1,1): Blue = 4th (Wedding) · Yellow = 5th (Star Wars!) · Pink = Octave!"
        notes = {
            3: "Pink (3,3) = Octave (Twins!)",
            2: "Blue (2,1)=4th · Yellow (2,3)=5th!",
            1: "Start on Red (1,1) = Home (C)",
        }
    else:
        title = "Fase 6 — 3 Saltos Super-Heróis (M2 Cromático)"
        sub = "Do Vermelho (1,1): Azul = 4ª (Noiva) · Amarelo = 5ª (Star Wars!) · Rosa = Oitava!"
        notes = {
            3: "Rosa (3,3) = Oitava (Gêmeas!)",
            2: "Azul (2,1)=4ª · Amarelo (2,3)=5ª!",
            1: "Comece no Vermelho (1,1) = Casa",
        }
    return render_launchpad_svg(title, sub, pads=pads, row_notes=notes, width=425, rows=[4, 3, 2, 1], show_top=False)


def svg_level7_triangles(lang: str) -> str:
    # Exact Magic Tone (Tonnetz) grid!
    names = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
    major = {0, 2, 4, 5, 7, 9, 11}
    pads = {}
    for r in range(1, 6):
        for c in range(1, 9):
            n = (4 * (r - 1) + 7 * (c - 1)) % 12
            if n == 0:
                pads[(r, c)] = ("RED_HI", "C")
            elif n in major:
                pads[(r, c)] = ("GREY_LO", names[n])
            else:
                pads[(r, c)] = ("OFF", "")
    # Highlight Sun L-Triangle (C Major: 3,5 + 4,5 + 3,6)
    pads[(3, 5)] = ("YELLOW_HI", "C")
    pads[(4, 5)] = ("AMBER_HI", "E")
    pads[(3, 6)] = ("AMBER_HI", "G")
    # Highlight Moon 7-Triangle (E Minor: 2,1 + 1,2 + 2,2) so both triangles are non-overlapping & crystal clear!
    pads[(2, 1)] = ("SKY_HI", "E")
    pads[(1, 2)] = ("CYAN_SKY", "G")
    pads[(2, 2)] = ("SKY_HI", "B")
    if lang == "en":
        title = "Level 7 — Magic Tone Mode (Press M2 Twice): Sun 'L' vs. Moon '7'"
        sub = "Yellow 'L' = MAJOR Chord (Happy ☀) · Blue '7' = MINOR Chord (Serious ☾)"
        notes = {
            4: "Sun 'L' = (3,5)+(4,5)+(3,6) C Maj",
            3: "Press all 3 yellow pads together!",
            2: "Moon '7' = (2,1)+(1,2)+(2,2) E Min",
            1: "Press all 3 blue pads together!",
        }
    else:
        title = "Fase 7 — Modo Magic Tone (Aperte M2 2×): Sol 'L' vs. Lua '7'"
        sub = "'L' Amarelo = Acorde MAIOR (Alegre ☀) · '7' Azul = Acorde MENOR (Sério ☾)"
        notes = {
            4: "Sol 'L' = (3,5)+(4,5)+(3,6) Dó M",
            3: "Aperte os 3 amarelos juntos!",
            2: "Lua '7' = (2,1)+(1,2)+(2,2) Mi m",
            1: "Aperte os 3 azuis juntos!",
        }
    return render_launchpad_svg(title, sub, pads=pads, row_notes=notes, width=430, rows=[5, 4, 3, 2, 1], show_top=False)


def svg_level8_four_chords(lang: str) -> str:
    # Exact Magic Tone Rows 3-4, Cols 4-7 strip showing F, Am, C, G!
    names = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
    major = {0, 2, 4, 5, 7, 9, 11}
    pads = {}
    for r in range(2, 6):
        for c in range(1, 9):
            n = (4 * (r - 1) + 7 * (c - 1)) % 12
            if n == 0:
                pads[(r, c)] = ("RED_HI", "C")
            elif n in major:
                pads[(r, c)] = ("GREY_LO", names[n])
            else:
                pads[(r, c)] = ("OFF", "")
    # Highlight the 7 magic pads that contain ALL FOUR pop chords!
    pads[(3, 4)] = ("GREEN_HI", "F")
    pads[(4, 4)] = ("ORCHID_HI", "A")
    pads[(3, 5)] = ("RED_HI", "C")
    pads[(4, 5)] = ("YELLOW_HI", "E")
    pads[(3, 6)] = ("AMBER_HI", "G")
    pads[(4, 6)] = ("SKY_HI", "B")
    pads[(3, 7)] = ("SKY_HI", "D")
    if lang == "en":
        title = "Level 8 — The 4-Chord Hit Song Strip (M2 Magic Tone, Rows 3–4)"
        sub = "ALL 4 famous pop chords live side-by-side in Columns 4–7!"
        notes = {
            4: "Row 4: A (4,4) · E (4,5) · B (4,6)",
            3: "Row 3: F (3,4) · C (3,5) · G (3,6) · D (3,7)",
            2: "I=C · V=G · vi=Am · IV=F",
        }
    else:
        title = "Fase 8 — A Faixa dos 4 Acordes de Sucesso (Magic Tone, Fil. 3–4)"
        sub = "TODOS os 4 acordes mais famosos do pop moram coladinhos nas Colunas 4–7!"
        notes = {
            4: "Fil. 4: A (4,4) · E (4,5) · B (4,6)",
            3: "Fil. 3: F (3,4) · C (3,5) · G (3,6) · D (3,7)",
            2: "I=C · V=G · vi=Am · IV=F",
        }
    return render_launchpad_svg(title, sub, pads=pads, row_notes=notes, width=435, rows=[5, 4, 3, 2], show_top=False)


# ---------------------------------------------------------------------------
# Shared Publication-Grade Kids Theory CSS
# ---------------------------------------------------------------------------

def shared_css(top_left: str, top_right: str, page_word: str, of_word: str) -> str:
    return f"""
  @page {{
    size: A4 portrait;
    margin: 15mm 15mm 16mm 15mm;
    @top-left {{
      content: "{top_left}";
      font-family: "Bai Jamjuree", "Inter", sans-serif;
      font-size: 7.5pt;
      font-weight: 700;
      letter-spacing: 0.1em;
      color: #94a3b8;
    }}
    @top-right {{
      content: "{top_right}";
      font-family: "Inter", sans-serif;
      font-size: 7.5pt;
      color: #ec4899;
      font-weight: 600;
    }}
    @bottom-center {{
      content: "{page_word} " counter(page) " {of_word} " counter(pages);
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
    font-size: 9.8pt;
    line-height: 1.5;
    color: #1e293b;
    margin: 0;
    padding: 0;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}

  .cover {{
    width: 210mm;
    height: 297mm;
    background: linear-gradient(155deg, #0f172a 0%, #1e1b4b 52%, #3b0764 100%);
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
    font-size: 9.2pt;
    font-weight: 700;
    letter-spacing: 0.13em;
    text-transform: uppercase;
    background: rgba(56, 189, 248, 0.2);
    border: 1px solid #38bdf8;
    color: #bae6fd;
    padding: 4px 12px;
    border-radius: 999px;
    margin-bottom: 12px;
  }}
  .cover h1 {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 40pt;
    font-weight: 700;
    line-height: 1.02;
    margin: 0 0 12px 0;
    letter-spacing: -0.02em;
  }}
  .cover .lead {{
    font-size: 13.5pt;
    color: #e2e8f0;
    max-width: 480px;
    line-height: 1.45;
    margin: 0;
  }}
  .cover-art {{
    display: flex;
    justify-content: center;
    margin: 8mm 0;
  }}
  .cover-art-box {{
    padding: 15px;
    border-radius: 22px;
    background: rgba(255, 255, 255, 0.05);
    border: 1.5px solid rgba(255, 255, 255, 0.13);
    box-shadow: 0 22px 55px rgba(0, 0, 0, 0.45);
  }}
  .badges {{
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 15px;
  }}
  .badge {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 8.8pt;
    font-weight: 700;
    padding: 5px 11px;
    border-radius: 999px;
    color: #0f172a;
  }}
  .cover-foot {{
    border-top: 1px solid rgba(255, 255, 255, 0.14);
    padding-top: 12px;
    display: flex;
    justify-content: space-between;
    font-size: 8.4pt;
    color: #cbd5e1;
  }}

  .page-break {{ page-break-before: always; }}

  .guide-title {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 21pt;
    font-weight: 700;
    color: #0f172a;
    margin: 0 0 4px 0;
  }}
  .guide-sub {{
    color: #475569;
    font-size: 9.8pt;
    margin: 0 0 14px 0;
  }}

  .rules-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin-bottom: 14px;
  }}
  .rule-card {{
    background: #f8fafc;
    border: 1.5px solid #e2e8f0;
    border-top: 4px solid #ec4899;
    border-radius: 10px;
    padding: 10px 12px;
  }}
  .rule-card h3 {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 10.6pt;
    margin: 0 0 4px 0;
    color: #0f172a;
  }}
  .rule-card p {{ margin: 0; font-size: 8.7pt; color: #334155; }}

  .level-banner {{
    border-radius: 13px;
    padding: 11px 15px;
    color: #ffffff;
    margin-bottom: 11px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  .level-banner .kicker {{
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 8pt;
    font-weight: 700;
    letter-spacing: 0.13em;
    opacity: 0.92;
    text-transform: uppercase;
  }}
  .level-banner h1 {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 18pt;
    margin: 2px 0 2px 0;
    line-height: 1.15;
  }}
  .level-banner .meta {{
    font-size: 8.8pt;
    opacity: 0.94;
    margin: 0;
  }}
  .time-pill {{
    background: rgba(255, 255, 255, 0.2);
    border: 1px solid rgba(255, 255, 255, 0.35);
    border-radius: 999px;
    padding: 4px 10px;
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 8pt;
    font-weight: 700;
    white-space: nowrap;
    flex-shrink: 0;
  }}

  .setup-strip {{
    background: #141722;
    color: #f8fafc;
    border-radius: 8px;
    padding: 6px 11px;
    font-size: 8.7pt;
    margin-bottom: 10px;
  }}
  .setup-strip strong {{ color: #f472b6; }}

  h2 {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 11.8pt;
    font-weight: 700;
    color: #0f172a;
    margin: 10px 0 5px 0;
    break-after: avoid;
  }}
  p {{ margin: 0 0 6px 0; }}
  ul, ol {{ margin: 0 0 7px 0; padding-left: 19px; }}
  li {{ margin-bottom: 3px; }}

  .btn {{
    display: inline-block;
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 8pt;
    font-weight: 700;
    padding: 1px 5.5px;
    border-radius: 5px;
    background: #141722;
    color: #ffffff;
  }}
  .btn-pink {{ background: #ec4899; }}
  code {{
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 8.2pt;
    background: #f1f5f9;
    padding: 1px 4.5px;
    border-radius: 4px;
    border: 0.6px solid #e2e8f0;
  }}

  .svg-single {{
    background: #f8fafc;
    border: 1.5px solid #e2e8f0;
    border-radius: 11px;
    padding: 8px 12px;
    margin: 8px 0 10px 0;
    display: flex;
    justify-content: center;
    break-inside: avoid;
  }}

  .secret-box {{
    background: #f5f3ff;
    border: 1.5px solid #c4b5fd;
    border-left: 5px solid #8b5cf6;
    border-radius: 9px;
    padding: 8px 12px;
    margin: 7px 0 9px 0;
    break-inside: avoid;
  }}
  .secret-title {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 10pt;
    font-weight: 700;
    color: #5b21b6;
    margin: 0 0 4px 0;
  }}

  .game-row {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin-top: 8px;
    break-inside: avoid;
  }}
  .game-box {{
    background: #ecfdf5;
    border: 1.5px solid #6ee7b7;
    border-left: 5px solid #10b981;
    border-radius: 9px;
    padding: 8px 11px;
    font-size: 8.9pt;
  }}
  .game-title {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 10pt;
    font-weight: 700;
    color: #065f46;
    margin: 0 0 4px 0;
  }}
  .boss-box {{
    background: #fef9c3;
    border: 1.5px solid #fde047;
    border-left: 5px solid #eab308;
    border-radius: 9px;
    padding: 8px 11px;
    font-size: 8.9pt;
  }}
  .boss-title {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 10pt;
    font-weight: 700;
    color: #854d0e;
    margin: 0 0 4px 0;
  }}

  .rhythm-grid {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 7px;
    margin: 8px 0 10px 0;
    break-inside: avoid;
  }}
  .r-card {{
    background: #f8fafc;
    border: 1.5px solid #e2e8f0;
    border-radius: 9px;
    padding: 8px 7px;
    text-align: center;
    font-size: 8.2pt;
  }}
  .r-card .r-sym {{
    display: block;
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 12pt;
    font-weight: 700;
    color: #ec4899;
    margin-bottom: 2px;
  }}

  .recipe-strip {{
    display: flex;
    justify-content: center;
    gap: 6px;
    margin: 7px 0;
    flex-wrap: wrap;
  }}
  .r-pill {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 9pt;
    font-weight: 700;
    padding: 4px 9px;
    border-radius: 8px;
    color: #ffffff;
  }}

  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 7px 0 9px 0;
    font-size: 8.6pt;
  }}
  th {{
    background: #141722;
    color: #ffffff;
    font-family: "Bai Jamjuree", sans-serif;
    text-align: left;
    padding: 5.5px 8px;
  }}
  td {{
    padding: 5px 8px;
    border: 1px solid #e2e8f0;
    vertical-align: top;
  }}
  tbody tr:nth-child(even) {{ background: #f8fafc; }}

  .passport-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
    margin: 10px 0 14px 0;
  }}
  .p-stamp {{
    display: flex;
    align-items: center;
    gap: 10px;
    border: 1.5px solid #cbd5e1;
    border-radius: 10px;
    padding: 8px 10px;
    background: #f8fafc;
  }}
  .p-check {{
    width: 24px;
    height: 24px;
    border: 2.5px solid #ec4899;
    border-radius: 6px;
    flex-shrink: 0;
    background: #ffffff;
  }}
  .p-text {{ font-size: 8.6pt; line-height: 1.3; }}
  .p-text strong {{ display: block; font-family: "Bai Jamjuree", sans-serif; font-size: 9.8pt; color: #0f172a; }}
  .cert-banner {{
    background: linear-gradient(120deg, #1e1b4b, #6b21a8);
    color: #ffffff;
    border-radius: 12px;
    padding: 12px 16px;
    text-align: center;
    margin-top: 10px;
  }}
  .cert-banner h3 {{
    font-family: "Bai Jamjuree", sans-serif;
    font-size: 13pt;
    margin: 0 0 4px 0;
  }}
  .cert-line {{
    border-bottom: 1.5px dashed rgba(255,255,255,0.55);
    display: inline-block;
    width: 220px;
    margin: 6px 8px 0 8px;
  }}
"""


# ---------------------------------------------------------------------------
# ENGLISH EDITION HTML
# ---------------------------------------------------------------------------

def build_en_html() -> str:
    css = shared_css(
        "GRIODE · MUSIC THEORY QUEST (AGES ~10)",
        "Play first, name it second!",
        "Page",
        "of",
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<title>Griode — Music Theory Quest for 10-Year-Olds</title>
<style>{css}</style>
</head>
<body>

<!-- COVER -->
<section class="cover">
  <div class="rainbow-top"></div>
  <div>
    <div class="cover-tag">Teaching Method · Ages ~10 · Distraction-Friendly</div>
    <h1>Music Theory Quest</h1>
    <p class="lead">
      An 8-level hands-on game method for teaching the real fundamentals of music theory with Griode — zero lectures, zero complex menus, 10 minutes per level!
    </p>
  </div>

  <div class="cover-art">
    <div class="cover-art-box">
      {svg_cover_art()}
    </div>
  </div>

  <div>
    <div class="badges">
      <span class="badge" style="background:#facc15;">Pitch &amp; Octaves</span>
      <span class="badge" style="background:#4ade80;">Heartbeat &amp; Rhythm</span>
      <span class="badge" style="background:#38bdf8;">Major &amp; Minor Scales</span>
      <span class="badge" style="background:#f472b6;">Intervals &amp; Melodies</span>
      <span class="badge" style="background:#c084fc;">Triangle Chords &amp; Songs</span>
    </div>
    <div class="cover-foot">
      <span>Uses ONLY 1 Piano Sound + Menu M2 &amp; Scale Picker (M1×2)</span>
      <span>8 Ten-Minute Levels</span>
    </div>
  </div>
</section>

<!-- ADULT QUICK-START -->
<section class="page-break">
  <h1 class="guide-title">How to Run a 10-Minute Session (For Adults)</h1>
  <p class="guide-sub">Designed specifically for curious, easily distracted 10-year-olds — touch first, explain second, quit while it's still fun!</p>

  <div class="rules-grid">
    <div class="rule-card" style="border-top-color:#ec4899;">
      <h3>1. The 30-Second Touch Rule</h3>
      <p>Never talk for more than 30 seconds before the child presses a glowing pad. Let them <strong>hear and feel</strong> the sound first — then reveal its real music-theory name as a "secret code"!</p>
    </div>
    <div class="rule-card" style="border-top-color:#0ea5e9;">
      <h3>2. One Sound Only (Zero Distractions!)</h3>
      <p>Ignore the Looper, Step Sequencer, Arpeggiator, and Mixer! Stay on <strong>Channel 1 (Piano)</strong>. Don't open <code>M3</code> mid-lesson — save the Instrument Shop as a 2-minute reward <em>after</em> beating a level!</p>
    </div>
    <div class="rule-card" style="border-top-color:#22c55e;">
      <h3>3. 10 Minutes Max — Stop on a Win!</h3>
      <p>Each level takes <strong>10–12 minutes</strong> (or two 5-minute bursts). Stop as soon as they beat the Boss Quiz — leave them excited to unlock the next level tomorrow!</p>
    </div>
    <div class="rule-card" style="border-top-color:#f59e0b;">
      <h3>4. Close Eyes &amp; Swap Roles</h3>
      <p>Whenever attention wanders, turn the Launchpad away for an <strong>eyes-closed ear quiz</strong>, or swap seats so the kid tests <em>you</em> (make 1 silly mistake on purpose — instant engagement!).</p>
    </div>
  </div>

  <h2>The Only 2 Griode Menus Used in This Entire Method</h2>
  <table>
    <thead><tr><th>Menu Button</th><th>How You Use It in Music Theory Quest</th></tr></thead>
    <tbody>
      <tr><td><span class="btn btn-pink">M2</span> <em>(startup screen)</em></td><td><strong>Note Picker (Keyboard):</strong> Press <span class="btn btn-pink">M2</span> again to cycle <strong>1. Chromatic</strong> (all notes) → <strong>2. Diatonic</strong> (only scale notes) → <strong>3. Magic Tone</strong> (chord triangles). Arrows <span class="btn">▲</span> / <span class="btn">▼</span> jump octaves.</td></tr>
      <tr><td><span class="btn btn-pink">M1</span> <strong>twice</strong></td><td><strong>Scale Picker:</strong> Pick Major/Minor/Blues on the bottom green rows, toggle individual notes on the middle blue rows, and tap <strong>(Row 4, Col 8)</strong> to hear the whole scale automatically!</td></tr>
    </tbody>
  </table>

  <h2>The 8-Level Curriculum Map</h2>
  <table>
    <thead><tr><th>Level</th><th>Music Theory Concept</th><th>Griode Superpower Used</th></tr></thead>
    <tbody>
      <tr><td><strong>1</strong></td><td>Pitch, Half-Steps (Semitones) &amp; Whole-Steps</td><td><code>M2</code> Chromatic — Row 1 only (Shark vs. Frog!)</td></tr>
      <tr><td><strong>2</strong></td><td>7 Note Names, Tonic (Home Note) &amp; Octaves</td><td><code>M2</code> Chromatic — Red diagonal Twin staircase</td></tr>
      <tr><td><strong>3</strong></td><td>Pulse, Tempo (BPM), Bars of 4, Note Values &amp; Rests</td><td><code>M2</code> — Single Red Pad <code>(1,1)</code> rhythm game</td></tr>
      <tr><td><strong>4</strong></td><td>Major Scale Formula (W–W–H–W–W–W–H) &amp; Pentatonic</td><td><code>M1×2</code> Scale Picker — toggle Rows 4–5 + <code>▶!</code></td></tr>
      <tr><td><strong>5</strong></td><td>Happy Major vs. Serious Minor Moods (The Magic 3rd)</td><td><code>M2</code> Diatonic + <code>M1×2</code> instant mood swap</td></tr>
      <tr><td><strong>6</strong></td><td>Intervals (4th, 5th, Octave) &amp; Tension / Resolution</td><td><code>M2</code> Chromatic jumps + Diatonic Question/Answer</td></tr>
      <tr><td><strong>7</strong></td><td>Harmony, Chords &amp; Triads — Major vs. Minor</td><td><code>M2</code> Magic Tone — Sun <code>L</code> vs. Moon <code>7</code> triangles</td></tr>
      <tr><td><strong>8</strong></td><td>4-Chord Progressions (<code>I–V–vi–IV</code>) &amp; Song Form (<code>A/B</code>)</td><td><code>M2</code> Magic Tone — Rows 3–4, Cols 4–7 hit strip!</td></tr>
    </tbody>
  </table>
</section>

<!-- LEVEL 1 -->
<section class="page-break">
  <div class="level-banner" style="background:linear-gradient(120deg, #be185d, #ec4899);">
    <div>
      <div class="kicker">Level 01 · Pitch &amp; Steps</div>
      <h1>High, Low &amp; The 12-Step Ladder</h1>
      <p class="meta">Pitch · Half-Step (Semitone) · Whole-Step (Whole Tone)</p>
    </div>
    <div class="time-pill">10 MIN</div>
  </div>
  <div class="setup-strip"><strong>Setup:</strong> Default startup! Menu <span class="btn btn-pink">M2</span> Chromatic · Piano · <strong>Stay ONLY on Row 1 (bottom row)!</strong></div>

  <h2>1. Touch &amp; Hear (2 min)</h2>
  <ul>
    <li>Slide right along Row 1 from red <code>(1,1)</code> to <code>(1,8)</code>: going <strong>right</strong> sounds higher; going <strong>left</strong> sounds lower!</li>
    <li>Alternate two <strong>touching</strong> pads <code>(1,1)</code> and <code>(1,2)</code> — <em>dun-dun… dun-dun…</em> Sounds like a sneaking <strong>Shark</strong>!</li>
    <li>Now skip 1 pad: press <code>(1,1)</code> then <code>(1,3)</code> — a bright, bouncy <strong>Frog Jump</strong>!</li>
  </ul>

  <div class="svg-single">{svg_level1_steps("en")}</div>

  <div class="secret-box">
    <div class="secret-title">2. The Secret Music-Theory Names (1 min)</div>
    <ul style="margin-bottom:0;">
      <li><strong>Pitch:</strong> How high or low a musical sound is.</li>
      <li><strong>Half-Step (Semitone):</strong> The smallest jump in Western music — <strong>+1 pad right</strong> (Shark Step!).</li>
      <li><strong>Whole-Step (Whole Tone):</strong> 2 half-steps — <strong>+2 pads right</strong>, skipping 1 pad in between (Frog Jump!).</li>
    </ul>
  </div>

  <div class="game-row">
    <div class="game-box">
      <div class="game-title">3. Mini-Game: "Shark or Frog?" (4 min)</div>
      Hide the pads (or close eyes!). Adult plays either 2 touching pads (Half-Step) or skips 1 pad (Whole-Step). Kid shouts <strong>"SHARK!"</strong> or <strong>"FROG!"</strong> Score 5 to win!
    </div>
    <div class="boss-box">
      <div class="boss-title">4. Boss Quiz — Swap Roles! (3 min)</div>
      Kid hides their hands and plays 5 Shark or Frog jumps for <em>you</em> to guess! Make 1 silly mistake on purpose so they get to correct the teacher!
    </div>
  </div>
</section>

<!-- LEVEL 2 -->
<section class="page-break">
  <div class="level-banner" style="background:linear-gradient(120deg, #b91c1c, #ef4444);">
    <div>
      <div class="kicker">Level 02 · Note Names &amp; Octaves</div>
      <h1>The Home Note &amp; The Magical Twin</h1>
      <p class="meta">7 Note Names (C–B / Do–Ti) · Tonic (Home) · Octaves</p>
    </div>
    <div class="time-pill">10 MIN</div>
  </div>
  <div class="setup-strip"><strong>Setup:</strong> Menu <span class="btn btn-pink">M2</span> Chromatic · Look for the glowing <strong>Red pads</strong>!</div>

  <h2>1. Touch &amp; Hear (2 min)</h2>
  <ul>
    <li>Press bottom-left red <code>(1,1)</code> and diagonal red <code>(3,3)</code> <strong>at the exact same time</strong>! Notice how one is low and one is high, yet they blend together like <strong>magical twins</strong>!</li>
    <li>Tap the top <span class="btn">▲</span> and <span class="btn">▼</span> arrows — it's an elevator jumping the whole keyboard up or down one floor!</li>
  </ul>

  <div class="svg-single">{svg_level2_octaves("en")}</div>

  <div class="secret-box">
    <div class="secret-title">2. The Secret Music-Theory Names (1 min)</div>
    <ul style="margin-bottom:0;">
      <li><strong>The 7 Note Names:</strong> <code>C – D – E – F – G – A – B</code> (also sung <code>Do – Re – Mi – Fa – Sol – La – Ti</code>), plus 5 dark in-between notes = <strong>12 notes total</strong>, then the ladder repeats!</li>
      <li><strong>Tonic (Home Note):</strong> Every red pad (<code>C</code>) is our musical "home base."</li>
      <li><strong>Octave:</strong> Distance to your higher/lower twin (+12 half-steps) — always <strong>2 rows UP + 2 columns RIGHT</strong>!</li>
    </ul>
  </div>

  <div class="game-row">
    <div class="game-box">
      <div class="game-title">3. Mini-Game: "Twin Hunter" (4 min)</div>
      Adult taps any lit pad on Row 1 or 2. Kid uses the secret rule <strong>"2 up, 2 right!"</strong> to find its higher twin and plays both together to hear them blend!
    </div>
    <div class="boss-box">
      <div class="boss-title">4. Boss Quiz — Twins or Strangers? (3 min)</div>
      Eyes closed! Adult plays either an <strong>Octave</strong> (e.g. <code>(1,1)+(3,3)</code>) or clashing neighbors (<code>(1,1)+(1,2)</code>). Kid yells <strong>"TWINS!"</strong> or <strong>"STRANGERS!"</strong>
    </div>
  </div>
</section>

<!-- LEVEL 3 -->
<section class="page-break">
  <div class="level-banner" style="background:linear-gradient(120deg, #b45309, #f59e0b);">
    <div>
      <div class="kicker">Level 03 · Pulse &amp; Rhythm</div>
      <h1>The Steady Heartbeat</h1>
      <p class="meta">Beat / Pulse · Tempo (BPM) · Bars of 4 · Note Values &amp; Rests</p>
    </div>
    <div class="time-pill">10 MIN</div>
  </div>
  <div class="setup-strip"><strong>Setup:</strong> Menu <span class="btn btn-pink">M2</span> · Use <strong>ONLY Red Pad (1,1)</strong>! <em>(Optional quick peek at <span class="btn btn-pink">M4</span> × 3 for BPM)</em></div>

  <h2>1. Touch &amp; Hear (2 min)</h2>
  <p>Count a steady <strong>1 – 2 – 3 – 4 | 1 – 2 – 3 – 4</strong> while tapping ONLY red pad <code>(1,1)</code> (hit beat <strong>1</strong> a little stronger!). Now try these 4 rhythm moves without losing your steady heartbeat:</p>

  <div class="rhythm-grid">
    <div class="r-card"><span class="r-sym">WALK</span><strong>Quarter Note</strong><br/>1 beat · tap every number (<code>1, 2, 3, 4</code>)</div>
    <div class="r-card"><span class="r-sym">GIANT STEP</span><strong>Half Note</strong><br/>2 beats · hold long (<code>1–2, 3–4</code>)</div>
    <div class="r-card"><span class="r-sym">JOG-JOG</span><strong>Eighth Notes</strong><br/>2 fast taps inside 1 beat!</div>
    <div class="r-card"><span class="r-sym">FREEZE!</span><strong>Rest</strong><br/>1 beat of SILENCE (hands up: <em>"shh!"</em>)</div>
  </div>

  <div class="svg-single">{svg_level3_onepad("en")}</div>

  <div class="secret-box">
    <div class="secret-title">2. The Secret Music-Theory Names (1 min)</div>
    <ul style="margin-bottom:0;">
      <li><strong>Pulse / Beat:</strong> The steady invisible clock ticking underneath every song.</li>
      <li><strong>Tempo (BPM):</strong> How fast the heartbeat is (try peeking at <code>M4 × 3</code>: <code>70</code> = turtle 🐢, <code>120</code> = pop, <code>160</code> = rocket 🚀 — then jump right back to <code>M2</code>!).</li>
      <li><strong>Bar (Measure) &amp; Rest:</strong> Grouping beats into 4s (<code>1–2–3–4</code>) — and planned silence (<strong>Rest</strong>) is just as musical as sound!</li>
    </ul>
  </div>

  <div class="game-row">
    <div class="game-box">
      <div class="game-title">3. Mini-Game: "Secret Morse Code" (4 min)</div>
      Adult taps a 4-beat pattern on <code>(1,1)</code> (e.g. <code>Walk – Walk – Jog-Jog – Freeze!</code>). Kid echoes it back! Put a <strong>Freeze</strong> on beat 3 for extra giggles.
    </div>
    <div class="boss-box">
      <div class="boss-title">4. Boss Quiz — 1-Pad Drummer! (3 min)</div>
      Kid invents their own 4-beat code using at least <strong>one Giant Step</strong> and <strong>one Freeze</strong>, loops it 3 times cleanly, and teaches it to you!
    </div>
  </div>
</section>

<!-- LEVEL 4 -->
<section class="page-break">
  <div class="level-banner" style="background:linear-gradient(120deg, #15803d, #22c55e);">
    <div>
      <div class="kicker">Level 04 · Scales</div>
      <h1>The Secret Scale Recipe</h1>
      <p class="meta">Scales · Major Formula (W–W–H–W–W–W–H) · Pentatonic Scale</p>
    </div>
    <div class="time-pill">10 MIN</div>
  </div>
  <div class="setup-strip"><strong>Setup:</strong> Press <span class="btn btn-pink">M1</span> <strong>TWICE</strong> to open the <strong>Scale Picker</strong>!</div>

  <h2>1. Touch &amp; Hear (2 min)</h2>
  <p>Look at <strong>Rows 4 &amp; 5</strong> — it's a mini piano keyboard showing the 7 pink notes in our Major team! Tap green <strong><code>▶!</code> at (Row 4, Col 8)</strong> and hear Griode play the whole ladder from <code>1</code> to <code>8</code>!</p>

  <div class="recipe-strip">
    <span class="r-pill" style="background:#22c55e;">W (Frog)</span>
    <span class="r-pill" style="background:#22c55e;">W (Frog)</span>
    <span class="r-pill" style="background:#ec4899;">H (Shark)</span>
    <span class="r-pill" style="background:#22c55e;">W (Frog)</span>
    <span class="r-pill" style="background:#22c55e;">W (Frog)</span>
    <span class="r-pill" style="background:#22c55e;">W (Frog)</span>
    <span class="r-pill" style="background:#ec4899;">H (Shark)</span>
  </div>

  <div class="svg-single">{svg_level4_scale_builder("en")}</div>

  <div class="secret-box">
    <div class="secret-title">2. The Secret Music-Theory Names (1 min)</div>
    <ul style="margin-bottom:0;">
      <li><strong>Scale:</strong> A chosen "team" of notes (usually 7 out of 12) that sound great together.</li>
      <li><strong>Major Scale Recipe:</strong> <code>W – W – H – W – W – W – H</code> — notice on Rows 4–5 that <code>3→4</code> and <code>7→8</code> have no dark note between them (those are the two Shark Steps!).</li>
    </ul>
  </div>

  <div class="game-row">
    <div class="game-box">
      <div class="game-title">3. Mini-Game: "Break &amp; Fix the Scale!" (4 min)</div>
      Kid looks away. Adult flips 1 note wrong on Rows 4–5 and taps <code>▶!</code> at <code>(4,8)</code>. Kid listens for the wonky note, repairs Rows 4–5 back to Major, and plays <code>▶!</code> to check!
    </div>
    <div class="boss-box">
      <div class="boss-title">4. Boss Quiz — 5-Note Superhero Scale! (3 min)</div>
      On Row 4, turn <strong>OFF</strong> notes <strong>4</strong> and <strong>7</strong> (leaving <code>1–2–3–5–6</code>) and tap <code>▶!</code>. Secret name: <strong>Major Pentatonic</strong> (<em>penta</em> = 5!) — used in thousands of hit songs!
    </div>
  </div>
</section>

<!-- LEVEL 5 -->
<section class="page-break">
  <div class="level-banner" style="background:linear-gradient(120deg, #0369a1, #0ea5e9);">
    <div>
      <div class="kicker">Level 05 · Major vs. Minor</div>
      <h1>Happy vs. Sad — Musical Moods!</h1>
      <p class="meta">Major Scale · Natural Minor Scale · The Magic 3rd</p>
    </div>
    <div class="time-pill">10 MIN</div>
  </div>
  <div class="setup-strip"><strong>Setup:</strong> Menu <span class="btn btn-pink">M2</span> — press <span class="btn btn-pink">M2</span> <strong>ONCE</strong> so ALL 64 pads light up (<strong>Diatonic Mode</strong>)!</div>

  <h2>1. Touch &amp; Hear (2 min)</h2>
  <ul>
    <li>In <strong>Diatonic Mode</strong>, make sure you're in Major (<code>M1×2</code> → Row 2 Col 1). On Row 1, play <strong><code>Col 1 → Col 2 → Col 3 → Col 1</code></strong> (<code>1–2–3–1</code>). Sunny and happy!</li>
    <li>Now open <code>M1×2</code> and tap <strong>Row 2, Col 6 (Natural Minor)</strong>. Jump back to <code>M2</code> and play the <strong>EXACT SAME 3 PADS</strong> (<code>1–2–3–1</code>)! Same fingers — totally different emotion!</li>
  </ul>

  <div class="svg-single">{svg_level5_moods("en")}</div>

  <div class="secret-box">
    <div class="secret-title">2. The Secret Music-Theory Names (1 min)</div>
    <ul style="margin-bottom:0;">
      <li><strong>Major Scale (Row 2, Col 1):</strong> Bright, sunny, happy mood!</li>
      <li><strong>Natural Minor Scale (Row 2, Col 6):</strong> Serious, dramatic, emotional, or mysterious mood!</li>
      <li><strong>The Magic 3rd:</strong> Lowering note <strong>3</strong> by just <strong>1 tiny Half-Step</strong> flips happy into sad/serious!</li>
    </ul>
  </div>

  <div class="game-row">
    <div class="game-box">
      <div class="game-title">3. Mini-Game: "Movie Director!" (4 min)</div>
      Kid looks away while adult picks <strong>Major</strong> (R2 C1 = Cartoon), <strong>Minor</strong> (R2 C6 = Storm/Hero), or <strong>Blues</strong> (R1 C6 = Detective) in <code>M1×2</code>, then returns to <code>M2</code> Diatonic. Kid jams 5 seconds &amp; guesses the movie!
    </div>
    <div class="boss-box">
      <div class="boss-title">4. Boss Quiz — Same Tune, Two Movies! (3 min)</div>
      Kid makes up a 5-note tune on Row 1 in <strong>Major</strong>, then switches to <strong>Minor</strong> themselves (<code>M1×2</code> → R2 C6 → <code>M2</code>) to replay their tune as a villain theme!
    </div>
  </div>
</section>

<!-- LEVEL 6 -->
<section class="page-break">
  <div class="level-banner" style="background:linear-gradient(120deg, #0f766e, #14b8a6);">
    <div>
      <div class="kicker">Level 06 · Intervals &amp; Melody</div>
      <h1>Musical Jumps &amp; Storytelling</h1>
      <p class="meta">Steps vs. Leaps · 4th, 5th &amp; Octave · Question (?) &amp; Answer (.)</p>
    </div>
    <div class="time-pill">10 MIN</div>
  </div>
  <div class="setup-strip"><strong>Setup:</strong> Start in <span class="btn btn-pink">M2</span> <strong>Chromatic</strong> (C Major), then press <span class="btn btn-pink">M2</span> once for <strong>Diatonic</strong>!</div>

  <h2>1. Touch &amp; Hear (2 min)</h2>
  <ul>
    <li>In <strong>Chromatic Mode</strong>, start from Red <code>(1,1)</code> and test 3 famous jumps: <strong><code>(2,1)</code> = 4th</strong> (<em>Here Comes the Bride!</em>), <strong><code>(2,3)</code> = 5th</strong> (<em>Star Wars!</em> 🚀), and <strong><code>(3,3)</code> = Octave</strong> (<em>Twins!</em>).</li>
    <li>Now switch to <strong>Diatonic Mode</strong> (<code>M2</code> once): walk up <code>Col 1 → 2 → 3 → 4 → 5 → 6 → 7</code> and <strong>STOP on Col 7</strong>! Wait 3 seconds — feels like a cliffhanger! Now hit Red <code>Col 8</code> — instant relief!</li>
  </ul>

  <div class="svg-single">{svg_level6_intervals("en")}</div>

  <div class="secret-box">
    <div class="secret-title">2. The Secret Music-Theory Names (1 min)</div>
    <ul style="margin-bottom:0;">
      <li><strong>Interval:</strong> The jump distance between any two notes (small <strong>Step</strong> vs. big <strong>Leap</strong>).</li>
      <li><strong>Tension &amp; Resolution:</strong> Stopping on a white/grey pad sounds like a <strong>Question (?)</strong>; landing back on a <strong>Red Home Pad (Tonic)</strong> sounds like the <strong>Answer (.)</strong>!</li>
    </ul>
  </div>

  <div class="game-row">
    <div class="game-box">
      <div class="game-title">3. Mini-Game: "Question &amp; Answer Ping-Pong" (4 min)</div>
      In <code>M2</code> Diatonic: Adult plays a 4-note <strong>Question</strong> ending on a <em>white pad</em>. Kid replies with a 4-note <strong>Answer</strong> landing safely on a <strong>Red Home pad</strong>! Go back and forth 6 times!
    </div>
    <div class="boss-box">
      <div class="boss-title">4. Boss Quiz — Star Wars or Wedding? (3 min)</div>
      In <code>M2</code> Chromatic, eyes closed! Adult plays a <strong>4th</strong>, <strong>5th</strong>, or <strong>Octave</strong> from <code>(1,1)</code>. Kid shouts <strong>"WEDDING!"</strong>, <strong>"STAR WARS!"</strong>, or <strong>"TWINS!"</strong>
    </div>
  </div>
</section>

<!-- LEVEL 7 -->
<section class="page-break">
  <div class="level-banner" style="background:linear-gradient(120deg, #6b21a8, #a855f7);">
    <div>
      <div class="kicker">Level 07 · Harmony &amp; Chords</div>
      <h1>Magic Triangles — Building Chords!</h1>
      <p class="meta">Harmony · Triads (1 + 3 + 5) · Major (Sun) vs. Minor (Moon) Chords</p>
    </div>
    <div class="time-pill">10 MIN</div>
  </div>
  <div class="setup-strip"><strong>Setup:</strong> C Major · Press <span class="btn btn-pink">M2</span> <strong>TWICE</strong> from Chromatic to enter <strong>Magic Tone Mode</strong>!</div>

  <h2>1. Touch &amp; Hear (2 min)</h2>
  <ul>
    <li>Press the 3 <strong>yellow "L" pads</strong> together: <code>(3,5) + (4,5) + (3,6)</code> (<code>C–E–G</code>) → <strong>SUNNY MAJOR CHORD! ☀️</strong></li>
    <li>Now press the 3 <strong>blue "7" pads</strong> together: <code>(2,1) + (1,2) + (2,2)</code> (<code>E–G–B</code>) → <strong>MOODY MINOR CHORD! 🌙</strong></li>
    <li><em>Tip for small hands:</em> Use <strong>two hands</strong> — left index finger on one pad, right hand on the other two!</li>
  </ul>

  <div class="svg-single">{svg_level7_triangles("en")}</div>

  <div class="secret-box">
    <div class="secret-title">2. The Secret Music-Theory Names (1 min)</div>
    <ul style="margin-bottom:0;">
      <li><strong>Harmony &amp; Triad:</strong> Playing <strong>3 notes at the same time</strong> built by skipping every other scale note (<code>1 + 3 + 5</code>).</li>
      <li><strong>Major Triad ("L" Sun Triangle):</strong> Bright, happy, strong chord — works in <em>any</em> 2×2 square on Magic Tone!</li>
      <li><strong>Minor Triad ("7" Moon Triangle):</strong> Serious, mysterious, emotional chord — works in <em>any</em> 2×2 square!</li>
    </ul>
  </div>

  <div class="game-row">
    <div class="game-box">
      <div class="game-title">3. Mini-Game: "Sun or Moon?" (4 min)</div>
      Eyes closed! Adult presses ANY <strong>L triangle</strong> (Major) or ANY <strong>7 triangle</strong> (Minor) on Magic Tone. Kid shouts <strong>"SUN! (Major)"</strong> or <strong>"MOON! (Minor)"</strong> — 5 in a row wins!
    </div>
    <div class="boss-box">
      <div class="boss-title">4. Boss Quiz — Slide the Shape! (3 min)</div>
      Freeze your fingers in the <strong>L shape</strong> and slide around the grid to discover 3 different Major chords — then freeze in the <strong>7 shape</strong> and find 3 Minor chords!
    </div>
  </div>
</section>

<!-- LEVEL 8 -->
<section class="page-break">
  <div class="level-banner" style="background:linear-gradient(120deg, #4338ca, #6366f1);">
    <div>
      <div class="kicker">Level 08 · Progressions &amp; Composing</div>
      <h1>The 4-Chord Hit Song Maker!</h1>
      <p class="meta">Chord Progressions (I – V – vi – IV) · Song Form (Part A / Part B)</p>
    </div>
    <div class="time-pill">12 MIN</div>
  </div>
  <div class="setup-strip"><strong>Setup:</strong> C Major · <span class="btn btn-pink">M2</span> <strong>Magic Tone Mode</strong> · Focus on <strong>Rows 3–4, Columns 4–7</strong>!</div>

  <h2>1. Touch &amp; Hear (2 min)</h2>
  <p>The <strong>4 most famous chords in pop &amp; movie music</strong> live right next door to each other! Play each triangle for <strong>4 steady beats</strong> (<code>1–2–3–4</code>):</p>
  <ul style="list-style:none;padding-left:4px;">
    <li><strong>1. I — C Major (<code>L</code>):</strong> <code>(3,5)+(4,5)+(3,6)</code> &nbsp;·&nbsp; <strong>2. V — G Major (<code>L</code>):</strong> <code>(3,6)+(4,6)+(3,7)</code></li>
    <li><strong>3. vi — A Minor (<code>7</code>):</strong> <code>(4,4)+(3,5)+(4,5)</code> &nbsp;·&nbsp; <strong>4. IV — F Major (<code>L</code>):</strong> <code>(3,4)+(4,4)+(3,5)</code></li>
  </ul>

  <div class="svg-single">{svg_level8_four_chords("en")}</div>

  <div class="secret-box">
    <div class="secret-title">2. The Secret Music-Theory Names (1 min)</div>
    <ul style="margin-bottom:0;">
      <li><strong>Chord Progression:</strong> A repeating chain of chords telling a story (<strong>UPPERCASE</strong> = Major Sun <code>I, IV, V</code> · <strong>lowercase</strong> = Minor Moon <code>vi</code>).</li>
      <li><strong>Song Form (A &amp; B):</strong> Alternating a <strong>Verse (Part A)</strong> (e.g. <code>C–G–Am–F</code>) with a <strong>Chorus (Part B)</strong> (e.g. <code>Am–F–C–G</code>)!</li>
    </ul>
  </div>

  <div class="game-row">
    <div class="game-box">
      <div class="game-title">3. Mini-Game: "Shuffle the 4 Chords!" (4 min)</div>
      Mix up the order of <code>C</code>, <code>G</code>, <code>Am</code>, and <code>F</code> (try <code>F–C–G–Am</code> or <code>Am–F–C–G</code>!) and play 4 beats each. Which order sounds heroic? Which sounds dreamy?
    </div>
    <div class="boss-box">
      <div class="boss-title">4. Final Boss — Compose a 2-Part Hit! (3 min)</div>
      Play your Part <strong>A</strong> order twice, switch to your Part <strong>B</strong> order twice, and finish with one big <strong>C Major (I)</strong> chord! You just composed a real song! 🎉
    </div>
  </div>
</section>

<!-- PASSPORT & ADULT SURVIVAL SHEET -->
<section class="page-break">
  <h1 class="guide-title">8-Level Music Theory Explorer Passport</h1>
  <p class="guide-sub">Check off each box as soon as you beat the level's Boss Quiz!</p>

  <div class="passport-grid">
    <div class="p-stamp"><div class="p-check"></div><div class="p-text"><strong>Level 1: The 12-Step Ladder</strong>Pitch, Half-Steps &amp; Whole-Steps</div></div>
    <div class="p-stamp"><div class="p-check"></div><div class="p-text"><strong>Level 2: The Magical Twin</strong>Note Names, Tonic &amp; Octaves</div></div>
    <div class="p-stamp"><div class="p-check"></div><div class="p-text"><strong>Level 3: Steady Heartbeat</strong>Pulse, Tempo, Bars &amp; Rests</div></div>
    <div class="p-stamp"><div class="p-check"></div><div class="p-text"><strong>Level 4: Scale Recipe</strong>Major &amp; Pentatonic Scales</div></div>
    <div class="p-stamp"><div class="p-check"></div><div class="p-text"><strong>Level 5: Happy vs. Sad</strong>Major vs. Minor Moods</div></div>
    <div class="p-stamp"><div class="p-check"></div><div class="p-text"><strong>Level 6: Jumps &amp; Stories</strong>Intervals, Question &amp; Answer</div></div>
    <div class="p-stamp"><div class="p-check"></div><div class="p-text"><strong>Level 7: Magic Triangles</strong>Major &amp; Minor Triads</div></div>
    <div class="p-stamp"><div class="p-check"></div><div class="p-text"><strong>Level 8: 4-Chord Hit Maker</strong>Progressions &amp; Song Form</div></div>
  </div>

  <div class="cert-banner">
    <h3>Music Theory Explorer Certificate</h3>
    <div>Awarded to <span class="cert-line"></span> Date <span class="cert-line" style="width:110px;"></span></div>
  </div>

  <h2 style="margin-top:16px;">Adult Survival Cheat Sheet: What To Do When Focus Drifts</h2>
  <table>
    <thead><tr><th>What Happens</th><th>30-Second Reset Trick</th></tr></thead>
    <tbody>
      <tr><td><strong>"Too much talking / boring!"</strong></td><td>Stop explaining mid-sentence! Switch straight to a 60-second <strong>Eyes-Closed Ear Quiz</strong> (<em>Shark/Frog</em>, <em>Twins/Strangers</em>, or <em>Sun/Moon</em>).</td></tr>
      <tr><td><strong>Mashing random pads non-stop</strong></td><td>Turn it into a <strong>Freeze Game</strong>: <em>"Play as wild as you want while my hand is UP — FREEZE dead silent when my hand drops!"</em> (Instant rest &amp; rhythm control!)</td></tr>
      <tr><td><strong>Begging for the Instrument Shop (<code>M3</code>)</strong></td><td>Make a deal: <em>"Beat 3 rounds of this game and you earn 2 minutes in <code>M3</code> to pick our sound for the Boss Quiz!"</em></td></tr>
      <tr><td><strong>Struggling with 3-finger chords</strong></td><td>Use <strong>both hands</strong>! Left index on one triangle pad + right hand on the other two pads — zero finger stretching!</td></tr>
      <tr><td><strong>Energy hits zero</strong></td><td><strong>Stop right there &amp; celebrate!</strong> Check off their progress. 8 happy minutes beat 25 grumpy minutes every time.</td></tr>
    </tbody>
  </table>
</section>

</body>
</html>
"""


# ---------------------------------------------------------------------------
# PORTUGUESE (PT-BR) EDITION HTML
# ---------------------------------------------------------------------------

def build_ptbr_html() -> str:
    css = shared_css(
        "GRIODE · MISSÃO TEORIA MUSICAL (~10 ANOS)",
        "Toque primeiro, nomeie depois!",
        "Página",
        "de",
    )
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8" />
<title>Griode — Missão Teoria Musical para Crianças</title>
<style>{css}</style>
</head>
<body>

<!-- CAPA -->
<section class="cover">
  <div class="rainbow-top"></div>
  <div>
    <div class="cover-tag">Método Prático · ~10 Anos · Antidistração</div>
    <h1>Missão Teoria Musical</h1>
    <p class="lead">
      Um método lúdico em 8 fases para ensinar os fundamentos reais da teoria musical com o Griode — zero palestras longas, zero menus complicados, 10 minutos por fase!
    </p>
  </div>

  <div class="cover-art">
    <div class="cover-art-box">
      {svg_cover_art()}
    </div>
  </div>

  <div>
    <div class="badges">
      <span class="badge" style="background:#facc15;">Altura &amp; Oitavas</span>
      <span class="badge" style="background:#4ade80;">Pulso &amp; Ritmo</span>
      <span class="badge" style="background:#38bdf8;">Escalas Maior &amp; Menor</span>
      <span class="badge" style="background:#f472b6;">Intervalos &amp; Melodias</span>
      <span class="badge" style="background:#c084fc;">Acordes em Triângulo &amp; Músicas</span>
    </div>
    <div class="cover-foot">
      <span>Usa SÓ 1 Som de Piano + Menu M2 &amp; Seletor de Escalas (M1×2)</span>
      <span>8 Fases de 10 Minutos</span>
    </div>
  </div>
</section>

<!-- GUIA RÁPIDO PARA ADULTOS -->
<section class="page-break">
  <h1 class="guide-title">Como Conduzir uma Sessão de 10 Minutos (Adultos)</h1>
  <p class="guide-sub">Feito sob medida para crianças curiosas e que se distraem fácil — toque primeiro, explique depois e pare enquanto ainda está divertido!</p>

  <div class="rules-grid">
    <div class="rule-card" style="border-top-color:#ec4899;">
      <h3>1. Regra dos 30 Segundos</h3>
      <p>Nunca fale por mais de 30 segundos sem a criança apertar um quadradinho luminoso. Deixe-a <strong>ouvir e sentir</strong> o conceito primeiro — só depois revele o nome oficial como "código secreto"!</p>
    </div>
    <div class="rule-card" style="border-top-color:#0ea5e9;">
      <h3>2. Um Som Só (Zero Distrações!)</h3>
      <p>Esqueça Looper, Sequenciador, Arpejador e Mixer! Fique no <strong>Canal 1 (Piano)</strong>. Não abra <code>M3</code> no meio da aula — use a Loja de Instrumentos como recompensa de 2 minutos <em>após</em> concluir a fase!</p>
    </div>
    <div class="rule-card" style="border-top-color:#22c55e;">
      <h3>3. Máximo 10 Minutos — Pare na Vitória!</h3>
      <p>Cada fase leva <strong>10–12 minutos</strong> (ou dois blocos de 5 minutos). Assim que vencer o Desafio do Chefão, encerre — deixe vontade de desbloquear a próxima fase amanhã!</p>
    </div>
    <div class="rule-card" style="border-top-color:#f59e0b;">
      <h3>4. Olhos Fechados &amp; Troca de Papéis</h3>
      <p>Se o foco começar a escapar, vire o Launchpad para um <strong>quiz de ouvido com olhos fechados</strong> ou troque de papel para a criança testar <em>você</em> (erre 1 de propósito — engajamento imediato!).</p>
    </div>
  </div>

  <h2>Os Únicos 2 Menus Usados Neste Método Inteiro</h2>
  <table>
    <thead><tr><th>Botão de Menu</th><th>Como Usar na Missão Teoria Musical</th></tr></thead>
    <tbody>
      <tr><td><span class="btn btn-pink">M2</span> <em>(tela inicial)</em></td><td><strong>Teclado (Seletor de Notas):</strong> Aperte <span class="btn btn-pink">M2</span> de novo para alternar <strong>1. Cromático</strong> (todas as notas) → <strong>2. Diatônico</strong> (só notas na escala) → <strong>3. Magic Tone</strong> (triângulos de acordes). Setas <span class="btn">▲</span> / <span class="btn">▼</span> pulam oitavas.</td></tr>
      <tr><td><span class="btn btn-pink">M1</span> <strong>duas vezes</strong></td><td><strong>Seletor de Escalas:</strong> Escolha Maior/Menor/Blues nas fileiras verdes de baixo, ligue/desligue notas nas fileiras azuis do meio e toque em <strong>(Fil. 4, Col 8)</strong> para ouvir a escala automaticamente!</td></tr>
    </tbody>
  </table>

  <h2>Mapa Curricular das 8 Fases</h2>
  <table>
    <thead><tr><th>Fase</th><th>Conceito de Teoria Musical</th><th>Superpoder do Griode Usado</th></tr></thead>
    <tbody>
      <tr><td><strong>1</strong></td><td>Altura, Semitom (Meio-Tom) &amp; Tom Inteiro</td><td><code>M2</code> Cromático — só Fileira 1 (Tubarão vs. Sapo!)</td></tr>
      <tr><td><strong>2</strong></td><td>7 Notas (Dó–Si), Tônica (Nota Casa) &amp; Oitavas</td><td><code>M2</code> Cromático — Escadinha diagonal vermelha</td></tr>
      <tr><td><strong>3</strong></td><td>Pulso, Tempo (BPM), Compassos de 4, Figuras &amp; Pausas</td><td><code>M2</code> — Jogo rítmico em 1 só Pad Vermelho <code>(1,1)</code></td></tr>
      <tr><td><strong>4</strong></td><td>Fórmula da Escala Maior (T–T–ST–T–T–T–ST) &amp; Pentatônica</td><td><code>M1×2</code> Seletor de Escalas — Fil. 4–5 + <code>▶!</code></td></tr>
      <tr><td><strong>5</strong></td><td>Clima Maior vs. Menor Natural (A 3ª Mágica)</td><td><code>M2</code> Diatônico + troca instantânea em <code>M1×2</code></td></tr>
      <tr><td><strong>6</strong></td><td>Intervalos (4ª, 5ª, Oitava) &amp; Tensão / Resolução</td><td><code>M2</code> Saltos Cromáticos + Pergunta/Resposta Diatônica</td></tr>
      <tr><td><strong>7</strong></td><td>Harmonia, Acordes &amp; Tríades — Maior vs. Menor</td><td><code>M2</code> Magic Tone — Triângulos Sol <code>L</code> vs. Lua <code>7</code></td></tr>
      <tr><td><strong>8</strong></td><td>Progressões de 4 Acordes (<code>I–V–vi–IV</code>) &amp; Forma (<code>A/B</code>)</td><td><code>M2</code> Magic Tone — Faixa Fil. 3–4, Cols 4–7!</td></tr>
    </tbody>
  </table>
</section>

<!-- FASE 1 -->
<section class="page-break">
  <div class="level-banner" style="background:linear-gradient(120deg, #be185d, #ec4899);">
    <div>
      <div class="kicker">Fase 01 · Altura &amp; Passos</div>
      <h1>Grave, Agudo &amp; A Escada de 12 Degraus</h1>
      <p class="meta">Altura · Semitom (Meio-Tom) · Tom Inteiro</p>
    </div>
    <div class="time-pill">10 MIN</div>
  </div>
  <div class="setup-strip"><strong>Preparo:</strong> Padrão ao ligar! Menu <span class="btn btn-pink">M2</span> Cromático · Piano · <strong>Fique SÓ na Fileira 1 (de baixo)!</strong></div>

  <h2>1. Toque &amp; Ouça (2 min)</h2>
  <ul>
    <li>Deslize para a direita na Fileira 1 do vermelho <code>(1,1)</code> até <code>(1,8)</code>: para a <strong>direita</strong> fica mais agudo (fino); para a <strong>esquerda</strong> fica mais grave (grosso)!</li>
    <li>Alterne dois pads <strong>coladinhos</strong> <code>(1,1)</code> e <code>(1,2)</code> — <em>tan-nãn… tan-nãn…</em> Parece o tema do <strong>Tubarão</strong>!</li>
    <li>Agora pule 1 pad no meio: aperte <code>(1,1)</code> e depois <code>(1,3)</code> — um <strong>Pulo de Sapo</strong> bem alegre!</li>
  </ul>

  <div class="svg-single">{svg_level1_steps("pt")}</div>

  <div class="secret-box">
    <div class="secret-title">2. Os Nomes Secretos da Teoria Musical (1 min)</div>
    <ul style="margin-bottom:0;">
      <li><strong>Altura:</strong> O quão grave ou agudo um som musical é.</li>
      <li><strong>Semitom (Meio-Tom):</strong> O menor passinho possível — <strong>+1 pad à direita</strong> (Passo do Tubarão!).</li>
      <li><strong>Tom Inteiro:</strong> 2 semitons — <strong>+2 pads à direita</strong>, pulando 1 pad no meio (Pulo de Sapo!).</li>
    </ul>
  </div>

  <div class="game-row">
    <div class="game-box">
      <div class="game-title">3. Minijogo: "Tubarão ou Sapo?" (4 min)</div>
      Esconda os pads (ou feche os olhos!). O adulto toca 2 pads colados (Semitom) ou pula 1 pad (Tom). A criança grita <strong>"TUBARÃO!"</strong> ou <strong>"SAPO!"</strong> 5 pontos vence!
    </div>
    <div class="boss-box">
      <div class="boss-title">4. Desafio do Chefão — Troca! (3 min)</div>
      A criança esconde as mãos e toca 5 pulos de Tubarão ou Sapo para <em>você</em> adivinhar! Erre 1 de propósito para ela adorar te corrigir!
    </div>
  </div>
</section>

<!-- FASE 2 -->
<section class="page-break">
  <div class="level-banner" style="background:linear-gradient(120deg, #b91c1c, #ef4444);">
    <div>
      <div class="kicker">Fase 02 · Nomes das Notas &amp; Oitavas</div>
      <h1>A Nota Casa &amp; A Gêmea Mágica</h1>
      <p class="meta">7 Notas (Dó–Si / C–B) · Tônica (Nota Casa) · Oitavas</p>
    </div>
    <div class="time-pill">10 MIN</div>
  </div>
  <div class="setup-strip"><strong>Preparo:</strong> Menu <span class="btn btn-pink">M2</span> Cromático · Procure os <strong>pads Vermelhos</strong>!</div>

  <h2>1. Toque &amp; Ouça (2 min)</h2>
  <ul>
    <li>Aperte o vermelho inferior esquerdo <code>(1,1)</code> e o vermelho diagonal <code>(3,3)</code> <strong>ao mesmo tempo</strong>! Um é mais grave e outro mais agudo, mas eles se misturam perfeitamente como <strong>irmãos gêmeos</strong>!</li>
    <li>Aperte <span class="btn">▲</span> e <span class="btn">▼</span> no topo — é um elevador subindo ou descendo o teclado inteiro de andar!</li>
  </ul>

  <div class="svg-single">{svg_level2_octaves("pt")}</div>

  <div class="secret-box">
    <div class="secret-title">2. Os Nomes Secretos da Teoria Musical (1 min)</div>
    <ul style="margin-bottom:0;">
      <li><strong>As 7 Notas:</strong> <code>Dó – Ré – Mi – Fá – Sol – Lá – Si</code> (em cifras: <code>C – D – E – F – G – A – B</code>), mais 5 notas escuras = <strong>12 notas ao todo</strong>, e a escada recomeça!</li>
      <li><strong>Tônica (Nota Casa):</strong> Todo pad vermelho (<code>Dó/C</code>) é a "base" da nossa música.</li>
      <li><strong>Oitava:</strong> Distância até a gêmea aguda/grave (+12 semitons) — sempre <strong>2 fileiras CIMA + 2 colunas DIREITA</strong>!</li>
    </ul>
  </div>

  <div class="game-row">
    <div class="game-box">
      <div class="game-title">3. Minijogo: "Caça às Gêmeas" (4 min)</div>
      O adulto toca qualquer pad aceso na Fileira 1 ou 2. A criança usa a regra secreta <strong>"2 pra cima, 2 pra direita!"</strong> para achar a gêmea aguda e tocar juntas!
    </div>
    <div class="boss-box">
      <div class="boss-title">4. Chefão — Gêmeas ou Estranhas? (3 min)</div>
      Olhos fechados! O adulto toca uma <strong>Oitava</strong> (ex.: <code>(1,1)+(3,3)</code>) ou vizinhas que brigam (<code>(1,1)+(1,2)</code>). A criança grita <strong>"GÊMEAS!"</strong> ou <strong>"ESTRANHAS!"</strong>
    </div>
  </div>
</section>

<!-- FASE 3 -->
<section class="page-break">
  <div class="level-banner" style="background:linear-gradient(120deg, #b45309, #f59e0b);">
    <div>
      <div class="kicker">Fase 03 · Pulso &amp; Ritmo</div>
      <h1>O Coração da Música</h1>
      <p class="meta">Pulso / Batida · Andamento (BPM) · Compassos de 4 · Figuras &amp; Pausas</p>
    </div>
    <div class="time-pill">10 MIN</div>
  </div>
  <div class="setup-strip"><strong>Preparo:</strong> Menu <span class="btn btn-pink">M2</span> · Use <strong>APENAS o Pad Vermelho (1,1)</strong>! <em>(Espiadinha opcional em <span class="btn btn-pink">M4</span> × 3 p/ BPM)</em></div>

  <h2>1. Toque &amp; Ouça (2 min)</h2>
  <p>Conte firme <strong>1 – 2 – 3 – 4 | 1 – 2 – 3 – 4</strong> batendo SÓ no pad vermelho <code>(1,1)</code> (bata o tempo <strong>1</strong> mais forte!). Agora teste estes 4 passos rítmicos sem perder o pulso:</p>

  <div class="rhythm-grid">
    <div class="r-card"><span class="r-sym">ANDA</span><strong>Semínima</strong><br/>1 tempo · 1 toque por número (<code>1, 2, 3, 4</code>)</div>
    <div class="r-card"><span class="r-sym">GIGANTE</span><strong>Mínima</strong><br/>2 tempos · segure longo (<code>1–2, 3–4</code>)</div>
    <div class="r-card"><span class="r-sym">CORRE</span><strong>Colcheias</strong><br/>2 toques rápidos dentro de 1 tempo!</div>
    <div class="r-card"><span class="r-sym">ESTÁTUA!</span><strong>Pausa</strong><br/>1 tempo de SILÊNCIO (mão no ar: <em>"psiu!"</em>)</div>
  </div>

  <div class="svg-single">{svg_level3_onepad("pt")}</div>

  <div class="secret-box">
    <div class="secret-title">2. Os Nomes Secretos da Teoria Musical (1 min)</div>
    <ul style="margin-bottom:0;">
      <li><strong>Pulso / Batida:</strong> O relógio invisível e constante que bate por baixo de toda música.</li>
      <li><strong>Andamento (BPM):</strong> Velocidade do pulso (espie <code>M4 × 3</code>: <code>70</code> = tartaruga 🐢, <code>120</code> = pop, <code>160</code> = foguete 🚀 — e volte logo para <code>M2</code>!).</li>
      <li><strong>Compasso &amp; Pausa:</strong> Agrupar batidas de 4 em 4 (<code>1–2–3–4</code>) — e o silêncio planejado (<strong>Pausa</strong>) também é música!</li>
    </ul>
  </div>

  <div class="game-row">
    <div class="game-box">
      <div class="game-title">3. Minijogo: "Código Secreto" (4 min)</div>
      O adulto bate um código de 4 tempos em <code>(1,1)</code> (ex.: <code>Anda – Anda – Corre-Corre – Estátua!</code>). A criança repete! Coloque uma <strong>Estátua</strong> no tempo 3 para dar risada.
    </div>
    <div class="boss-box">
      <div class="boss-title">4. Chefão — Baterista de 1 Pad! (3 min)</div>
      A criança inventa um código de 4 tempos com pelo menos <strong>um Passo Gigante</strong> e <strong>uma Estátua</strong>, repete 3 vezes no ritmo e ensina para você!
    </div>
  </div>
</section>

<!-- FASE 4 -->
<section class="page-break">
  <div class="level-banner" style="background:linear-gradient(120deg, #15803d, #22c55e);">
    <div>
      <div class="kicker">Fase 04 · Escalas</div>
      <h1>A Receita Secreta das Escalas</h1>
      <p class="meta">Escalas · Fórmula Maior (T–T–ST–T–T–T–ST) · Escala Pentatônica</p>
    </div>
    <div class="time-pill">10 MIN</div>
  </div>
  <div class="setup-strip"><strong>Preparo:</strong> Aperte <span class="btn btn-pink">M1</span> <strong>DUAS VEZES</strong> para abrir o <strong>Seletor de Escalas</strong>!</div>

  <h2>1. Toque &amp; Ouça (2 min)</h2>
  <p>Olhe para as <strong>Fileiras 4 e 5</strong> — um mini piano mostrando as 7 notas rosas do nosso time Maior! Aperte o botão verde <strong><code>▶!</code> em (Fil. 4, Col 8)</strong> e ouça o Griode tocar a escada inteira de <code>1</code> até <code>8</code>!</p>

  <div class="recipe-strip">
    <span class="r-pill" style="background:#22c55e;">T (Sapo)</span>
    <span class="r-pill" style="background:#22c55e;">T (Sapo)</span>
    <span class="r-pill" style="background:#ec4899;">ST (Tubarão)</span>
    <span class="r-pill" style="background:#22c55e;">T (Sapo)</span>
    <span class="r-pill" style="background:#22c55e;">T (Sapo)</span>
    <span class="r-pill" style="background:#22c55e;">T (Sapo)</span>
    <span class="r-pill" style="background:#ec4899;">ST (Tubarão)</span>
  </div>

  <div class="svg-single">{svg_level4_scale_builder("pt")}</div>

  <div class="secret-box">
    <div class="secret-title">2. Os Nomes Secretos da Teoria Musical (1 min)</div>
    <ul style="margin-bottom:0;">
      <li><strong>Escala:</strong> Um "time" escolhido de notas (geralmente 7 entre 12) que combinam perfeitamente juntas.</li>
      <li><strong>Receita da Escala Maior:</strong> <code>T – T – ST – T – T – T – ST</code> — repare nas Fileiras 4–5 que entre <code>3→4</code> e <code>7→8</code> não existe nota escura no meio (os dois Passos do Tubarão!).</li>
    </ul>
  </div>

  <div class="game-row">
    <div class="game-box">
      <div class="game-title">3. Minijogo: "Quebre e Conserte!" (4 min)</div>
      A criança vira de costas. O adulto muda 1 nota errada nas Fileiras 4–5 e aperta <code>▶!</code> em <code>(4,8)</code>. A criança ouve o som esquisito, conserta a Fileira 4 e toca <code>▶!</code>!
    </div>
    <div class="boss-box">
      <div class="boss-title">4. Chefão — Escala Super-Herói! (3 min)</div>
      Na Fileira 4, <strong>DESLIGUE</strong> as notas <strong>4</strong> e <strong>7</strong> (deixando <code>1–2–3–5–6</code>) e aperte <code>▶!</code>. Nome secreto: <strong>Pentatônica Maior</strong> (<em>penta</em> = 5!) — usada em milhares de hits!
    </div>
  </div>
</section>

<!-- FASE 5 -->
<section class="page-break">
  <div class="level-banner" style="background:linear-gradient(120deg, #0369a1, #0ea5e9);">
    <div>
      <div class="kicker">Fase 05 · Maior vs. Menor</div>
      <h1>Alegre vs. Triste — Climas da Música!</h1>
      <p class="meta">Escala Maior · Escala Menor Natural · A 3ª Mágica</p>
    </div>
    <div class="time-pill">10 MIN</div>
  </div>
  <div class="setup-strip"><strong>Preparo:</strong> Menu <span class="btn btn-pink">M2</span> — aperte <span class="btn btn-pink">M2</span> <strong>1 VEZ</strong> até TODOS os 64 pads acenderem (<strong>Modo Diatônico</strong>)!</div>

  <h2>1. Toque &amp; Ouça (2 min)</h2>
  <ul>
    <li>No <strong>Modo Diatônico</strong>, confira que está em Maior (<code>M1×2</code> → Fil. 2 Col 1). Na Fileira 1, toque <strong><code>Col 1 → Col 2 → Col 3 → Col 1</code></strong> (<code>1–2–3–1</code>). Som ensolarado!</li>
    <li>Agora abra <code>M1×2</code> e aperte <strong>Fil. 2, Col 6 (Menor Natural)</strong>. Volte para <code>M2</code> e toque os <strong>EXATOS MESMOS 3 PADS</strong> (<code>1–2–3–1</code>)! Mesmos dedos — emoção totalmente diferente!</li>
  </ul>

  <div class="svg-single">{svg_level5_moods("pt")}</div>

  <div class="secret-box">
    <div class="secret-title">2. Os Nomes Secretos da Teoria Musical (1 min)</div>
    <ul style="margin-bottom:0;">
      <li><strong>Escala Maior (Fil. 2, Col 1):</strong> Clima alegre, brilhante, ensolarado!</li>
      <li><strong>Escala Menor Natural (Fil. 2, Col 6):</strong> Clima sério, dramático, emocionante ou misterioso!</li>
      <li><strong>A 3ª Mágica:</strong> Abaixar a nota <strong>3</strong> em apenas <strong>1 Semitom</strong> transforma alegre em triste/sério!</li>
    </ul>
  </div>

  <div class="game-row">
    <div class="game-box">
      <div class="game-title">3. Minijogo: "Diretor de Cinema!" (4 min)</div>
      A criança fecha os olhos enquanto você escolhe <strong>Maior</strong> (F2 C1 = Desenho), <strong>Menor</strong> (F2 C6 = Herói/Tempestade) ou <strong>Blues</strong> (F1 C6 = Detetive) em <code>M1×2</code> e volta ao <code>M2</code> Diatônico. Ela toca 5s e adivinha!
    </div>
    <div class="boss-box">
      <div class="boss-title">4. Chefão — 1 Melodia, 2 Filmes! (3 min)</div>
      A criança cria uma melodia de 5 notas na Fileira 1 em <strong>Maior</strong> e depois ela mesma muda para <strong>Menor</strong> (<code>M1×2</code> → F2 C6 → <code>M2</code>) para virar tema de vilão!
    </div>
  </div>
</section>

<!-- FASE 6 -->
<section class="page-break">
  <div class="level-banner" style="background:linear-gradient(120deg, #0f766e, #14b8a6);">
    <div>
      <div class="kicker">Fase 06 · Intervalos &amp; Melodia</div>
      <h1>Saltos Musicais &amp; Contando Histórias</h1>
      <p class="meta">Passos vs. Saltos · 4ª, 5ª &amp; Oitava · Pergunta (?) &amp; Resposta (.)</p>
    </div>
    <div class="time-pill">10 MIN</div>
  </div>
  <div class="setup-strip"><strong>Preparo:</strong> Comece em <span class="btn btn-pink">M2</span> <strong>Cromático</strong> (Dó Maior), depois aperte <span class="btn btn-pink">M2</span> 1× para <strong>Diatônico</strong>!</div>

  <h2>1. Toque &amp; Ouça (2 min)</h2>
  <ul>
    <li>No <strong>Modo Cromático</strong>, saia do Vermelho <code>(1,1)</code> e teste 3 saltos famosos: <strong><code>(2,1)</code> = 4ª</strong> (<em>Lá Vem a Noiva!</em>), <strong><code>(2,3)</code> = 5ª</strong> (<em>Star Wars!</em> 🚀) e <strong><code>(3,3)</code> = Oitava</strong> (<em>Gêmeas!</em>).</li>
    <li>Mude para <strong>Diatônico</strong> (<code>M2</code> 1×): suba <code>Col 1 → 2 → 3 → 4 → 5 → 6 → 7</code> e <strong>PARE na Col 7</strong>! Espere 3 segundos — dá agonia! Agora aperte o Vermelho <code>Col 8</code> — alívio imediato!</li>
  </ul>

  <div class="svg-single">{svg_level6_intervals("pt")}</div>

  <div class="secret-box">
    <div class="secret-title">2. Os Nomes Secretos da Teoria Musical (1 min)</div>
    <ul style="margin-bottom:0;">
      <li><strong>Intervalo:</strong> A distância de salto entre duas notas (<strong>Passo</strong> vizinho vs. <strong>Salto</strong> grande).</li>
      <li><strong>Tensão &amp; Resolução:</strong> Parar num pad branco/cinza soa como <strong>Pergunta (?)</strong>; voltar para o <strong>Pad Vermelho (Tônica)</strong> soa como a <strong>Resposta (.)</strong>!</li>
    </ul>
  </div>

  <div class="game-row">
    <div class="game-box">
      <div class="game-title">3. Minijogo: "Pingue-Pongue Melódico" (4 min)</div>
      Em <code>M2</code> Diatônico: o adulto toca uma <strong>Pergunta</strong> de 4 notas terminando num <em>pad branco</em>. A criança responde com 4 notas pousando num <strong>Pad Vermelho (Casa)</strong>! Façam 6 rodadas!
    </div>
    <div class="boss-box">
      <div class="boss-title">4. Chefão — Star Wars ou Noiva? (3 min)</div>
      Em <code>M2</code> Cromático, olhos fechados! O adulto toca <strong>4ª</strong>, <strong>5ª</strong> ou <strong>Oitava</strong> saindo de <code>(1,1)</code>. A criança grita <strong>"NOIVA!"</strong>, <strong>"STAR WARS!"</strong> ou <strong>"GÊMEAS!"</strong>
    </div>
  </div>
</section>

<!-- FASE 7 -->
<section class="page-break">
  <div class="level-banner" style="background:linear-gradient(120deg, #6b21a8, #a855f7);">
    <div>
      <div class="kicker">Fase 07 · Harmonia &amp; Acordes</div>
      <h1>Triângulos Mágicos — Montando Acordes!</h1>
      <p class="meta">Harmonia · Tríades (1 + 3 + 5) · Acorde Maior (Sol) vs. Menor (Lua)</p>
    </div>
    <div class="time-pill">10 MIN</div>
  </div>
  <div class="setup-strip"><strong>Preparo:</strong> Dó Maior · Aperte <span class="btn btn-pink">M2</span> <strong>DUAS VEZES</strong> a partir do Cromático (<strong>Modo Magic Tone</strong>)!</div>

  <h2>1. Toque &amp; Ouça (2 min)</h2>
  <ul>
    <li>Aperte os 3 pads <strong>amarelos em "L"</strong> juntos: <code>(3,5) + (4,5) + (3,6)</code> (<code>Dó–Mi–Sol</code>) → <strong>ACORDE MAIOR ENSOLARADO! ☀️</strong></li>
    <li>Agora aperte os 3 pads <strong>azuis em "7"</strong> juntos: <code>(2,1) + (1,2) + (2,2)</code> (<code>Mi–Sol–Si</code>) → <strong>ACORDE MENOR MISTERIOSO! 🌙</strong></li>
    <li><em>Dica para mãos pequenas:</em> Usem <strong>as duas mãos</strong> — indicador esquerdo num pad e a mão direita nos outros dois!</li>
  </ul>

  <div class="svg-single">{svg_level7_triangles("pt")}</div>

  <div class="secret-box">
    <div class="secret-title">2. Os Nomes Secretos da Teoria Musical (1 min)</div>
    <ul style="margin-bottom:0;">
      <li><strong>Harmonia &amp; Tríade:</strong> Tocar <strong>3 notas juntas</strong> pulando uma nota da escala a cada passo (<code>1 + 3 + 5</code>).</li>
      <li><strong>Tríade Maior (Triângulo Sol "L"):</strong> Acorde brilhante e alegre — funciona em <em>qualquer</em> quadrado 2×2 no Magic Tone!</li>
      <li><strong>Tríade Menor (Triângulo Lua "7"):</strong> Acorde sério e emotivo — funciona em <em>qualquer</em> quadrado 2×2!</li>
    </ul>
  </div>

  <div class="game-row">
    <div class="game-box">
      <div class="game-title">3. Minijogo: "Sol ou Lua?" (4 min)</div>
      Olhos fechados! O adulto aperta QUALQUER <strong>triângulo L</strong> (Maior) ou <strong>triângulo 7</strong> (Menor) no Magic Tone. A criança grita <strong>"SOL! (Maior)"</strong> ou <strong>"LUA! (Menor)"</strong> — 5 seguidos vence!
    </div>
    <div class="boss-box">
      <div class="boss-title">4. Chefão — Deslize o Desenho! (3 min)</div>
      Congele os dedos no formato <strong>L</strong> e deslize pela grade para achar 3 acordes Maiores diferentes — depois congele no formato <strong>7</strong> e descubra 3 acordes Menores!
    </div>
  </div>
</section>

<!-- FASE 8 -->
<section class="page-break">
  <div class="level-banner" style="background:linear-gradient(120deg, #4338ca, #6366f1);">
    <div>
      <div class="kicker">Fase 08 · Progressões &amp; Composição</div>
      <h1>A Fábrica de Hits de 4 Acordes!</h1>
      <p class="meta">Progressões de Acordes (I – V – vi – IV) · Forma Musical (Parte A / B)</p>
    </div>
    <div class="time-pill">12 MIN</div>
  </div>
  <div class="setup-strip"><strong>Preparo:</strong> Dó Maior · <span class="btn btn-pink">M2</span> <strong>Modo Magic Tone</strong> · Foque nas <strong>Fileiras 3–4, Colunas 4–7</strong>!</div>

  <h2>1. Toque &amp; Ouça (2 min)</h2>
  <p>Os <strong>4 acordes mais famosos do pop e do cinema</strong> moram coladinhos! Toque cada triângulo por <strong>4 batidas firmes</strong> (<code>1–2–3–4</code>):</p>
  <ul style="list-style:none;padding-left:4px;">
    <li><strong>1. I — Dó Maior (<code>L</code>):</strong> <code>(3,5)+(4,5)+(3,6)</code> &nbsp;·&nbsp; <strong>2. V — Sol Maior (<code>L</code>):</strong> <code>(3,6)+(4,6)+(3,7)</code></li>
    <li><strong>3. vi — Lá Menor (<code>7</code>):</strong> <code>(4,4)+(3,5)+(4,5)</code> &nbsp;·&nbsp; <strong>4. IV — Fá Maior (<code>L</code>):</strong> <code>(3,4)+(4,4)+(3,5)</code></li>
  </ul>

  <div class="svg-single">{svg_level8_four_chords("pt")}</div>

  <div class="secret-box">
    <div class="secret-title">2. Os Nomes Secretos da Teoria Musical (1 min)</div>
    <ul style="margin-bottom:0;">
      <li><strong>Progressão de Acordes:</strong> Sequência repetida de acordes contando uma história (<strong>MAIÚSCULAS</strong> = Maior Sol <code>I, IV, V</code> · <strong>minúsculas</strong> = Menor Lua <code>vi</code>).</li>
      <li><strong>Forma Musical (A e B):</strong> Alternar um <strong>Verso (Parte A)</strong> (ex.: <code>C–G–Am–F</code>) com um <strong>Refrão (Parte B)</strong> (ex.: <code>Am–F–C–G</code>)!</li>
    </ul>
  </div>

  <div class="game-row">
    <div class="game-box">
      <div class="game-title">3. Minijogo: "Embaralhe os 4 Acordes!" (4 min)</div>
      Misture a ordem de <code>C</code>, <code>G</code>, <code>Am</code> e <code>F</code> (teste <code>F–C–G–Am</code> ou <code>Am–F–C–G</code>!) tocando 4 tempos em cada. Qual ordem parece heroica? Qual parece sonhadora?
    </div>
    <div class="boss-box">
      <div class="boss-title">4. Chefão Final — Componha seu Hit! (3 min)</div>
      Toque sua ordem da Parte <strong>A</strong> duas vezes, mude para a Parte <strong>B</strong> duas vezes e termine num grande acorde de <strong>Dó Maior (I)</strong>! Você compôs uma música de verdade! 🎉
    </div>
  </div>
</section>

<!-- PASSAPORTE & GUIA DE SOBREVIVÊNCIA -->
<section class="page-break">
  <h1 class="guide-title">Passaporte do Explorador de Teoria Musical</h1>
  <p class="guide-sub">Marque cada caixinha assim que vencer o Desafio do Chefão de cada fase!</p>

  <div class="passport-grid">
    <div class="p-stamp"><div class="p-check"></div><div class="p-text"><strong>Fase 1: Escada de 12 Degraus</strong>Altura, Semitom &amp; Tom Inteiro</div></div>
    <div class="p-stamp"><div class="p-check"></div><div class="p-text"><strong>Fase 2: A Gêmea Mágica</strong>Nomes das Notas, Tônica &amp; Oitavas</div></div>
    <div class="p-stamp"><div class="p-check"></div><div class="p-text"><strong>Fase 3: Coração da Música</strong>Pulso, Tempo, Compassos &amp; Pausas</div></div>
    <div class="p-stamp"><div class="p-check"></div><div class="p-text"><strong>Fase 4: Receita de Escalas</strong>Escala Maior &amp; Pentatônica</div></div>
    <div class="p-stamp"><div class="p-check"></div><div class="p-text"><strong>Fase 5: Alegre vs. Triste</strong>Climas Maior vs. Menor</div></div>
    <div class="p-stamp"><div class="p-check"></div><div class="p-text"><strong>Fase 6: Saltos &amp; Histórias</strong>Intervalos, Pergunta &amp; Resposta</div></div>
    <div class="p-stamp"><div class="p-check"></div><div class="p-text"><strong>Fase 7: Triângulos Mágicos</strong>Tríades Maiores &amp; Menores</div></div>
    <div class="p-stamp"><div class="p-check"></div><div class="p-text"><strong>Fase 8: Hits de 4 Acordes</strong>Progressões &amp; Forma Musical</div></div>
  </div>

  <div class="cert-banner">
    <h3>Certificado de Explorador de Teoria Musical</h3>
    <div>Concedido a <span class="cert-line"></span> Data <span class="cert-line" style="width:110px;"></span></div>
  </div>

  <h2 style="margin-top:16px;">Guia de Sobrevivência para Adultos: Quando o Foco Escapa</h2>
  <table>
    <thead><tr><th>O Que Acontece</th><th>Truque de Reset em 30 Segundos</th></tr></thead>
    <tbody>
      <tr><td><strong>"Muita explicação / tá chato!"</strong></td><td>Pare no meio da frase! Pule direto para um <strong>Quiz de Ouvido de Olhos Fechados</strong> de 60 segundos (<em>Tubarão/Sapo</em>, <em>Gêmeas/Estranhas</em> ou <em>Sol/Lua</em>).</td></tr>
      <tr><td><strong>Apertando tudo sem parar</strong></td><td>Vire o <strong>Jogo da Estátua</strong>: <em>"Toque maluco enquanto minha mão estiver PRA CIMA — ESTÁTUA em silêncio quando eu baixar a mão!"</em> (Treino instantâneo de pausa!)</td></tr>
      <tr><td><strong>Implorando pela Loja (<code>M3</code>)</strong></td><td>Faça um combinado: <em>"Vença 3 rodadas deste jogo e ganhe 2 minutos em <code>M3</code> para escolher o som do Chefão!"</em></td></tr>
      <tr><td><strong>Dificuldade com 3 dedos</strong></td><td>Use <strong>as duas mãos</strong>! Indicador esquerdo num pad do triângulo + mão direita nos outros dois — zero ginástica!</td></tr>
      <tr><td><strong>A energia acabou</strong></td><td><strong>Pare na hora e comemore!</strong> Marque o Passaporte. 8 minutos felizes valem mais que 25 minutos entediados!</td></tr>
    </tbody>
  </table>
</section>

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
        en_html = tmp_dir / "theory_kids_en.html"
        pt_html = tmp_dir / "theory_kids_ptbr.html"

        en_html.write_text(build_en_html(), encoding="utf-8")
        pt_html.write_text(build_ptbr_html(), encoding="utf-8")

        en_pdf = OUT_DIR / "Griode-Music-Theory-for-Kids.pdf"
        pt_pdf = OUT_DIR / "Griode-Teoria-Musical-para-Criancas.pdf"

        print("Rendering Griode-Music-Theory-for-Kids.pdf...")
        render_pdf(en_html, en_pdf, tmp_dir / "prof-en")
        print("Rendering Griode-Teoria-Musical-para-Criancas.pdf...")
        render_pdf(pt_html, pt_pdf, tmp_dir / "prof-pt")
        print("Done!")


if __name__ == "__main__":
    main()
