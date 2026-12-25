#!/usr/bin/env python3
"""
Gera duas versões ilustradas em PDF do Griode em Português do Brasil,
pensadas especialmente para crianças de ~10 anos sem familiaridade com teoria musical:

  - pdf/Griode-Guia-Infantil.pdf    (Livreto ilustrado A4 retrato em 8 Missões)
  - pdf/Griode-Poster-Infantil.pdf  (Pôster visual de mesa em 2 folhas A4 paisagem)

Requer: chromium
"""

import html
import os
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "pdf"

# Paleta RGB do Griode ajustada para alto contraste em tela e impressão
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
    ("#ef4444", "1", "Vermelho"),
    ("#f59e0b", "2", "Laranja"),
    ("#facc15", "3", "Amarelo"),
    ("#22c55e", "4", "Verde"),
    ("#0ea5e9", "5", "Azul Claro"),
    ("#3b82f6", "6", "Azul"),
    ("#a855f7", "7", "Roxo"),
    ("#d946ef", "8", "Magenta"),
    ("#991b1b", "9", "Verm. Esc."),
    ("#92400e", "10", "Lar. Esc."),
    ("#a16207", "11", "Amar. Esc."),
    ("#166534", "12", "Verd. Esc."),
    ("#075985", "13", "Az.Cl. Esc."),
    ("#1e40af", "14", "Azul Esc."),
    ("#6b21a8", "15", "Roxo Esc."),
    ("#86198f", "16", "Mag. Esc."),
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
# SVGs do Launchpad em Português para Crianças!
# ---------------------------------------------------------------------------

def svg_cover_art() -> str:
    """Desenho colorido e alegre no Launchpad (coração musical + arco-íris)."""
    pads = {}
    # Fundo suave de estrelas coloridas nos cantos + coração rosa/arco-íris no centro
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
    # Brilhos nos cantinhos
    for pos, col in [((8, 1), "YELLOW_HI"), ((8, 8), "CYAN_SKY"), ((1, 1), "GREEN_HI"), ((1, 8), "MAGENTA_HI")]:
        pads[pos] = (col, "★")
    top = [
        ("RED_HI", "▲"), ("AMBER_HI", "▼"), ("GREEN_HI", "◀"), ("SKY_HI", "▶"),
        ("ROSE", "M1"), ("PINK_HI", "M2"), ("ROSE", "M3"), ("ROSE", "M4"),
    ]
    return render_launchpad_svg("", "", pads=pads, top_buttons=top, width=295)


def svg_piano_completo(compact=False, width=285):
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
        ("RED_HI", "Fino"), ("RED_HI", "Grs"), ("RED_HI", "◀"), ("RED_HI", "▶"),
        ("ROSE", "M1"), ("PINK_HI", "M2"), ("ROSE", "M3"), ("ROSE", "M4"),
    ]
    return render_launchpad_svg(
        "Modo 1: Piano Completo",
        "★ = Nota Casa · Cinza = Combinam · Rosa = Você tocando!",
        pads=pads, top_buttons=top, compact=compact, width=width,
    )


def svg_modo_magico(compact=False, width=285):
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
        ("GREEN_HI", "Fino"), ("GREEN_HI", "Grs"), ("GREEN_HI", "◀"), ("GREEN_HI", "▶"),
        ("ROSE", "M1"), ("PINK_HI", "M2"), ("ROSE", "M3"), ("ROSE", "M4"),
    ]
    return render_launchpad_svg(
        "Modo 2: Mágico Sem Errar! (aperte M2)",
        "ZERO botões apagados — todos os quadradinhos combinam!",
        pads=pads, top_buttons=top, compact=compact, width=width,
    )


def svg_climas(compact=False, width=420):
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
    modes = ["Aleg", "Jazz", "Mist", "Esp", "Rock", "Sér", "Somb"]
    for i, m in enumerate(modes, 1):
        pads[(2, i)] = ("PINK_HI" if i == 1 else "GREEN", m)
    extras = ["Dram", "Des", "Mag", "Folk", "Egit", "Blu"]
    for i, e in enumerate(extras, 1):
        pads[(1, i)] = ("GREEN", e)
    top = [
        ("OFF", "▲"), ("OFF", "▼"), ("OFF", "◀"), ("OFF", "▶"),
        ("PINK_HI", "M1"), ("ROSE", "M2"), ("ROSE", "M3"), ("ROSE", "M4"),
    ]
    notes = {
        8: "Altura da música (grave/agudo)",
        7: "Escolha a nota casa (1 a 7)",
        5: "Ligar / desligar notas extras",
        4: "Notas acesas · Col 8 = Ouvir!",
        2: "Climas 1: Alegre até Sombrio",
        1: "Climas 2: Deserto, Egito, Blues!",
    }
    return render_launchpad_svg(
        "Escolher o Clima da Música (M1 duas vezes)",
        "Toque num botão verde lá embaixo e aperte ▶! (Fileira 4, Col 8) para ouvir!",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
    )


def svg_loja_instrumentos(compact=False, width=425):
    pads = {}
    for i, lbl in enumerate(["Som1", "Som2", "Bat1", "Bat2"], 1):
        pads[(8, i)] = ("PINK_HI" if i == 1 else "ROSE", lbl)
    fam7 = ["Pno", "Xil", "Org", "Gtr", "Bxo", "Vln", "Cor", "Trm"]
    fam6 = ["Sax", "Flt", "Sin", "Esp", "Sci", "Mnd", "Prc", "FX!"]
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
        ("RED_HI", "Ant"), ("RED_HI", "Prx"), ("OFF", "Cor-"), ("AMBER_HI", "Cor+"),
        ("ROSE", "M1"), ("ROSE", "M2"), ("PINK_HI", "M3"), ("ROSE", "M4"),
    ]
    notes = {
        8: "Instrumentos ou Baterias!",
        7: "Famílias 1–8 (Piano a Metais)",
        6: "Famílias 9–16 (Sax a Efeitos!)",
        5: "Qual som da família (1 a 8)",
        4: "Variações do som (se houver)",
        2: "Mini-teclado para TESTAR!",
    }
    return render_launchpad_svg(
        "Loja de Instrumentos (Menu M3)",
        "Use ◀ / ▶ lá em cima para trocar a COR (outro músico da sua banda!)",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
    )


def svg_bateria(compact=False, width=380, bottom_half_only=False):
    grid_labels = [
        ["Pr1", "Pr2", "Spl", "Chn", "Sin", "Rd2", "Rd1", ""],
        ["Tm1", "Tm2", "Tm3", "Tm4", "Sur", "Sr2", "", "ChA"],
        ["CxE", "Cxa", "Aro", "", "Plm", "Pnd", "", "ChF"],
        ["Bum", "Bm2", "", "", "Clv", "Vac", "", "ChP"],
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
        4: "Pratos (TSSH!)",
        3: "Tambores + Chimbal Aberto",
        2: "Caixa (PÁ!), Palma + Chimbal",
        1: "Bumbo (TUM!) + Sino de Vaca",
    }
    return render_launchpad_svg(
        "Bateria (4 fileiras de baixo)" if bottom_half_only else "Kit de Bateria Automático (Menu M2)",
        "Aparece sozinho ao escolher Bat1/Bat2 na Loja · M2 muda para 4×4",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
        rows=[4, 3, 2, 1] if bottom_half_only else None,
        show_top=not bottom_half_only,
    )


def svg_robo_setup(compact=False, width=420):
    pads = {}
    pads[(8, 1)] = ("PINK_HI", "LIGA")
    for i, lbl in enumerate(["1ª", "Últ", "Sob", "Dsc", "V&V"], 1):
        pads[(6, i)] = ("PINK_HI" if i == 5 else "ROSE", lbl)
    for i, lbl in enumerate(["8va", "Mel", "Ded"], 1):
        pads[(4, i)] = ("PINK_HI" if i == 2 else "ROSE", lbl)
    for i, lbl in enumerate(["1ª", "Últ", "Grv", "Agd", "Prx"], 1):
        pads[(2, i)] = ("PINK_HI" if i == 1 else "ROSE", lbl)
    speeds = ["🐢", "2", "3", "4", "Normal", "6", "7", "🚀"]
    for i, lbl in enumerate(speeds, 1):
        pads[(1, i)] = ("OFF", "Norm" if lbl == "Normal" else lbl)
    top = [
        ("RED_HI", "▲"), ("RED_HI", "▼"), ("RED_HI", "◀"), ("RED_HI", "▶"),
        ("ROSE", "M1"), ("ROSE", "M2"), ("PINK_HI", "M3"), ("ROSE", "M4"),
    ]
    notes = {
        8: "LIGAR / DESLIGAR o Robô!",
        6: "Ordem: Sobe, Desce, Vai-e-Volta",
        4: "Poder: 8va / Criador de Melodias",
        2: "Nota inicial (para Melodias)",
        1: "Velocidade (apagado! 🐢 → 🚀)",
    }
    return render_launchpad_svg(
        "Robô do Ritmo — Tela de Ligar (M3 × 2 → ▲)",
        "Acenda o botão LIGA lá no canto superior esquerdo!",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
    )


def svg_robo_passos(compact=False, width=320, show_notes=True):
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
        ("RED_HI", "Liga"), ("RED_HI", "Melo"), ("RED_HI", "◀"), ("RED_HI", "▶"),
        ("ROSE", "M1"), ("ROSE", "M2"), ("PINK_HI", "M3"), ("ROSE", "M4"),
    ]
    notes = {
        7: "Força do som (baixo/forte)",
        3: "Tamanho da nota (curta/longa)",
        1: "Quantos passos tem o ritmo!",
    } if show_notes else None
    return render_launchpad_svg(
        "Robô: Força & Passos" if not show_notes else "Robô do Ritmo — Força & Passos (Tela do Meio)",
        "Fileira 1 muda tamanho do ritmo!" if not show_notes else "Toque na fileira 1 para mudar quantos passos o ritmo tem!",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
    )


def svg_robo_melodia(compact=False, width=320, show_notes=True):
    pads = {
        (1, 1): ("PINK_HI", "1"),
        (3, 2): ("GREEN_HI", "3"),
        (5, 3): ("GREEN_HI", "5"),
        (3, 4): ("GREEN_HI", "3"),
    }
    top = [
        ("RED_HI", "Pass"), ("RED_HI", "▼"), ("RED_HI", "◀"), ("RED_HI", "▶"),
        ("ROSE", "M1"), ("ROSE", "M2"), ("PINK_HI", "M3"), ("ROSE", "M4"),
    ]
    notes = {
        8: "Bem agudo (fino)",
        5: "Nota alta",
        3: "Nota média",
        1: "Nota casa (base)",
    } if show_notes else None
    return render_launchpad_svg(
        "Robô: Melodia (▼)" if not show_notes else "Robô do Ritmo — Desenhe a Melodia (▼)",
        "Suba ou desça as luzes verdes!" if not show_notes else "Cada coluna é um passo · Coluna vazia = silêncio!",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
    )


def svg_botao_cola(compact=False, width=230):
    pads = {(7, 2): ("PINK_HI", "COLA")}
    top = [
        ("OFF", "▲"), ("OFF", "▼"), ("OFF", "◀"), ("OFF", "▶"),
        ("ROSE", "M1"), ("ROSE", "M2"), ("PINK_HI", "M3"), ("ROSE", "M4"),
    ]
    return render_launchpad_svg(
        "Botão Cola (M3 três vezes)",
        "Toque em (Fileira 7, Coluna 2) para mãos livres!",
        pads=pads, top_buttons=top, compact=compact, width=width,
    )


def svg_gravador(compact=False, width=410):
    pads = {}
    for r in range(1, 9):
        for c in range(1, 9):
            pads[(r, c)] = ("GREY_LO", "")
    pads[(8, 1)] = ("RED_HI", "Pno")
    pads[(8, 2)] = ("AMBER_HI", "Bat")
    pads[(7, 1)] = ("GREEN_HI", "Bxo")
    top = [
        ("PINK_HI", "TOCR"), ("ROSE", "GRAV"), ("ROSE", "VOLT"), ("PINK_HI", "▶/❚❚"),
        ("PINK_HI", "M1"), ("ROSE", "M2"), ("ROSE", "M3"), ("ROSE", "M4"),
    ]
    notes = {
        8: "Pisca devagar=Toca · Rápido=Grava",
        7: "Cada cor = 1 instrumento!",
        5: "Segure >1s → Editar / Batidas",
        4: "Segure + ◀ → Apagar gravação",
    }
    return render_launchpad_svg(
        "Gravador de Músicas (Menu M1)",
        "64 caixinhas para gravar e tocar vários instrumentos juntos!",
        pads=pads, top_buttons=top, row_notes=notes, compact=compact, width=width,
    )


def svg_fabrica_batidas(compact=False, width=405):
    pads = {}
    for r in (8, 7):
        for c in (1, 3, 5, 7):
            pads[(r, c)] = ("PINK_HI", "●")
        for c in (2, 4, 6, 8):
            pads[(r, c)] = ("WHITE", "·")
    pads[(8, 3)] = ("AMBER_HI", "▶")
    grid_labels = [
        ["Pr1", "Pr2", "Spl", "Chn", "Sin", "Rd2", "Rd1", ""],
        ["Tm1", "Tm2", "Tm3", "Tm4", "Sur", "Sr2", "", "ChA"],
        ["CxE", "Cxa", "Aro", "", "Plm", "Pnd", "", "ChF"],
        ["Bum", "Bm2", "", "", "Clv", "Vac", "", "ChP"],
    ]
    for r_i, row_vals in enumerate(grid_labels):
        row = 4 - r_i
        for c_i, lbl in enumerate(row_vals):
            if lbl:
                ck = "PINK_HI" if (row == 1 and c_i == 0) else "AMBER_HI"
                pads[(row, c_i + 1)] = (ck, lbl)
    top = [
        ("OFF", "Volt"), ("OFF", "▼"), ("OFF", "◀"), ("OFF", "▶"),
        ("PINK_HI", "M1"), ("ROSE", "M2"), ("ROSE", "M3"), ("ROSE", "M4"),
    ]
    notes = {
        8: "Tempos da batida (Laranja=Agora)",
        7: "Rosa = onde o Bumbo vai bater!",
        6: "Branco = outros sons da batida",
        2: "Escolha qual peça da bateria aqui!",
    }
    return render_launchpad_svg(
        "Fábrica de Batidas (Segure um Loop >1s → ▼)",
        "Escolha o som embaixo e acenda os tempos lá em cima!",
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
        "Volume e Efeitos (M4 × 2)",
        "▲/▼ Volume ↔ Som Duplo ↔ Eco",
        pads=pads, top_buttons=top, compact=compact, width=width,
    )


def svg_velocidade(compact=False, width=260):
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
        "Velocidade da Música (M4 × 3)",
        "Esquerda = mais devagar · Direita = mais rápido!",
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
# PDF 1: Livreto Ilustrado Infantil (A4 Retrato)
# ---------------------------------------------------------------------------

def build_kids_book_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8" />
<title>Griode — Guia Musical para Jovens Exploradores</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 16mm 15mm 16mm 15mm;
    @top-left {{
      content: "GRIODE · GUIA PARA JOVENS EXPLORADORES";
      font-family: "Bai Jamjuree", "Inter", sans-serif;
      font-size: 7.5pt;
      font-weight: 700;
      letter-spacing: 0.1em;
      color: #94a3b8;
    }}
    @top-right {{
      content: "Faça música com luzes!";
      font-family: "Inter", sans-serif;
      font-size: 7.5pt;
      color: #ec4899;
      font-weight: 600;
    }}
    @bottom-center {{
      content: "Página " counter(page) " de " counter(pages);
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

  /* Capa Festiva */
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

  /* Mapa das Missões (Sumário) */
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
    min-width: 82px;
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

  /* Seções de Missão */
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

  /* Botão inline bonito */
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

  /* Caixas divertidas */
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

  /* Tabelas */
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

  /* Containers de SVG */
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

<!-- ==================== CAPA ==================== -->
<section class="cover">
  <div class="rainbow-top"></div>
  <div>
    <div class="cover-tag">Guia Ilustrado · Para Crianças &amp; Iniciantes</div>
    <h1>Griode</h1>
    <p class="lead">
      Transforme o seu Launchpad em uma banda inteira de luzes e sons — sem precisar saber partitura nem teoria musical!
    </p>
  </div>

  <div class="cover-art">
    <div class="cover-art-box">
      {svg_cover_art()}
    </div>
  </div>

  <div>
    <div class="badges">
      <span class="badge" style="background:#facc15;">Modo Sem Errar Nota!</span>
      <span class="badge" style="background:#4ade80;">Bateria + 100 Instrumentos</span>
      <span class="badge" style="background:#38bdf8;">Robô do Ritmo</span>
      <span class="badge" style="background:#f472b6;">Fábrica de Batidas</span>
      <span class="badge" style="background:#c084fc;">Jogo do Genius</span>
    </div>
    <div class="cover-foot">
      <span>Griode foi inventado por Jérôme Petazzoni para seus sobrinhos fazerem música!</span>
      <span>8 Missões Divertidas</span>
    </div>
  </div>
</section>

<!-- ==================== MAPA DAS MISSÕES ==================== -->
<section class="toc-page">
  <h1 class="toc-title">Suas 8 Missões Musicais</h1>
  <p class="toc-sub">Não precisa ler tudo de uma vez! Escolha uma missão, ligue o Launchpad e teste na hora.</p>

  <div class="mission-list">
    <div class="m-row">
      <div class="m-num" style="background:#ec4899;">MISSÃO 1</div>
      <div class="m-info">
        <h3>Conhecendo seu Tabuleiro Luminoso</h3>
        <p>Descubra os 64 quadradinhos, as 4 setas e a regra super simples dos 4 Menus lá em cima.</p>
      </div>
    </div>
    <div class="m-row">
      <div class="m-num" style="background:#22c55e;">MISSÃO 2</div>
      <div class="m-info">
        <h3>Tocando Sem Errar Nenhuma Nota!</h3>
        <p>Ligue o Modo Mágico, faça acordes em triângulo e escolha climas (Alegre, Espacial, Deserto, Blues).</p>
      </div>
    </div>
    <div class="m-row">
      <div class="m-num" style="background:#f59e0b;">MISSÃO 3</div>
      <div class="m-info">
        <h3>A Loja de Instrumentos &amp; Bateria</h3>
        <p>Troque o piano por guitarra, flauta, sintetizador espacial, efeitos malucos e bateria completa!</p>
      </div>
    </div>
    <div class="m-row">
      <div class="m-num" style="background:#0ea5e9;">MISSÃO 4</div>
      <div class="m-info">
        <h3>Montando Sua Própria Banda (16 Cores!)</h3>
        <p>Guarde um instrumento diferente em cada cor e toque junto com amigos usando mais de um Launchpad.</p>
      </div>
    </div>
    <div class="m-row">
      <div class="m-num" style="background:#a855f7;">MISSÃO 5</div>
      <div class="m-info">
        <h3>O Robô do Ritmo &amp; o Botão Cola</h3>
        <p>Segure apenas 1 dedo e deixe o robô criar ritmos de videogame e melodias automáticas com mãos livres!</p>
      </div>
    </div>
    <div class="m-row">
      <div class="m-num" style="background:#ef4444;">MISSÃO 6</div>
      <div class="m-info">
        <h3>Gravador de Músicas &amp; Fábrica de Batidas</h3>
        <p>Grave várias camadas de instrumentos em loop e desenhe batidas de bateria perfeitas nos quadradinhos.</p>
      </div>
    </div>
    <div class="m-row">
      <div class="m-num" style="background:#14b8a6;">MISSÃO 7</div>
      <div class="m-info">
        <h3>Jogo do Genius (Repita a Música!)</h3>
        <p>Veja o Griode tocar, espere o brilho amarelo e repita a melodia para acender a luz verde!</p>
      </div>
    </div>
    <div class="m-row">
      <div class="m-num" style="background:#6366f1;">MISSÃO 8</div>
      <div class="m-info">
        <h3>Volume, Eco de Estádio &amp; Velocidade (+ Recado para Adultos)</h3>
        <p>Aumente o volume, adicione eco espacial, acelere ou desacelere a música e veja dicas para adultos.</p>
      </div>
    </div>
  </div>
</section>

<!-- ==================== MISSÃO 1 ==================== -->
<section class="mission">
  <div class="mission-banner" style="background:linear-gradient(120deg, #be185d, #ec4899);">
    <div>
      <div class="kicker">Missão 01</div>
      <h1>Conhecendo seu Tabuleiro Luminoso</h1>
      <p>Como funcionam os quadradinhos coloridos, as setas e os 4 menus lá de cima.</p>
    </div>
  </div>

  <p>O <strong>Griode</strong> usa dois grupos de botões no seu Launchpad:</p>
  <ul>
    <li><strong>Os 64 quadradinhos do meio:</strong> é a sua tela mágica! Neles você toca piano, bate na bateria, escolhe instrumentos e inventa ritmos. <em>(No Launchpad Pro, bater devagar faz som baixinho e bater forte faz som alto!)</em></li>
    <li><strong>Os 8 botões redondos lá em cima:</strong> os 4 da esquerda são as <strong>Setas</strong> (<span class="btn">▲</span> <span class="btn">▼</span> <span class="btn">◀</span> <span class="btn">▶</span>) e os 4 da direita são os <strong>4 Menus</strong> (<span class="btn btn-pink">M1</span> <span class="btn btn-pink">M2</span> <span class="btn btn-pink">M3</span> <span class="btn btn-pink">M4</span>).</li>
  </ul>

  <table>
    <thead><tr><th>Modelo do Launchpad</th><th>4 Setas</th><th>M1</th><th>M2</th><th>M3</th><th>M4</th></tr></thead>
    <tbody>
      <tr><td><strong>Launchpad Pro</strong></td><td>▲ ▼ ◀ ▶</td><td><code>SESSION</code></td><td><code>NOTE</code></td><td><code>DEVICE</code></td><td><code>USER</code></td></tr>
      <tr><td><strong>Launchpad MK2 / S</strong></td><td>▲ ▼ ◀ ▶</td><td><code>SESSION</code></td><td><code>USER 1</code></td><td><code>USER 2</code></td><td><code>MIXER</code></td></tr>
      <tr><td><strong>Launchpad Mini</strong></td><td><code>1 2 3 4</code></td><td><code>5</code></td><td><code>6</code></td><td><code>7</code></td><td><code>8</code></td></tr>
    </tbody>
  </table>

  <h2>A Regra de Ouro dos 4 Menus</h2>
  <p>Olhe para os 4 botões de menu lá em cima à direita:</p>
  <ul>
    <li>O menu em que você está agora brilha em <strong>rosa bem forte</strong>. Os outros 3 ficam <strong>rosa clarinho</strong>.</li>
    <li><strong>Para ir para outro menu:</strong> aperte outro botão de menu!</li>
    <li><strong>Para girar as telas dentro do mesmo menu:</strong> aperte <strong>de novo</strong> o botão que já está rosa bem forte!</li>
  </ul>

  <table>
    <thead><tr><th>Menu</th><th>O que tem lá dentro? (aperte o mesmo botão para girar!)</th></tr></thead>
    <tbody>
      <tr><td><span class="btn btn-pink">M1</span></td><td><strong>1. Gravador de Músicas</strong> (e Fábrica de Batidas!) &nbsp;·&nbsp; <strong>2. Clima da Música (Escalas)</strong></td></tr>
      <tr><td><span class="btn btn-pink">M2</span> <em>(início)</em></td><td><strong>Teclado para Tocar!</strong> Aperte <span class="btn btn-pink">M2</span> de novo para mudar o jeito do teclado!</td></tr>
      <tr><td><span class="btn btn-pink">M3</span></td><td><strong>1. Loja de Instrumentos</strong> &nbsp;·&nbsp; <strong>2. Robô do Ritmo</strong> &nbsp;·&nbsp; <strong>3. Botão Cola</strong></td></tr>
      <tr><td><span class="btn btn-pink">M4</span></td><td><strong>1. Arco-íris de Cores</strong> &nbsp;·&nbsp; <strong>2. Volume e Efeitos</strong> &nbsp;·&nbsp; <strong>3. Velocidade da Música</strong></td></tr>
    </tbody>
  </table>

  <div class="challenge">
    <div class="challenge-title">Desafio Rápido — Teste os 4 Menus Agora!</div>
    <ol style="margin-bottom:0;">
      <li>Aperte <span class="btn btn-pink">M4</span> uma vez: viu o arco-íris de cores? Aperte <span class="btn btn-pink">M4</span> de novo para ver as barrinhas de volume, e mais uma vez para ver o número gigante <strong>120</strong>!</li>
      <li>Agora aperte <span class="btn btn-pink">M2</span> para voltar para o seu teclado principal. Fácil, né?</li>
    </ol>
  </div>
</section>

<!-- ==================== MISSÃO 2 ==================== -->
<section class="mission">
  <div class="mission-banner" style="background:linear-gradient(120deg, #15803d, #22c55e);">
    <div>
      <div class="kicker">Missão 02</div>
      <h1>Tocando Sem Errar Nenhuma Nota!</h1>
      <p>Descubra o Modo Mágico, os Triângulos de Acordes e os 13 Climas Musicais.</p>
    </div>
  </div>

  <p>Quando o Griode liga, ele já está no menu <span class="btn btn-pink">M2</span> pronto para tocar! Você pode apertar <span class="btn btn-pink">M2</span> <strong>mais vezes</strong> para trocar entre <strong>3 jeitos de tocar</strong>:</p>

  <div class="svg-row">
    <div class="svg-card">{svg_piano_completo(width=285)}</div>
    <div class="svg-card">{svg_modo_magico(width=285)}</div>
  </div>

  <ul>
    <li><strong>Modo 1 — Piano Completo:</strong> Quadradinhos <strong>coloridos (★)</strong> são a "nota casa" (bom lugar para começar e terminar!). Os <strong>cinzas</strong> combinam com a música. Os <strong>apagados</strong> são notas extras.</li>
    <li><strong>Modo 2 — Mágico Sem Errar (aperte <span class="btn btn-pink">M2</span> 1 vez):</strong> O Griode <strong>esconde todas as notas fora do tom</strong>! Agora <strong>TODOS</strong> os 64 botões combinam — você pode passear com os dedos livremente sem nunca desafinar!</li>
    <li><strong>Modo 3 — Triângulos Mágicos (aperte <span class="btn btn-pink">M2</span> 2 vezes):</strong> Aperte <strong>3 quadradinhos colados formando um triângulo</strong> e ouça um acorde lindo de verdade!</li>
    <li><strong>Setas no teclado:</strong> <span class="btn">▲</span> deixa o som mais fino (agudo), <span class="btn">▼</span> deixa mais grosso (grave), <span class="btn">◀</span> / <span class="btn">▶</span> mudam só um pouquinho.</li>
  </ul>

  <h2>Escolhendo o "Clima" da Sua Música (<span class="btn btn-pink">M1</span> duas vezes)</h2>
  <p>Quer uma música feliz, misteriosa, de aventura no deserto ou de blues/rock? Aperte <span class="btn btn-pink">M1</span> duas vezes para abrir o <strong>Seletor de Climas</strong>:</p>

  <div class="svg-single">{svg_climas(width=435)}</div>

  <table>
    <thead><tr><th>Fileira 2 (Verde de cima)</th><th>Clima</th><th>Fileira 1 (Verde de baixo)</th><th>Clima</th></tr></thead>
    <tbody>
      <tr><td><strong>1. Alegre</strong> (Maior)</td><td>Feliz, animado, pop!</td><td><strong>1. Dramático</strong> (Menor Harm.)</td><td>Clássico e grandioso</td></tr>
      <tr><td><strong>2. Jazz / Funk</strong> (Dórico)</td><td>Descolado para dançar</td><td><strong>2. Deserto</strong> (Árabe)</td><td>Aventura nas dunas!</td></tr>
      <tr><td><strong>3. Misterioso</strong> (Frígio)</td><td>Espanhol / aventura</td><td><strong>3. Mágico</strong> (Húngara Men.)</td><td>Mistério encantado</td></tr>
      <tr><td><strong>4. Espacial</strong> (Lídio)</td><td>Sonhador, filme no espaço!</td><td><strong>4. Medieval</strong> (Húngara)</td><td>História de castelo</td></tr>
      <tr><td><strong>5. Rock</strong> (Mixolídio)</td><td>Energia e estrada</td><td><strong>5. Egito</strong> (Freygish)</td><td>Pirâmides e flamenco</td></tr>
      <tr><td><strong>6. Sério</strong> (Menor Natural)</td><td>Emocionante, herói</td><td><strong>6. Blues!</strong></td><td>Incrível para solos!</td></tr>
      <tr><td><strong>7. Sombrio</strong> (Lócrio)</td><td>Filme de suspense!</td><td colspan="2"><em>Aperte <strong>▶!</strong> (Fileira 4, Coluna 8) para ouvir o clima inteiro!</em></td></tr>
    </tbody>
  </table>

  <div class="challenge">
    <div class="challenge-title">Desafio Musical — Vire Estrela do Blues em 10 Segundos!</div>
    <ol style="margin-bottom:0;">
      <li>Aperte <span class="btn btn-pink">M1</span> <strong>duas vezes</strong> e aperte o <strong>6º botão verde da fileira de baixo</strong> (<strong>Blues</strong>).</li>
      <li>Aperte <strong>▶!</strong> na Fileira 4, Coluna 8 para escutar o som do Blues!</li>
      <li>Aperte <span class="btn btn-pink">M2</span>, depois <span class="btn btn-pink">M2</span> de novo (<strong>Modo Mágico Sem Errar</strong>) e invente seu primeiro solo!</li>
    </ol>
  </div>
</section>

<!-- ==================== MISSÃO 3 ==================== -->
<section class="mission">
  <div class="mission-banner" style="background:linear-gradient(120deg, #b45309, #f59e0b);">
    <div>
      <div class="kicker">Missão 03</div>
      <h1>A Loja de Instrumentos &amp; Bateria</h1>
      <p>Centenas de sons legais — de guitarra elétrica a sinos mágicos e bateria completa!</p>
    </div>
  </div>

  <p>Aperte <span class="btn btn-pink">M3</span> para entrar na <strong>Loja de Instrumentos</strong>. A parte de cima escolhe o som e as <strong>3 fileiras de baixo</strong> funcionam como um mini-teclado para você testar na hora!</p>

  <div class="svg-single">{svg_loja_instrumentos(width=445)}</div>

  <table>
    <thead><tr><th>Fileira 7 (Amarela de cima — Cols 1 a 8)</th><th>Fileira 6 (Amarela de baixo — Cols 1 a 8)</th></tr></thead>
    <tbody>
      <tr><td><strong>1. Piano</strong> · <strong>2. Xilofone &amp; Sinos</strong></td><td><strong>1. Saxofone</strong> · <strong>2. Flauta &amp; Ocarina</strong></td></tr>
      <tr><td><strong>3. Órgão &amp; Acordeão</strong> · <strong>4. Guitarra &amp; Violão</strong></td><td><strong>3. Sintetizador Solo</strong> · <strong>4. Som Espacial / Nuvem</strong></td></tr>
      <tr><td><strong>5. Baixo</strong> (e Baixo 80s!) · <strong>6. Violino &amp; Harpa</strong></td><td><strong>5. Efeitos Sci-Fi</strong> · <strong>6. Instrumentos do Mundo</strong></td></tr>
      <tr><td><strong>7. Coral &amp; Orquestra</strong> · <strong>8. Trompete &amp; Metais</strong></td><td><strong>7. Percussão</strong> (Sinos/Taiko) · <strong>8. Efeitos Malucos!</strong></td></tr>
    </tbody>
  </table>

  <div class="tip">
    <div class="tip-title">Dica Secreta das Setas na Loja</div>
    Use <span class="btn">▲</span> e <span class="btn">▼</span> para pular de um som para o próximo rapidinho, um por um!
  </div>

  <h2>Tocando Bateria!</h2>
  <p>Na <strong>Fileira 8</strong> (a rosa lá em cima), os primeiros botões são instrumentos musicais (<code>Som1</code>, <code>Som2</code>) e os seguintes são <strong>Baterias</strong> (<code>Bat1</code>, <code>Bat2</code>)! Assim que você aperta numa bateria e volta para <span class="btn btn-pink">M2</span>, o seu Launchpad vira um <strong>kit de bateria</strong> nas 4 fileiras de baixo:</p>

  <div class="svg-single">{svg_bateria(width=430)}</div>

  <p><em>Truque:</em> Na bateria, apertar <span class="btn btn-pink">M2</span> alterna entre a bateria grande (4×8) e uma bateria compacta (4×4) no cantinho esquerdo!</p>
</section>

<!-- ==================== MISSÃO 4 ==================== -->
<section class="mission">
  <div class="mission-banner" style="background:linear-gradient(120deg, #0369a1, #0ea5e9);">
    <div>
      <div class="kicker">Missão 04</div>
      <h1>Montando Sua Própria Banda (16 Cores!)</h1>
      <p>Cada cor guarda um instrumento diferente — você pode ter 16 músicos ao mesmo tempo!</p>
    </div>
  </div>

  <p>No Griode existem <strong>16 cores diferentes</strong> (canais). Cada cor funciona como um integrante da sua banda e lembra sozinha qual instrumento você escolheu para ela!</p>

  {band_color_bar()}

  <h2>Como Trocar de Cor (Músico da Banda)</h2>
  <ol>
    <li>Aperte <span class="btn btn-pink">M3</span> para abrir a <strong>Loja de Instrumentos</strong>.</li>
    <li>Aperte a seta <span class="btn">▶</span> (Direita) para avançar de cor, ou <span class="btn">◀</span> (Esquerda) para voltar!
      <br/><em>Repare que as setas <span class="btn">◀</span> e <span class="btn">▶</span> acendem justamente na cor do músico vizinho!</em></li>
    <li>Escolha o instrumento daquela cor e aperte <span class="btn btn-pink">M2</span> para tocar.</li>
  </ol>

  <div class="challenge">
    <div class="challenge-title">Desafio da Banda de 4 Cores!</div>
    <p>Experimente montar esta banda super legal:</p>
    <ul style="margin-bottom:0;">
      <li><strong>Cor 1 (Vermelho):</strong> Piano ou Guitarra Elétrica (Fileira 7, Col 1 ou 4)</li>
      <li><strong>Cor 2 (Laranja):</strong> Aperte <span class="btn">▶</span> em <span class="btn btn-pink">M3</span> e escolha uma <strong>Bateria</strong> (Fileira 8, Col 3)!</li>
      <li><strong>Cor 3 (Amarelo):</strong> Aperte <span class="btn">▶</span> e escolha um <strong>Baixo Sintetizado</strong> (Fileira 7 Col 5 → Fileira 5 Col 7)!</li>
      <li><strong>Cor 4 (Verde):</strong> Aperte <span class="btn">▶</span> e escolha um <strong>Som Espacial / Sintetizador</strong> (Fileira 6, Col 3 ou 4)!</li>
    </ul>
  </div>

  <div class="tip">
    <div class="tip-title">Dica para Tocar com Amigos!</div>
    Se vocês plugarem <strong>2 ou mais Launchpads</strong> no mesmo computador ou Raspberry Pi, cada pessoa pode ficar em uma cor diferente (um na bateria, outro no baixo, outro no solo!) e todo mundo toca junto no mesmo clima e no mesmo ritmo!
  </div>
</section>

<!-- ==================== MISSÃO 5 ==================== -->
<section class="mission">
  <div class="mission-banner" style="background:linear-gradient(120deg, #6b21a8, #a855f7);">
    <div>
      <div class="kicker">Missão 05</div>
      <h1>O Robô do Ritmo &amp; o Botão Cola</h1>
      <p>Faça músicas de videogame e melodias eletrônicas segurando um dedo só — ou até sem as mãos!</p>
    </div>
  </div>

  <p>O <strong>Robô do Ritmo</strong> (Arpejador) fica na <strong>2ª tela do menu <span class="btn btn-pink">M3</span></strong> (aperte <span class="btn btn-pink">M3</span> duas vezes). Ele tem <strong>3 telinhas</strong> que você navega usando as setas <span class="btn">▲</span> e <span class="btn">▼</span>:</p>

  <h2>1. Tela de Ligar o Robô (<span class="btn">▲</span> para cima)</h2>
  <div class="svg-single">{svg_robo_setup(width=435)}</div>

  <ul>
    <li><strong>Botão LIGA (Fileira 8, Col 1):</strong> Deixe <strong>rosa bem forte</strong> para acordar o Robô!</li>
    <li><strong>Fileira 6 (Ordem):</strong> Se você segurar vários quadradinhos juntos, o Robô toca em sequência! Teste o <strong>3º (Subindo)</strong>, <strong>4º (Descendo)</strong> ou <strong>5º (Vai-e-Volta!)</strong>.</li>
    <li><strong>Fileira 4 (Poder Mágico):</strong>
      <ul>
        <li><strong>Coluna 1 (8va):</strong> Pula entre som grave e agudo (perfeito para música eletrônica dos anos 80!).</li>
        <li><strong>Coluna 2 (Mel):</strong> <strong>Criador de Melodias!</strong> Segure só 1 botão no teclado e o Robô toca o desenho que você fez na Tela de Melodia usando o clima da música!</li>
      </ul>
    </li>
    <li><strong>Fileira 1 (Velocidade — fica apagada, mas funciona!):</strong> Da esquerda (bem devagar 🐢) até a direita (super turbo 🚀). O 5º botão é a velocidade normal!</li>
  </ul>

  <h2>2. Telas de Passos e Melodia (<span class="btn">▼</span> para baixo)</h2>
  <div class="svg-row">
    <div class="svg-card">{svg_robo_passos(width=295)}</div>
    <div class="svg-card">{svg_robo_melodia(width=295)}</div>
  </div>

  <h2>3. O Botão Cola — Mãos Livres! (<span class="btn btn-pink">M3</span> três vezes)</h2>
  <div class="svg-single">{svg_botao_cola(width=235)}</div>
  <p>Acenda o botão <strong>(Fileira 7, Coluna 2)</strong> em rosa bem forte! Agora, quando você der um toquinho em qualquer nota no teclado (<span class="btn btn-pink">M2</span>), ela <strong>fica colada tocando sozinha</strong> (e se o Robô estiver ligado, o ritmo continua sem parar!). Dê outro toquinho na mesma nota para soltar, ou desligue o Botão Cola para parar tudo.</p>

  <div class="challenge">
    <div class="challenge-title">Desafio Ninja — Música de Videogame Sem Usar as Mãos!</div>
    <ol style="margin-bottom:0;">
      <li>Na Cor 1, escolha um <strong>Sintetizador</strong> (<span class="btn btn-pink">M3</span> → Fileira 6, Col 3).</li>
      <li>Aperte <span class="btn btn-pink">M3</span> de novo (Robô) → aperte <span class="btn">▲</span> → ligue <strong>LIGA</strong> <code>(8,1)</code> e ligue <strong>Mel</strong> <code>(4,2)</code>.</li>
      <li>Aperte <span class="btn">▼</span> duas vezes (Tela de Melodia) e desenhe uma escadinha subindo e descendo!</li>
      <li>Aperte <span class="btn btn-pink">M3</span> mais 1 vez e ligue o <strong>Botão Cola</strong> <code>(7,2)</code>.</li>
      <li>Vá em <span class="btn btn-pink">M2</span> e dê 1 toquinho em uma nota — seu som de videogame está rodando sozinho! Agora mude para a Cor 2 (<span class="btn btn-pink">M3</span> → <span class="btn">▶</span>) e toque bateria por cima!</li>
    </ol>
  </div>
</section>

<!-- ==================== MISSÃO 6 ==================== -->
<section class="mission">
  <div class="mission-banner" style="background:linear-gradient(120deg, #b91c1c, #ef4444);">
    <div>
      <div class="kicker">Missão 06</div>
      <h1>Gravador de Músicas &amp; Fábrica de Batidas</h1>
      <p>Grave sua própria música camada por camada e monte batidas de bateria nos quadradinhos!</p>
    </div>
  </div>

  <p>Aperte <span class="btn btn-pink">M1</span> para abrir o <strong>Gravador de Músicas</strong>! Todos os 64 quadradinhos são caixinhas onde você pode guardar gravações que ficam repetindo em loop.</p>

  <div class="svg-single">{svg_gravador(width=420)}</div>

  <div class="tip">
    <div class="tip-title">Atenção antes de começar!</div>
    Assim que o Griode liga, o menu <span class="btn btn-pink">M1</span> começa no <strong>Modo Jogo do Genius</strong>. Para gravar ou tocar suas gravações, aperte sempre <span class="btn">▼</span> (<strong>GRAVAR</strong>) ou <span class="btn">▲</span> (<strong>TOCAR</strong>) primeiro!
  </div>

  <h2>Como Fazer sua Primeira Gravação (Passo a Passo)</h2>
  <ol>
    <li>Aperte <span class="btn btn-pink">M1</span> e depois aperte <span class="btn">▼</span> (<strong>Modo GRAVAR</strong>).</li>
    <li>Dê um toque em um quadradinho cinza vazio — ele acende na cor do seu instrumento e <strong>pisca bem rápido</strong>!</li>
    <li>Aperte <span class="btn">◀</span> (voltar ao começo) e depois <span class="btn">▶</span> (<strong>Play!</strong>).</li>
    <li>Aperte <span class="btn btn-pink">M2</span> e <strong>toque o que quiser!</strong></li>
    <li>Quando acabar, volte em <span class="btn btn-pink">M1</span> e aperte <span class="btn">▶</span> para pausar.</li>
    <li>Para <strong>ouvir em loop</strong>: toque no mesmo quadradinho de novo (para parar de piscar rápido), aperte <span class="btn">▲</span> (<strong>Modo TOCAR</strong>), toque nele de novo (agora <strong>pisca devagar</strong>!), aperte <span class="btn">◀</span> e dê <span class="btn">▶</span> (Play)!</li>
  </ol>
  <p><strong>Errou e quer apagar?</strong> Segure o dedo no quadradinho (rapidinho, menos de 1 segundo) e aperte <span class="btn">◀</span>!</p>

  <h2>A Fábrica de Batidas (Segure um Loop &gt; 1s → <span class="btn">▼</span>)</h2>
  <p>Quer montar uma batida de bateria super certinha? Escolha uma <strong>Bateria</strong>, crie uma caixinha no Gravador, <strong>segure o dedo nela por mais de 1 segundo</strong> (abre o Editor) e aperte <span class="btn">▼</span>!</p>

  <div class="svg-single">{svg_fabrica_batidas(width=420)}</div>

  <ol>
    <li>Toque em uma peça da bateria nas <strong>4 fileiras de baixo</strong> (ex.: <strong>Bumbo</strong> no canto esquerdo embaixo — ele fica rosa bem forte!).</li>
    <li>Toque nos tempos nas <strong>4 fileiras de cima</strong> onde você quer ouvir o bumbo ("TUM!").</li>
    <li>Agora escolha a <strong>Caixa</strong> embaixo e marque onde quer ouvir "PÁ!", depois o <strong>Chimbal</strong> ("TSI!")!</li>
    <li>Aperte <span class="btn">▲</span> duas vezes para voltar ao Gravador, aperte <span class="btn">▲</span> (TOCAR), ligue sua batida e dê <span class="btn">▶</span> (Play)! <em>(Dica: se já estiver tocando, você pode editar a batida ao vivo enquanto ela roda!)</em></li>
  </ol>
</section>

<!-- ==================== MISSÃO 7 ==================== -->
<section class="mission">
  <div class="mission-banner" style="background:linear-gradient(120deg, #0f766e, #14b8a6);">
    <div>
      <div class="kicker">Missão 07</div>
      <h1>Jogo do Genius (Repita a Música!)</h1>
      <p>Treine o ouvido e aprenda músicas novas jogando contra o Griode!</p>
    </div>
  </div>

  <p>O criador do Griode inventou este jogo especialmente para seus sobrinhos aprenderem músicas brincando — parece muito com o clássico jogo <strong>Genius</strong> (ou <em>Simon Says</em>)!</p>

  <div class="genius-grid">
    <div class="g-card" style="background:#fef9c3;border:2px solid #facc15;color:#854d0e;">
      <span class="g-title">1. Pisca AMARELO</span>
      O Griode acabou de tocar um pedacinho da música mostrando as luzes. Agora é a <strong>SUA VEZ</strong> de repetir!
    </div>
    <div class="g-card" style="background:#dcfce7;border:2px solid #22c55e;color:#166534;">
      <span class="g-title">2. Pisca VERDE!</span>
      <strong>UHUUU! VOCÊ ACERTOU!</strong> O Griode avança automaticamente para a próxima parte da música!
    </div>
    <div class="g-card" style="background:#fee2e2;border:2px solid #ef4444;color:#991b1b;">
      <span class="g-title">3. Pisca VERMELHO</span>
      Ops! Errou uma nota ou demorou um pouquinho — o Griode toca o mesmo pedaço de novo para você tentar outra vez!
    </div>
  </div>

  <h2>Como Jogar</h2>
  <ol>
    <li>Assim que o Griode liga, aperte <span class="btn btn-pink">M1</span> — ele já abre direto no <strong>Modo Jogo</strong> (nem <span class="btn">▲</span> nem <span class="btn">▼</span> estão rosa forte).</li>
    <li>Dê um toque rápido em qualquer quadradinho colorido que já tenha uma música gravada!</li>
    <li>O Griode pula sozinho para o teclado, toca a primeira frase acendendo os quadradinhos em rosa clarinho e pisca <strong>amarelo</strong> esperando você repetir.</li>
  </ol>

  <div class="tip">
    <div class="tip-title">Dica para Pais ou Professores</div>
    Você pode transformar qualquer arquivo musical <code>.mid</code> em uma fase do Jogo do Genius usando o script incluso: <code>.venv/bin/python mid2loop.py musica.mid 1 1 2</code> (coloca no quadradinho <code>1,1</code> em trechos de 2 compassos) e reiniciando o Griode!
  </div>
</section>

<!-- ==================== MISSÃO 8 ==================== -->
<section class="mission">
  <div class="mission-banner" style="background:linear-gradient(120deg, #4338ca, #6366f1);">
    <div>
      <div class="kicker">Missão 08</div>
      <h1>Volume, Efeitos Mágicos &amp; Velocidade</h1>
      <p>Deixe um instrumento mais alto, coloque eco de estádio e acelere a música no menu M4!</p>
    </div>
  </div>

  <p>O último menu lá em cima à direita (<span class="btn btn-pink">M4</span>) tem 3 telas divertidas — aperte <span class="btn btn-pink">M4</span> repetidamente para passar por elas:</p>
  <ul>
    <li><strong>1ª tela — Arco-íris de Cores:</strong> Mostra todas as 64 cores que o Launchpad consegue acender!</li>
    <li><strong>2ª tela — Volume e Efeitos Mágicos:</strong> Barrinhas coloridas para cada cor da sua banda.</li>
    <li><strong>3ª tela — Velocidade da Música:</strong> Um número gigante de luzes (começa em <strong>120</strong>).</li>
  </ul>

  <div class="svg-row">
    <div class="svg-card">{svg_volume(width=225)}</div>
    <div class="svg-card">{svg_velocidade(width=225)}</div>
  </div>

  <h2>Como Usar o Volume e os Efeitos (<span class="btn btn-pink">M4</span> 2×)</h2>
  <ul>
    <li>Toque mais alto na coluna colorida para <strong>aumentar</strong>, ou lá embaixo para <strong>abaixar / mutar</strong>.</li>
    <li>Aperte <span class="btn">◀</span> para ver as <strong>Cores 1 a 8</strong> e <span class="btn">▶</span> para as <strong>Cores 9 a 16</strong>.</li>
    <li>Aperte <span class="btn">▼</span> para trocar de efeito: <strong>Volume</strong> → <strong>Som Duplo (Chorus)</strong> → <strong>Eco de Estádio (Reverb)</strong>! (<span class="btn">▲</span> volta para cima. <em>Dica: evite apertar ▲ quando já estiver no Volume ou ▼ quando já estiver no Eco!</em>)</li>
  </ul>

  <h2>Como Mudar a Velocidade (<span class="btn btn-pink">M4</span> 3×)</h2>
  <p>Na fileira de baixo, os 4 botões rosas mudam a velocidade do Robô do Ritmo e do Gravador (de <strong>50</strong> bem lentinho até <strong>199</strong> super acelerado!): <code>-10</code> (🐢) · <code>-1</code> · <code>+1</code> · <code>+10</code> (🐇).</p>

  <div class="adult-box">
    <h3>Recado Rápido para Adultos (Pais e Professores)</h3>
    <ul style="margin-bottom:0;">
      <li><strong>Iniciar o Griode:</strong> no terminal, dentro da pasta do projeto, execute <code>.venv/bin/python griode.py</code>. Para encerrar com segurança, pressione <code>Ctrl+C</code>.</li>
      <li><strong>Conectar e desconectar Launchpads:</strong> o Griode detecta controladores automaticamente a cada 1 segundo (Launchpad Pro, MK2, S e Mini — inclusive vários simultâneos).</li>
      <li><strong>Salvamento automático:</strong> tudo o que a criança criar fica salvo em arquivos YAML na pasta <code>state/</code>. Para restaurar as configurações originais de fábrica, feche o Griode e apague os arquivos dentro de <code>state/</code> (mantendo o <code>README.md</code>).</li>
      <li><strong>Metrônomo silencioso:</strong> no Launchpad Pro, o botão lateral <code>Click</code> pisca em rosa em cada batida do tempo.</li>
      <li><strong>Manual técnico completo (em português):</strong> veja <code>pdf/Griode-Manual-do-Usuario.pdf</code>.</li>
    </ul>
  </div>
</section>

</body>
</html>
"""


# ---------------------------------------------------------------------------
# PDF 2: Pôster Visual Infantil de 2 Páginas (A4 Paisagem)
# ---------------------------------------------------------------------------

def build_kids_poster_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8" />
<title>Griode — Pôster Musical Infantil</title>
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

<!-- ==================== FOLHA 1 ==================== -->
<div class="sheet">
  <div class="banner">
    <div class="banner-left">
      <h1>GRIODE</h1>
      <span class="sub">Pôster Musical Infantil · Folha 1 de 2</span>
    </div>
    <div class="banner-right">
      <strong>Menus · Teclado Mágico · Bateria · Climas da Música</strong><br/>
      Menu rosa forte = onde você está · Aperte outro menu para trocar · Aperte o mesmo menu de novo para girar telas!
    </div>
  </div>

  <div class="cols-3">
    <!-- Coluna 1 -->
    <div class="col">
      <div class="card">
        <h2><span class="tag" style="background:#ec4899;">LÁ EM CIMA</span> Os 8 Botões Redondos</h2>
        <table>
          <thead><tr><th>Modelo</th><th>Setas</th><th>M1</th><th>M2</th><th>M3</th><th>M4</th></tr></thead>
          <tbody>
            <tr><td><strong>Pro</strong></td><td>▲ ▼ ◀ ▶</td><td>SESSION</td><td>NOTE</td><td>DEVICE</td><td>USER</td></tr>
            <tr><td><strong>MK2 / S</strong></td><td>▲ ▼ ◀ ▶</td><td>SESSION</td><td>USER 1</td><td>USER 2</td><td>MIXER</td></tr>
            <tr><td><strong>Mini</strong></td><td>1 2 3 4</td><td>5</td><td>6</td><td>7</td><td>8</td></tr>
          </tbody>
        </table>
      </div>

      <div class="card">
        <h2><span class="tag" style="background:#a855f7;">4 MENUS</span> Onde Fica Cada Coisa?</h2>
        <table>
          <thead><tr><th>Menu</th><th>Telas (aperte o mesmo botão para girar!)</th></tr></thead>
          <tbody>
            <tr><td><strong>M1</strong></td><td><strong>1. Gravador de Músicas</strong> <em>(segure &gt;1s → ▼ Batidas!)</em><br/><strong>2. Clima da Música</strong> (Alegre, Espacial, Blues...)</td></tr>
            <tr><td><strong>M2</strong> <em>(início)</em></td><td><strong>Teclado!</strong> Aperte M2 de novo:<br/>Piano → <strong>Modo Mágico Sem Errar!</strong> → Triângulos<br/>Na Bateria: Grande (4×8) → Pequena (4×4)</td></tr>
            <tr><td><strong>M3</strong></td><td><strong>1. Loja de Instrumentos</strong> (e trocar cor da banda!)<br/><strong>2. Robô do Ritmo</strong> <em>(▲/▼ = 3 telas)</em><br/><strong>3. Botão Cola</strong> <em>(Fileira 7, Coluna 2)</em></td></tr>
            <tr><td><strong>M4</strong></td><td><strong>1. Arco-íris de Cores</strong><br/><strong>2. Volume &amp; Efeitos</strong> (Volume / Duplo / Eco)<br/><strong>3. Velocidade</strong> (50 🐢 até 199 🐇)</td></tr>
          </tbody>
        </table>
      </div>

      <div class="card">
        <h2><span class="tag" style="background:#0ea5e9;">16 CORES</span> Sua Banda (troque em M3 → ◀ / ▶)</h2>
        {band_color_bar()}
      </div>
    </div>

    <!-- Coluna 2 -->
    <div class="col">
      <div class="card">
        <h2><span class="tag" style="background:#22c55e;">M2</span> Teclado Sem Errar!</h2>
        <div class="svg-center">{svg_modo_magico(compact=True, width=206)}</div>
        <ul class="mini-list">
          <li><strong>Aperte M2 de novo:</strong> Piano Completo → <strong>Modo Mágico (tudo combina!)</strong> → Triângulos (aperte 3 juntos = acorde!).</li>
          <li><strong>▲ / ▼</strong> Som mais fino ou mais grosso · <strong>◀ / ▶</strong> Muda pouquinho.</li>
          <li><strong>★ (cor da banda)</strong> = Nota Casa (bom lugar para começar/terminar!).</li>
        </ul>
      </div>

      <div class="card">
        <h2><span class="tag" style="background:#f59e0b;">M2</span> Kit de Bateria (4 fileiras de baixo)</h2>
        <div class="svg-center">{svg_bateria(compact=True, width=285, bottom_half_only=True)}</div>
      </div>
    </div>

    <!-- Coluna 3 -->
    <div class="col">
      <div class="card">
        <h2><span class="tag" style="background:#14b8a6;">M1 × 2</span> Escolher o Clima da Música</h2>
        <div class="svg-center">{svg_climas(compact=True, width=322)}</div>
        <table style="margin-top:5px;">
          <thead><tr><th>Fileira 2 (Verde de cima)</th><th>Fileira 1 (Verde de baixo)</th></tr></thead>
          <tbody>
            <tr><td><strong>1. Alegre</strong> — Feliz e animado!</td><td><strong>1. Dramático</strong> — Clássico</td></tr>
            <tr><td><strong>2. Jazz / Funk</strong> — Para dançar</td><td><strong>2. Deserto</strong> — Árabe / dunas</td></tr>
            <tr><td><strong>3. Misterioso</strong> — Aventura / Espanha</td><td><strong>3. Mágico</strong> — Mistério encantado</td></tr>
            <tr><td><strong>4. Espacial</strong> — Sonhador, espaço!</td><td><strong>4. Medieval</strong> — Castelos</td></tr>
            <tr><td><strong>5. Rock</strong> — Energia pura</td><td><strong>5. Egito</strong> — Pirâmides / flamenco</td></tr>
            <tr><td><strong>6. Sério</strong> — Emocionante / herói</td><td><strong>6. Blues!</strong> — Ótimo para solos!</td></tr>
            <tr><td><strong>7. Sombrio</strong> — Filme de suspense</td><td><em>Aperte ▶! (Fileira 4, Col 8) para ouvir!</em></td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>

  <div class="foot">
    <span>Griode · Guia Musical para Jovens Exploradores</span>
    <span>Dica legal: plugue 2 Launchpads juntos para tocar em banda com um amigo no mesmo clima e velocidade!</span>
  </div>
</div>

<!-- ==================== FOLHA 2 ==================== -->
<div class="sheet">
  <div class="banner">
    <div class="banner-left">
      <h1>GRIODE</h1>
      <span class="sub">Pôster Musical Infantil · Folha 2 de 2</span>
    </div>
    <div class="banner-right">
      <strong>Loja de Instrumentos · Robô do Ritmo · Botão Cola · Gravador &amp; Batidas · Volume &amp; Velocidade</strong><br/>
      Tudo fica salvo sozinho! · No Launchpad Pro, o botão lateral <code>Click</code> pisca no ritmo da música
    </div>
  </div>

  <div class="cols-3-p2">
    <!-- Coluna 1 -->
    <div class="col">
      <div class="card">
        <h2><span class="tag" style="background:#f59e0b;">M3</span> Loja de Instrumentos</h2>
        <div class="svg-center">{svg_loja_instrumentos(compact=True, width=292)}</div>
        <table style="margin-top:4px;">
          <thead><tr><th>Fileira 7 (Cols 1–8)</th><th>Fileira 6 (Cols 1–8)</th></tr></thead>
          <tbody>
            <tr><td>1 Piano · 2 Xilofone/Sinos</td><td>1 Sax · 2 Flauta</td></tr>
            <tr><td>3 Órgão · 4 Guitarra</td><td>3 Sintetizador · 4 Espacial</td></tr>
            <tr><td>5 Baixo · 6 Violino/Harpa</td><td>5 Sci-Fi · 6 Mundo</td></tr>
            <tr><td>7 Coral · 8 Trompete</td><td>7 Percussão · 8 Efeitos!</td></tr>
          </tbody>
        </table>
        <ul class="mini-list">
          <li><strong>◀ / ▶</strong> Troca a COR da banda (16 músicos!) · <strong>▲ / ▼</strong> Próximo som.</li>
          <li><strong>Fileira 8:</strong> Som1/Som2 = Instrumentos · <strong>Bat1/Bat2 = Baterias!</strong></li>
        </ul>
      </div>

      <div class="card">
        <h2><span class="tag" style="background:#ec4899;">M3 × 3</span> Botão Cola (Mãos Livres!)</h2>
        <ul class="mini-list" style="margin-top:0;">
          <li>Acenda <strong>(Fileira 7, Coluna 2)</strong> em rosa bem forte.</li>
          <li>Dê 1 toquinho numa nota em M2 e ela fica tocando sozinha! Toque de novo para soltar (ou desligue o Botão Cola).</li>
        </ul>
      </div>
    </div>

    <!-- Coluna 2 -->
    <div class="col">
      <div class="card">
        <h2><span class="tag" style="background:#a855f7;">M3 × 2</span> Robô do Ritmo — Ligar (▲)</h2>
        <div class="svg-center">{svg_robo_setup(compact=True, width=285)}</div>
      </div>

      <div class="card">
        <h2><span class="tag" style="background:#a855f7;">M3 × 2</span> Passos (Meio) &amp; Melodia (▼)</h2>
        <div class="svg-pair">
          <div>{svg_robo_passos(compact=True, width=148, show_notes=False)}</div>
          <div>{svg_robo_melodia(compact=True, width=148, show_notes=False)}</div>
        </div>
        <ul class="mini-list">
          <li><strong>▲ / ▼</strong> Troca tela (Ligar ↔ Passos ↔ Melodia) · <strong>◀ / ▶</strong> Rola passos.</li>
          <li><strong>Som de Videogame:</strong> Em Ligar, acenda <strong>LIGA</strong> <code>(8,1)</code> e <strong>Mel</strong> <code>(4,2)</code> → desenhe escadinha na Melodia → ligue o <strong>Botão Cola</strong>!</li>
        </ul>
      </div>
    </div>

    <!-- Coluna 3 -->
    <div class="col">
      <div class="card">
        <h2><span class="tag" style="background:#ef4444;">M1</span> Gravador &amp; Fábrica de Batidas</h2>
        <div class="svg-center">{svg_fabrica_batidas(compact=True, width=258)}</div>
        <ul class="mini-list">
          <li><strong>Gravador:</strong> ▲ TOCAR · ▼ GRAVAR · ◀ Voltar · ▶ Play/Pause.</li>
          <li><strong>Gravar:</strong> ▼ GRAVAR → toque caixinha → ◀ → ▶ → toque em M2!</li>
          <li><strong>Apagar:</strong> Segure caixinha (&lt;1s) + ◀ · <strong>Batidas:</strong> Segure &gt;1s → ▼!</li>
          <li><strong>Jogo do Genius:</strong> Ao ligar o Griode, toque numa música salva (Amarelo = sua vez · Verde = acertou · Vermelho = tente de novo!).</li>
        </ul>
      </div>

      <div class="card">
        <h2><span class="tag" style="background:#6366f1;">M4</span> Volume, Efeitos &amp; Velocidade</h2>
        <div class="svg-pair">
          <div>{svg_volume(compact=True, width=124)}</div>
          <div>{svg_velocidade(compact=True, width=124)}</div>
        </div>
        <ul class="mini-list">
          <li><strong>Volume (M4 × 2):</strong> ▲/▼ Volume ↔ Som Duplo ↔ Eco · ◀ 1–8 · ▶ 9–16.</li>
          <li><strong>Velocidade (M4 × 3):</strong> Botões rosas embaixo = −10, −1, +1, +10!</li>
        </ul>
      </div>
    </div>
  </div>

  <div class="foot">
    <span>Griode · Guia Musical para Jovens Exploradores (Português)</span>
    <span>Criado por Jérôme Petazzoni · Divirta-se inventando suas próprias músicas!</span>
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
        book_html = tmp_dir / "kids_book.html"
        poster_html = tmp_dir / "kids_poster.html"

        book_html.write_text(build_kids_book_html(), encoding="utf-8")
        poster_html.write_text(build_kids_poster_html(), encoding="utf-8")

        book_pdf = OUT_DIR / "Griode-Guia-Infantil.pdf"
        poster_pdf = OUT_DIR / "Griode-Poster-Infantil.pdf"

        print("Gerando Griode-Guia-Infantil.pdf...")
        render_pdf(book_html, book_pdf, tmp_dir / "prof-book")
        print("Gerando Griode-Poster-Infantil.pdf...")
        render_pdf(poster_html, poster_pdf, tmp_dir / "prof-poster")
        print("Pronto!")


if __name__ == "__main__":
    main()
