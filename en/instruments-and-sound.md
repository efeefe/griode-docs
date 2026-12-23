# Instruments, Latch, Mixer & Tempo

This guide covers everything in **Menu 3** (`DEVICE` / `USER 2` / `7` — Instrument Picker and Latch; the Arpeggiator has its own dedicated [Arpeggiator & Riff Maker](arpeggiator.md) guide) and **Menu 4** (`USER` / `MIXER` / `8` — Color Picker, Mixer Faders, and Tempo/BPM).

---

## Instrument Picker (`M3` → 1st Screen)

Press **`M3`** (`DEVICE` / `USER 2` / `7`) to open the **Instrument Picker** for your current MIDI channel.

### Visual Layout

The grid is split into two zones: the **top 5 rows** select the instrument, and the **bottom 3 rows** give you a live mini-keyboard so you can audition sounds immediately without switching screens!

```text
Row 8 (Rose):         [SF0 Mel][SF1 Mel][SF0 Drm][SF1 Drm] .   .   .   .   ← SoundFont & Melodic/Drumkit
Row 7 (Amber-Yellow): [  1  ] [  2  ] [  3  ] [  4  ] [  5  ] [  6  ] [  7  ] [  8  ] ← GM Families 1–8
Row 6 (Amber-Yellow): [  9  ] [ 10  ] [ 11  ] [ 12  ] [ 13  ] [ 14  ] [ 15  ] [ 16  ] ← GM Families 9–16
Row 5 (Lime-Green):   [  1  ] [  2  ] [  3  ] [  4  ] [  5  ] [  6  ] [  7  ] [  8  ] ← Individual Instrument
Row 4 (Cyan-Sky):     [ V1  ] [ V2  ] [ V3  ]  .       .       .       .       .      ← Variation / Bank
Row 3 (Test Grid):    [   Bottom 3 rows of your current Note Picker / Drumkit   ]
Row 2 (Test Grid):    [   Tap pads here to hear the sound immediately!          ]
Row 1 (Test Grid):    [                                                         ]
```

The currently selected pad in each of Rows 8, 7/6, 5, and 4 glows **bright pink**.

### How Each Row Works

1. **Row 8 — SoundFont & Melodic / Drumkit Selector:**
   Griode automatically separates every loaded SoundFont into its **melodic** presets (banks `< 100`) and **drumkit** presets (banks `>= 100`, e.g., GM bank 128).
   - **With 1 GM SoundFont (`0.sf2`):** 2 pads light up → Col 1 = `0.sf2` Melodic, Col 2 = `0.sf2` Drumkits.
   - **With 2 GM SoundFonts (`0.sf2`, `1.sf2` — default from `download-soundfonts.sh`):** 4 pads light up →
     - Col 1 = `0.sf2` Melodic (GeneralUser GS)
     - Col 2 = `1.sf2` Melodic (FluidR3_GM)
     - Col 3 = `0.sf2` Drumkits (GeneralUser GS)
     - Col 4 = `1.sf2` Drumkits (FluidR3_GM)
   - Switching to a drumkit pad automatically switches your Note Picker to Drumkit mode!
2. **Rows 7 & 6 — Instrument Family (16 General MIDI Families):**
   General MIDI organizes its 128 melodic instruments into **16 families of 8 instruments each**:

   | Row 7 (Col 1–8) | Family | Row 6 (Col 1–8) | Family |
   | :---: | :--- | :---: | :--- |
   | **Col 1** | **Piano** (Acoustic, Bright, Electric, Honky-tonk, Harpsichord, Clavinet) | **Col 1** | **Reed** (Saxes, Oboe, English Horn, Bassoon, Clarinet) |
   | **Col 2** | **Chromatic Percussion** (Celesta, Glockenspiel, Music Box, Vibraphone, Marimba, Xylophone) | **Col 2** | **Pipe** (Piccolo, Flute, Recorder, Pan Flute, Bottle, Shakuhachi, Whistle, Ocarina) |
   | **Col 3** | **Organ** (Drawbar, Percussive, Rock, Church, Reed, Accordion, Harmonica) | **Col 3** | **Synth Lead** (Square, Sawtooth, Calliope, Chiff, Charang, Voice, Fifths, Bass+Lead) |
   | **Col 4** | **Guitar** (Nylon, Steel, Jazz, Clean, Muted, Overdriven, Distortion, Harmonics) | **Col 4** | **Synth Pad** (New Age, Warm, Polysynth, Choir, Bowed, Metallic, Halo, Sweep) |
   | **Col 5** | **Bass** (Acoustic, Finger, Pick, Fretless, Slap 1/2, Synth Bass 1/2) | **Col 5** | **Synth Effects** (Rain, Soundtrack, Crystal, Atmosphere, Brightness, Goblins, Echoes, Sci-Fi) |
   | **Col 6** | **Strings** (Violin, Viola, Cello, Contrabass, Tremolo, Pizzicato, Harp, Timpani) | **Col 6** | **Ethnic** (Sitar, Banjo, Shamisen, Koto, Kalimba, Bagpipe, Fiddle, Shanai) |
   | **Col 7** | **Ensemble** (String Ensembles, Synth Strings, Choir Aahs, Voice Oohs, Synth Choir, Orch Hit) | **Col 7** | **Percussive** (Tinkle Bell, Agogo, Steel Drums, Woodblock, Taiko, Melodic Tom, Synth Drum) |
   | **Col 8** | **Brass** (Trumpet, Trombone, Tuba, Muted Trumpet, French Horn, Brass Section, Synth Brass) | **Col 8** | **Sound Effects** (Fret Noise, Breath, Seashore, Bird, Telephone, Helicopter, Applause, Gunshot) |

   *(When a drumkit SoundFont bank is selected on Row 8, only the families/programs containing drum kits exist — if you tap an empty slot, Griode falls back to the first available kit.)*
3. **Row 5 — Individual Instrument (1–8):**
   Selects which of the 8 instruments within the chosen family is active. (For example, Row 7 Col 5 = Bass, then Row 5 Col 7 or Col 8 = Synth Bass 1 / Synth Bass 2!)
4. **Row 4 — Variation / Bank:**
   Many SoundFonts (like GeneralUser GS) include multiple bank variations for certain instruments or drumkits. If more than one pad lights up in cyan on Row 4, tap them to explore alternate variations.
5. **Rows 1–3 — Live Audition Zone:**
   Play notes right here to hear your selected instrument without leaving the picker!

### Arrow Controls on the Instrument Picker

| Button | Action |
| :---: | :--- |
| **`◀` (`LEFT`)** | Switch to the **previous MIDI channel** (down to Ch 1). Lights up in the previous channel's color. |
| **`▶` (`RIGHT`)** | Switch to the **next MIDI channel** (up to Ch 16). Lights up in the next channel's color. |
| **`▲` (`UP`)** | Step to the **previous instrument** sequentially across all loaded instruments (wraps around). |
| **`▼` (`DOWN`)** | Step to the **next instrument** sequentially across all loaded instruments (wraps around). |

*(Tip: If you have a terminal open running Griode, each instrument change logs its exact bank, program, and name, e.g. `Channel 0 switching to instrument B1000 P38: Synth Bass 1`.)*

---

## Latch (`M3` → 3rd Screen)

**Latch** acts like a hands-free toggle sustain pedal for the current channel — and becomes especially magical when paired with the **Arpeggiator**!

To open Latch:
1. Press **`M3`** (`DEVICE` / `USER 2` / `7`) → Instrument Picker.
2. Press **`M3`** again → Arpeggiator.
3. Press **`M3`** a third time → **Latch**.

```text
Row 8:  .    .    .    .    .    .    .    .
Row 7:  .  [ON]   .    .    .    .    .    .   ← Tap (Row 7, Col 2) to toggle Latch
Rows 1–6: (dark)
```

- **Rose** = Latch OFF · **Bright Pink** = Latch ON.
- **When Latch is ON:**
  - Press a pad on the Note Picker → the note **stays held** even after you lift your finger!
  - Press the **same note again** → releases that note.
  - Because Latch sits right before the Arpeggiator in the DeviceChain (`Looper → Latch → Arpeggiator → Synth`), you can latch a chord or drone on Channel 1, leave your hands completely free, and switch to Channel 2 to solo over it!
- **Turning Latch OFF:** Automatically sends note-off for every latched note on that channel so nothing gets stuck.

---

## Mixer Faders (`M4` → 2nd Screen)

Griode includes a 16-channel mixer for **Volume**, **Chorus**, and **Reverb** (mapped to FluidSynth MIDI CCs `7`, `91`, and `93`).

To open the Mixer Faders:
1. Press **`M4`** (`USER` / `MIXER` / `8`) → Color Picker.
2. Press **`M4`** again → **Mixer Faders**.

### Visual Layout

Each column represents one MIDI channel, drawn as an 8-level vertical bar graph in that channel's color:

```text
Row 8 (127):  .    .   [█]   .    .    .    .    .
Row 7 (108):  .   [█]  [█]   .    .    .    .    .
Row 6  (90): [█]  [█]  [█]  [█]   .    .    .    .
Row 5  (72): [█]  [█]  [█]  [█]   .    .    .    .
Row 4  (54): [█]  [█]  [█]  [█]  [█]   .    .    .
Row 3  (36): [█]  [█]  [█]  [█]  [█]  [█]   .    .
Row 2  (18): [█]  [█]  [█]  [█]  [█]  [█]  [█]   .
Row 1   (0): [█]  [█]  [█]  [█]  [█]  [█]  [█]  [█]
             Ch1  Ch2  Ch3  Ch4  Ch5  Ch6  Ch7  Ch8   (press ▶ for Ch 9–16)
```

Tap any pad in a column to set that channel's level (Row 1 = `0` / muted, Row 8 = `127` / maximum; defaults are Volume = `96`, Chorus = `0`, Reverb = `0`).

### Arrow Controls on Mixer Faders

| Button | Action |
| :---: | :--- |
| **`◀` (`LEFT`)** | Show **Channels 1–8** |
| **`▶` (`RIGHT`)** | Show **Channels 9–16** |
| **`▲` (`UP`)** | Move up one effect page: `Reverb → Chorus → Volume` |
| **`▼` (`DOWN`)** | Move down one effect page: `Volume → Chorus → Reverb` |

> **Known Quirk:** Currently, `mixer.py` does not guard against stepping past the top or bottom page. Avoid pressing `▲` while already on **Volume** or `▼` while already on **Reverb** (it will raise an unhandled `ValueError` in the MIDI callback).

---

## Tempo / BPM Setter (`M4` → 3rd Screen)

The global tempo controls the **Arpeggiator**, **Looper**, **Step Sequencer**, and the Launchpad Pro's **visual metronome** (default: **120 BPM**, range: **50–199 BPM**).

To open Tempo:
1. Press **`M4`** (`USER` / `MIXER` / `8`) until you see large glowing digits (3rd screen in Menu 4).

```text
Rows 3–7:  Large 2- or 3-digit BPM readout
           (Hundreds = Red, Tens = White, Ones = Blue)

Row 1:     [-10]   .   [ -1]   .     .   [ +1]   .   [+10]
           Col 1       Col 3             Col 6       Col 8
```

Tap the 4 pink pads on **Row 1** to adjust tempo:
- **Col 1:** −10 BPM
- **Col 3:** −1 BPM
- **Col 6:** +1 BPM
- **Col 8:** +10 BPM

---

## Color Picker (`M4` → 1st Screen)

The first screen in Menu 4 displays a rainbow grid of raw Launchpad LED color indices (`0` through `63`, starting at bottom-left `(1,1)` = `0` up to top-right `(8,8)` = `63`).

Pressing any pad prints `Color #<N>` to the terminal console — handy if you want to customize [`palette.yaml`](https://github.com/jpetazzo/griode/blob/master/palette.yaml) and preview how each color actually looks on your hardware LEDs.

---

**Next:** Unlock 80s basslines and generative melodies in [Arpeggiator & Riff Maker](arpeggiator.md).
