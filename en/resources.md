# Videos, Talks & Resources

Griode was created by **Jérôme Petazzoni** (`@jpetazzo`) during his 2018 sabbatical. It started on January 2, 2018, when Jérôme wanted his young nephews (aged 5 and 8) to be able to play music on a Novation Launchpad without needing an expensive laptop or complex commercial DAW software — just a plug-and-play Raspberry Pi box that anyone (including "not-yet-musicians") could pick up and enjoy.

---

## YouTube Tutorial & Demo Playlist

Watch all 4 short hands-on videos in the **[Griode YouTube Playlist](https://www.youtube.com/playlist?list=PLBAFXs0YjviK9PzKnr3MDsRU6YAJgeH1K)**:

| # | Video | What It Covers |
| :---: | :--- | :--- |
| **1** | **[Griode 1: making a musical instrument written in Python](https://www.youtube.com/watch?v=IkKDVlW2WPk)** | Project introduction: plugging a Novation Launchpad into a Raspberry Pi + portable speaker, playing piano & guitar sounds without a laptop or DAW. |
| **2** | **[Griode 2: improvising in any scale, without knowing the notes!](https://www.youtube.com/watch?v=X6YOCXFa78E)** | Switching from Chromatic to Diatonic mode, changing keys and scales in the Scale Picker (e.g., E Minor), and improvising with zero wrong notes. |
| **3** | **[Griode 3: switch sounds with the instrument picker](https://www.youtube.com/watch?v=c-JjqevV-lg)** | Using FluidSynth and SoundFonts with the Instrument Picker (demonstrated with two Launchpads side-by-side) to dial in an 80s synth bass sound. |
| **4** | **[Griode 4: the arpeggiator](https://www.youtube.com/watch?v=pRFFJKflDMU)** | Enabling the Arpeggiator, adjusting pattern length, and programming octave leaps on the Motif page to play iconic 80s basslines effortlessly. |

---

## Presentation Slides & Talks

- **[Presentation Slides (Google Slides)](https://docs.google.com/presentation/d/1G0bdcSyqqoCiD4dK7tq6PZsoMaM_VVexx_n8m4kSYYE/edit#slide=id.p)** — *"Griode: a music instrument for everyone"*: the backstory, event & gridget architecture, live demos (scales, riff maker, looper, step sequencer, Simon-Says learn mode), lessons learned, and future ideas.

### Talks & Presentations

- **Berlin Hack&Tell #61 ("Revolutionary May Hacks")** at c-base, Berlin — May 2018 *(voted Hack of the Month!)*
- **Linux Technologies Berlin** — July 2018 ([Meetup archive](https://www.meetup.com/linux-technologies-berlin/events/252302070/))
- **Python Users Berlin (PUB)** — April 2019 ([Meetup archive](https://www.meetup.com/Python-Users-Berlin-PUB/events/258989401/))
- **PyCon 2019** (Cleveland, Ohio) — May 2019: Interactive poster session *"Griode: the musical instrument for not-yet-musicians"*.

### Reference Poster & Cheat Sheet

The original PyCon 2019 reference poster was created by Jérôme Petazzoni and redesigned by [Elodie Trinh](https://twitter.com/mintismycolor) to explain how to switch instruments and modes at a glance. *(Note: the original Google Drive link previously in `README.md` currently returns HTTP 404; for a complete, up-to-date visual reference covering every menu, layout, and button, see our **[Quick Reference Cheat Sheet](quick-reference.md)**.)*

---

## Developer Documentation & Source Code

Interested in how Griode works internally or adding support for a new MIDI controller or gridget?

- **[`DESIGN.md`](https://github.com/jpetazzo/griode/blob/master/DESIGN.md)** — Internal architecture overview: gridgets, `Surface` / `MaskedSurface` framebuffers, message flow (`input → looper → devicechains → latch → arpeggiator → synth`), and data model.
- **Repository:** [github.com/jpetazzo/griode](https://github.com/jpetazzo/griode)
