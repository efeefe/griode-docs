# Griode User Documentation (English)

Welcome to the complete user documentation for **Griode** (*Grid + Diode*) — an open-source, plug-and-play musical instrument written in Python that turns a Novation Launchpad (or similar MIDI grid controller) and a Linux computer or Raspberry Pi into a standalone synthesizer, arpeggiator, looper, and step sequencer.

> **Designed for everyone — including not-yet-musicians.**
> You don't need a laptop running a commercial DAW or formal music theory training to make music with Griode. Pick a scale, choose a sound, and jam.

*(Prefere ler em Português Brasileiro? Veja **[pt-br/README.md](../pt-br/README.md)**!)*

---

## Printable PDF Editions (English)

### Complete User Manual Edition
- **[Griode User Manual (PDF)](../pdf/Griode-User-Manual.pdf)** — Complete illustrated A4 manual with cover page, table of contents, and full-color Launchpad diagrams.
- **[Griode Quick Reference Poster (PDF)](../pdf/Griode-Quick-Reference-Poster.pdf)** — Printable 2-page A4 landscape visual desk reference / poster to keep next to your Launchpad.

### Kids & Beginners Edition (~10 years old)
- **[Griode Music Theory Quest for Kids (PDF)](../pdf/Griode-Music-Theory-for-Kids.pdf)** — Focused 8-level game method teaching basic music theory (pitch, rhythm, scales, intervals, triangle chords & song form) for easily distracted 10-year-olds — using only 1 piano sound!
- **[Griode Kids Musical Guide (PDF)](../pdf/Griode-Kids-Guide.pdf)** — Playful illustrated booklet with 8 hands-on musical missions and colorful Launchpad art (no music theory required).
- **[Griode Kids Reference Poster (PDF)](../pdf/Griode-Kids-Poster.pdf)** — Printable 2-page A4 landscape visual desk poster written for young explorers.

*(To regenerate all PDFs after editing, run `python3 scripts/build_all_pdfs.py`, or run any individual script in `scripts/`.)*

---

## Kids & Beginners Guides (Markdown)

- **[Music Theory Quest for 10-Year-Olds](music-theory-for-kids.md)** — Distraction-friendly 8-level curriculum teaching the fundamentals of music theory (pitch, half/whole steps, octaves, pulse & rests, scales, major/minor moods, intervals, chords & 4-chord songwriting) with 1 piano sound and 10-minute games.
- **[Musical Guide for Young Explorers](kids-guide.md)** — 8 fun missions without music theory: Glowing Grid, Magic No-Wrong-Notes Mode, Music Moods, Instrument Shop & Drums, 16-Color Band, Rhythm Robot, Glue Button, Song Recorder & Beat Factory, Simon Says Game, Volume/Effects & Speed (+ note for parents & teachers).
- **[Kids 1-Page Quick Reference](kids-quick-reference.md)** — One-page kid-friendly summary of every menu and the coolest tricks.

---

## Complete User Manual Map (Markdown)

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

- **Playing with kids or total beginners?** Start with the **[Musical Guide for Young Explorers](kids-guide.md)**!
- **Brand new to Griode?** Start with [Getting Started & Installation](getting-started.md), then skim [Core Concepts & Navigation](concepts-and-navigation.md).
- **Already running Griode and ready to play?** Jump straight to the [Quick Reference Cheat Sheet](quick-reference.md) or [Playing Notes, Scales & Drumkits](playing-and-scales.md).
- **Want to build 80s basslines or generative melodies?** Head to [Arpeggiator & Riff Maker](arpeggiator.md).
- **Want to record loops or make drum beats?** Check out [Looper, Step Sequencer & Learn Mode](looper-and-sequencer.md).
- **Setting up a headless Raspberry Pi box?** See the [systemd & audio sections](getting-started.md#starting-automatically-on-boot-raspberry-pi--linux) and [Troubleshooting & Customization](troubleshooting-and-customization.md).
