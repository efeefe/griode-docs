# Griode Documentation / Documentação do Griode

Complete, illustrated user documentation for **[Griode](https://github.com/jpetazzo/griode)** (*Grid + Diode*) — the open-source musical instrument written in Python by Jérôme Petazzoni that turns a Novation Launchpad and a Linux computer or Raspberry Pi into a standalone synthesizer, arpeggiator, looper, and step sequencer.

Documentação completa e ilustrada do **[Griode](https://github.com/jpetazzo/griode)**, disponível em **Inglês** (manual técnico completo) e **Português Brasileiro** (edição lúdica voltada a crianças de ~10 anos e iniciantes sem teoria musical).

---

## PDFs Ilustrados / Illustrated Printable PDFs

| Edição / Edition | Idioma / Language | Arquivo / File |
| :--- | :---: | :--- |
| **Guia Musical Infantil** *(8 missões divertidas, sem teoria musical)* | PT-BR | [`pdf/Griode-Guia-Infantil.pdf`](pdf/Griode-Guia-Infantil.pdf) |
| **Pôster Musical Infantil** *(2 folhas A4 paisagem para mesa)* | PT-BR | [`pdf/Griode-Poster-Infantil.pdf`](pdf/Griode-Poster-Infantil.pdf) |
| **Complete User Manual** *(full illustrated A4 manual)* | EN | [`pdf/Griode-User-Manual.pdf`](pdf/Griode-User-Manual.pdf) |
| **Quick Reference Poster** *(2-page A4 landscape cheat sheet)* | EN | [`pdf/Griode-Quick-Reference-Poster.pdf`](pdf/Griode-Quick-Reference-Poster.pdf) |

---

## Português Brasileiro — Edição Infantil & Iniciantes (`pt-br/`)

Feito especialmente para crianças (~10 anos) e iniciantes que querem explorar o Launchpad **sem precisar de teoria musical**:

- **[Guia Completo para Jovens Exploradores](pt-br/README.md)** — 8 missões práticas: Tabuleiro Luminoso, Modo Mágico Sem Errar, Climas da Música, Loja de Instrumentos & Bateria, Banda de 16 Cores, Robô do Ritmo, Botão Cola, Gravador & Fábrica de Batidas, Jogo do Genius, Volume/Efeitos e Velocidade (+ recado para pais e professores).
- **[Resumo Rápido de 1 Página](pt-br/guia-rapido.md)** — Consulta rápida de todos os botões e truques mais legais.

---

## English — Complete User Manual (`en/`)

Comprehensive documentation verified directly against the [Griode source code](https://github.com/jpetazzo/griode):

- **[Documentation Hub](en/README.md)**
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

## Regenerating the PDFs / Regerando os PDFs

The PDFs are built from the Markdown guides and custom SVG Launchpad diagrams using `pandoc` and headless `chromium`:

```bash
# English User Manual + Quick Reference Poster
python3 scripts/build_pdfs.py

# Portuguese Kids Guide + Kids Poster
python3 scripts/build_pdfs_kids_ptbr.py
```

---

## Credits / Créditos

- **Griode** software & original concept by **Jérôme Petazzoni** ([github.com/jpetazzo/griode](https://github.com/jpetazzo/griode)).
- Original PyCon 2019 poster by Jérôme Petazzoni, redesigned by Elodie Trinh.
