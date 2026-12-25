# Griode Documentation / Documentação do Griode

Complete, illustrated user documentation for **[Griode](https://github.com/jpetazzo/griode)** (*Grid + Diode*) — the open-source musical instrument written in Python by Jérôme Petazzoni that turns a Novation Launchpad and a Linux computer or Raspberry Pi into a standalone synthesizer, arpeggiator, looper, and step sequencer.

Documentação completa e ilustrada do **[Griode](https://github.com/jpetazzo/griode)**, **100% disponível em Inglês e Português Brasileiro** — incluindo tanto o **Manual Técnico Completo** quanto a **Edição Infantil & Iniciantes** (lúdica, voltada a crianças de ~10 anos e iniciantes sem teoria musical).

---

## Illustrated Printable PDFs / PDFs Ilustrados para Imprimir

| Edition / Edição | English (`en/`) | Português Brasileiro (`pt-br/`) |
| :--- | :--- | :--- |
| **Complete User Manual** *(full illustrated A4 manual)* | [`pdf/Griode-User-Manual.pdf`](pdf/Griode-User-Manual.pdf) | [`pdf/Griode-Manual-do-Usuario.pdf`](pdf/Griode-Manual-do-Usuario.pdf) |
| **Quick Reference Poster** *(2-page A4 landscape desk cheat sheet)* | [`pdf/Griode-Quick-Reference-Poster.pdf`](pdf/Griode-Quick-Reference-Poster.pdf) | [`pdf/Griode-Poster-Referencia-Rapida.pdf`](pdf/Griode-Poster-Referencia-Rapida.pdf) |
| **Kids & Beginners Guide** *(8 fun missions, no music theory)* | [`pdf/Griode-Kids-Guide.pdf`](pdf/Griode-Kids-Guide.pdf) | [`pdf/Griode-Guia-Infantil.pdf`](pdf/Griode-Guia-Infantil.pdf) |
| **Kids Desk Poster** *(2-page A4 landscape visual poster)* | [`pdf/Griode-Kids-Poster.pdf`](pdf/Griode-Kids-Poster.pdf) | [`pdf/Griode-Poster-Infantil.pdf`](pdf/Griode-Poster-Infantil.pdf) |
| **Music Theory Quest (Ages ~10)** *(8 bite-sized theory levels, zero distractions)* | [`pdf/Griode-Music-Theory-for-Kids.pdf`](pdf/Griode-Music-Theory-for-Kids.pdf) | [`pdf/Griode-Teoria-Musical-para-Criancas.pdf`](pdf/Griode-Teoria-Musical-para-Criancas.pdf) |

---

## English Documentation (`en/`)

- **[English Documentation Hub](en/README.md)**

### Kids & Beginners Edition (EN)
- **[Music Theory Quest for 10-Year-Olds](en/music-theory-for-kids.md)** — Focused 8-level game method teaching basic music theory (pitch, half/whole steps, octaves, pulse & rhythm, scales, major/minor moods, intervals, triangle chords, progressions & song form) using only 1 piano sound — built for easily distracted kids.
- **[Musical Guide for Young Explorers](en/kids-guide.md)** — 8 hands-on missions without music theory: Glowing Grid, Magic No-Wrong-Notes Mode, Music Moods, Instrument Shop & Drums, 16-Color Band, Rhythm Robot, Glue Button, Song Recorder & Beat Factory, Simon Says Game, Volume/Effects & Speed (+ note for parents & teachers).
- **[Kids 1-Page Quick Reference](en/kids-quick-reference.md)** — One-page kid-friendly summary of every menu and the coolest tricks.

### Complete User Manual (EN)
- **[Quick Reference Cheat Sheet](en/quick-reference.md)** — Every menu, button mapping (Pro / MK2 / S / Mini), and 8×8 grid layout on one page.
- **[Getting Started & Installation](en/getting-started.md)** — Hardware, Linux/Raspberry Pi setup, SoundFonts (`?.sf2`), systemd auto-boot, audio drivers & ALSA `udev` rules.
- **[Core Concepts & Navigation](en/concepts-and-navigation.md)** — Pads vs. round buttons, gridgets, the 4-menu system, 16 MIDI channels, multi-controller jamming, hotplugging, and YAML persistence.
- **[Playing Notes, Scales & Drumkits](en/playing-and-scales.md)** — Chromatic, Diatonic, and Magic Tone (Tonnetz) grids; `4×8` & `4×4` drumkit maps; and the Scale Picker (13 scales + custom scales).
- **[Instruments, Latch, Mixer & Tempo](en/instruments-and-sound.md)** — General MIDI Instrument Picker, Latch hold mode, 16-channel Volume/Chorus/Reverb faders, BPM Setter, and Color Picker.
- **[Arpeggiator & Riff Maker](en/arpeggiator.md)** — All 3 Arpeggiator pages (`ARPSETUP`, `VELOGATE`, `MOTIF`) plus 80s synth bass & generative riff recipes.
- **[Looper, Step Sequencer & Learn Mode](en/looper-and-sequencer.md)** — 64-slot multi-track looper, Loop Editor, 32-step sequencer, and Simon-Says Teacher mode (`mid2loop.py`).
- **[Troubleshooting & Customization](en/troubleshooting-and-customization.md)** — `LOG_LEVEL=DEBUG`, YAML state resets, `palette.yaml`, audio/Pi tips, external MIDI keyboards, and known quirks.
- **[Videos, Talks & Resources](en/resources.md)** — Project backstory, YouTube playlist guide, presentation slides, talks, and `DESIGN.md` pointer.

---

## Documentação em Português Brasileiro (`pt-br/`)

- **[Central da Documentação em Português](pt-br/README.md)**

### Edição Infantil & Iniciantes (PT-BR)
- **[Missão Teoria Musical para Crianças (~10 anos)](pt-br/teoria-musical-para-criancas.md)** — Método focado em 8 fases lúdicas para ensinar teoria musical básica (altura, semitom/tom, oitavas, pulso e ritmo, escalas, maior/menor, intervalos, acordes em triângulo, progressões e forma musical) usando só 1 som de piano — pensado para crianças que se distraem fácil.
- **[Guia Musical para Jovens Exploradores](pt-br/guia-infantil.md)** — 8 missões práticas sem teoria musical: Tabuleiro Luminoso, Modo Mágico Sem Errar, Climas da Música, Loja de Instrumentos & Bateria, Banda de 16 Cores, Robô do Ritmo, Botão Cola, Gravador & Fábrica de Batidas, Jogo do Genius, Volume/Efeitos e Velocidade (+ recado para pais e professores).
- **[Resumo Rápido Infantil de 1 Página](pt-br/guia-rapido-infantil.md)** — Consulta rápida de todos os botões e dos truques mais legais.

### Manual Completo do Usuário (PT-BR)
- **[Guia de Referência Rápida](pt-br/referencia-rapida.md)** — Todos os menus, mapeamentos de botões (Pro / MK2 / S / Mini) e grades 8×8 em uma página.
- **[Primeiros Passos & Instalação](pt-br/primeiros-passos.md)** — Hardware, instalação Linux/Raspberry Pi, SoundFonts (`?.sf2`), auto-boot via systemd, drivers de áudio e regras `udev` do ALSA.
- **[Conceitos Básicos & Navegação](pt-br/conceitos-e-navegacao.md)** — Pads vs. botões redondos, gridgets, sistema de 4 menus, 16 canais MIDI, múltiplos controladores, hotplug e persistência YAML.
- **[Tocando Notas, Escalas & Baterias](pt-br/tocando-escalas-e-bateria.md)** — Grades Cromática, Diatônica e Magic Tone (Tonnetz); mapas de bateria `4×8` e `4×4`; e o Seletor de Escalas (13 escalas + escalas customizadas).
- **[Instrumentos, Latch, Mixer & Tempo](pt-br/instrumentos-e-som.md)** — Seletor de Instrumentos General MIDI, modo Latch, faders de Volume/Chorus/Reverb para 16 canais, ajuste de BPM e Seletor de Cores.
- **[Arpejador & Criador de Riffs](pt-br/arpejador.md)** — Todas as 3 páginas do Arpejador (`ARPSETUP`, `VELOGATE`, `MOTIF`) + receitas de baixo anos 80 e riffs generativos.
- **[Looper, Sequenciador de Passos & Modo Aprender](pt-br/looper-e-sequenciador.md)** — Looper multipista de 64 espaços, Editor de Loop, sequenciador de 32 passos e modo Professor Simon-Says (`mid2loop.py`).
- **[Solução de Problemas & Personalização](pt-br/solucao-de-problemas-e-personalizacao.md)** — `LOG_LEVEL=DEBUG`, reset de estado YAML, `palette.yaml`, dicas de áudio/Pi, teclados MIDI externos e peculiaridades conhecidas.
- **[Vídeos, Palestras & Recursos](pt-br/recursos.md)** — História do projeto, guia dos vídeos no YouTube, slides, palestras e link para `DESIGN.md`.

---

## Regenerating the PDFs / Regerando os PDFs

The PDFs are built from the Markdown guides and custom SVG Launchpad diagrams using `pandoc` and headless `chromium`:

```bash
# Build all 10 PDFs (EN + PT-BR: User Manual, Kids Guide, and Kids Music Theory Quest)
python3 scripts/build_all_pdfs.py

# Or build individual editions:
python3 scripts/build_pdfs.py             # EN User Manual + Quick Reference Poster
python3 scripts/build_pdfs_ptbr.py        # PT-BR Manual do Usuário + Pôster de Referência Rápida
python3 scripts/build_pdfs_kids_en.py     # EN Kids Musical Guide + Kids Poster
python3 scripts/build_pdfs_kids_ptbr.py   # PT-BR Guia Infantil + Pôster Infantil
python3 scripts/build_pdfs_theory_kids.py # EN + PT-BR Music Theory Quest for 10-Year-Olds
```

---

## Credits / Créditos

- **Griode** software & original concept by **Jérôme Petazzoni** ([github.com/jpetazzo/griode](https://github.com/jpetazzo/griode)).
- Original PyCon 2019 poster by Jérôme Petazzoni, redesigned by Elodie Trinh.
