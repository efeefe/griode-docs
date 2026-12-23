# Griode User Documentation

Welcome to the complete user manual for **Griode** (*Grid + Diode*) — an open-source, plug-and-play musical instrument written in Python that turns a Novation Launchpad (or similar MIDI grid controller) and a Linux computer or Raspberry Pi into a standalone synthesizer, arpeggiator, looper, and step sequencer.

> **Designed for everyone — including not-yet-musicians.**
> You don't need a laptop running a commercial DAW or formal music theory training to make music with Griode. Pick a scale, choose a sound, and jam.

---

## Printable PDF Editions

- **[Griode User Manual (PDF)](../pdf/Griode-User-Manual.pdf)** — Complete illustrated A4 manual with cover page, table of contents, and full-color Launchpad diagrams.
- **[Griode Quick Reference Poster (PDF)](../pdf/Griode-Quick-Reference-Poster.pdf)** — Printable 2-page A4 landscape visual desk reference / poster to keep next to your Launchpad.
- **Edição Infantil em Português (para crianças ~10 anos, sem teoria musical):**
  - **[Guia Musical Infantil (PDF)](../pdf/Griode-Guia-Infantil.pdf)** & **[Pôster Infantil (PDF)](../pdf/Griode-Poster-Infantil.pdf)**
  - Versão Markdown: [pt-br/README.md](../pt-br/README.md) · [Resumo Rápido](../pt-br/guia-rapido.md)

*(To regenerate the PDFs after editing, run `python3 scripts/build_pdfs.py` or `python3 scripts/build_pdfs_kids_ptbr.py`.)*

---

## Documentation Map

| Guide | What You'll Learn |
| :--- | :--- |
| **[Quick Reference Cheat Sheet](quick-reference.md)** | One-page visual map of every menu, button, and 8×8 grid layout — keep this open while playing! |
| **[Getting Started & Installation](getting-started.md)** | Hardware requirements, Debian/Ubuntu & Raspberry Pi setup, SoundFonts, auto-boot with systemd, and USB audio configuration. |
| **[Core Concepts & Navigation](concepts-and-navigation.md)** | Pads vs. round buttons, gridgets, the 4-menu system, 16 MIDI channels, color palettes (RGB vs. RG), multi-controller jamming, and persistence. |
| **[Playing Notes, Scales & Drumkits](playing-and-scales.md)** | Chromatic, Diatonic, and Tonnetz (Magic Tone) keyboards; Drumkit layouts; and the Scale Picker (keys, custom scales, Greek modes, and exotic scales). |
| **[Instruments, Latch, Mixer & Tempo](instruments-and-sound.md)** | Selecting SoundFonts and General MIDI instruments, auditioning sounds, Latch (hold) mode, Volume/Chorus/Reverb faders, BPM Setter, and Color Picker. |
| **[Arpeggiator & Riff Maker](arpeggiator.md)** | Mastering the 3-page Arpeggiator: note orders, speed, velocity & gate patterns, melodic motifs, and step-by-step 80s synth bass & generative riff recipes. |
| **[Looper, Step Sequencer & Learn Mode](looper-and-sequencer.md)** | Recording and playing loops, trimming loops in the Loop Editor, programming drum beats in the Step Sequencer, and learning songs with Simon-Says Teacher mode. |
| **[Troubleshooting & Customization](troubleshooting-and-customization.md)** | Debugging logs, resetting YAML state, customizing `palette.yaml`, audio & Raspberry Pi tips, adding MIDI keyboards, and known quirks. |
| **[Videos, Talks & Resources](resources.md)** | Jérôme Petazzoni's story, guided index to the YouTube tutorial series, presentation slides, talks, and developer internals (`DESIGN.md`). |

---

## Where Should I Start?

- **Brand new to Griode?** Start with [Getting Started & Installation](getting-started.md), then skim [Core Concepts & Navigation](concepts-and-navigation.md).
- **Already running Griode and ready to play?** Jump straight to the [Quick Reference Cheat Sheet](quick-reference.md) or [Playing Notes, Scales & Drumkits](playing-and-scales.md).
- **Want to build 80s basslines or generative melodies?** Head to [Arpeggiator & Riff Maker](arpeggiator.md).
- **Want to record loops or make drum beats?** Check out [Looper, Step Sequencer & Learn Mode](looper-and-sequencer.md).
- **Setting up a headless Raspberry Pi box?** See the [systemd & audio sections](getting-started.md#starting-automatically-on-boot-raspberry-pi--linux) and [Troubleshooting & Customization](troubleshooting-and-customization.md).
