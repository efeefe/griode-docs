# Griode Quick Reference Cheat Sheet

Keep this single-page visual guide next to your Launchpad while playing.

> **Coordinate Convention:** In every diagram below, **Row 8** is the top row of pads, **Row 1** is the bottom row, **Col 1** is the left edge, and **Col 8** is the right edge.

---

## 1. Top Row Round Buttons

Griode uses only the **8 round buttons along the top edge** of your Launchpad:

```text
  [  ▲  ] [  ▼  ] [  ◀  ] [  ▶  ]   [  M1  ] [  M2  ] [  M3  ] [  M4  ]
   UP      DOWN    LEFT    RIGHT     MENU 1   MENU 2   MENU 3   MENU 4
```

| Model | `▲` `▼` `◀` `▶` | `M1` (`BUTTON_1`) | `M2` (`BUTTON_2`) | `M3` (`BUTTON_3`) | `M4` (`BUTTON_4`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Launchpad Pro** | ▲ ▼ ◀ ▶ | `SESSION` | `NOTE` | `DEVICE` | `USER` |
| **Launchpad MK2 / S** | ▲ ▼ ◀ ▶ | `SESSION` | `USER 1` | `USER 2` | `MIXER` |
| **Launchpad Mini** | `1` `2` `3` `4` | `5` | `6` | `7` | `8` |

- **Press a different menu button (`M1`–`M4`)**: switch to that menu (active menu = **bright pink**, others = **pale pink/rose**).
- **Press the *active* menu button again**: cycle to the next gridget (screen) inside that menu.

---

## 2. The 4 Menus at a Glance

| Menu Button | Gridgets (press repeatedly to cycle) | Arrow Buttons (`▲` `▼` `◀` `▶`) |
| :--- | :--- | :--- |
| **`M1` — Session / 5** | 1. **Loop Controller** *(hold pad > 1 s → Loop Editor → `▼` Step Sequencer)*<br>2. **Scale Picker** | Loop Controller: `▲` Play mode · `▼` Rec mode · `◀` Rewind *(or Delete held pad)* · `▶` Play/Pause<br>Scale Picker: *(unused)* |
| **`M2` — Note / User 1 / 6** *(default at startup)* | **Note Picker** — press `M2` again to cycle layouts:<br>• Melodic: **Chromatic** → **Diatonic** → **Magic Tone (Tonnetz)**<br>• Drumkit: **4×8 Kit** → **4×4 Kit** | `▲` / `▼` Transpose ±1 octave<br>`◀` / `▶` Transpose ±1 semitone |
| **`M3` — Device / User 2 / 7** | 1. **Instrument Picker**<br>2. **Arpeggiator** *(3 pages: `▲`/`▼`)*<br>3. **Latch** | Instrument Picker: `◀`/`▶` Switch MIDI channel (1–16) · `▲`/`▼` Prev/Next instrument<br>Arpeggiator: `▲`/`▼` Switch page · `◀`/`▶` Scroll steps |
| **`M4` — User / Mixer / 8** | 1. **Color Picker** (palette test)<br>2. **Mixer Faders** (Volume / Chorus / Reverb)<br>3. **Tempo (BPM)** | Mixer Faders: `▲`/`▼` Volume ↔ Chorus ↔ Reverb · `◀` Ch 1–8 · `▶` Ch 9–16<br>BPM / Color Picker: *(unused)* |

---

## 3. Grid Layouts Cheat Sheet

### `M2`: Note Picker (Default Screen)

- **Chromatic** (isomorphic 4ths): +1 semitone right, +5 semitones up (like a guitar/bass).
  - **Channel color** = Scale root · **Grey** = In scale · **Off** = Out of scale · **Bright pink** = Played by you · **Rose** = Played by looper/other grid.
- **Diatonic** ("no wrong notes!"): Only in-scale notes! +1 scale degree right, +3 scale degrees up.
- **Magic Tone (Tonnetz)**: +4 semitones (major 3rd) up, alternating +7 / −5 semitones right — adjacent triangles form major and minor chords.
- **Drumkit**: Automatically activated when you pick a drumkit instrument (`4×8` or `4×4` on the bottom 4 rows).

---

### `M1` → 2nd Screen: Scale Picker

```text
Row 8:  [C#][D#][  ][F#][G#][A#][  ][  ]   ← Root key (black keys)
Row 7:  [C ][D ][E ][F ][G ][A ][B ][  ]   ← Root key (white keys)
Row 6:  [  ][  ][  ][  ][  ][  ][  ][  ]
Row 5:  [b2][b3][  ][b5][b6][b7][  ][  ]   ← Toggle custom scale intervals (black)
Row 4:  [1 ][2 ][3 ][4 ][5 ][6 ][7 ][▶!]   ← Toggle intervals (white) · Col 8 = Audition scale
Row 3:  [  ][  ][  ][  ][  ][  ][  ][  ]
Row 2:  [Maj][Dor][Phr][Lyd][Mix][Aeo][Loc][ ]  ← 7 Greek modes
Row 1:  [Min][Ara][HM ][Hun][Fre][Blu][   ][ ]  ← Harmonic Minor, Arabic, Hung.Min, Hung., Freygish, Blues
```

---

### `M3` → 1st Screen: Instrument Picker

```text
Row 8:  [SF0 Mel][SF1 Mel][SF0 Drm][SF1 Drm]... ← SoundFont + Melodic / Drumkit
Row 7:  [Pno][CPrc][Org][Gtr][Bas][Str][Ens][Brs] ← GM Families 1–8
Row 6:  [Red][Pip][SLd][SPd][SFx][Eth][Prc][SFX] ← GM Families 9–16
Row 5:  [ 1 ][ 2 ][ 3 ][ 4 ][ 5 ][ 6 ][ 7 ][ 8 ] ← Individual instrument in family
Row 4:  [V1 ][V2 ][V3 ]...                       ← Variations / Banks (when available)
Row 3:  [   Live test keyboard (bottom 3 rows)  ]
Row 2:  [   Live test keyboard (bottom 3 rows)  ]
Row 1:  [   Live test keyboard (bottom 3 rows)  ]
```
*Arrows:* `◀` / `▶` = change MIDI channel (1–16) · `▲` / `▼` = previous / next instrument.

---

### `M3` → 2nd Screen: Arpeggiator (`▲` / `▼` switches between 3 pages)

**Page 1 — `ARPSETUP` (`▲` from default):**
```text
Row 8:  [ON] .   .   .   .   .   .   .     ← (8,1) Enable / Disable Arpeggiator
Row 7:   .   .   .   .   .   .   .   .
Row 6:  [1st][Lst][Asc][Dsc][Bnc] .  .  .  ← Note Order
Row 5:   .   .   .   .   .   .   .   .
Row 4:  [Off][Scl][Buf]  .   .   .   .  .  ← Motif Mode (Off=Octaves, Scale=Riff Maker, Buffer)
Row 3:   .   .   .   .   .   .   .   .
Row 2:  [1st][Lst][Low][Hi ][Nxt] .  .  .  ← Scale Root Key (for Scale Motif Mode)
Row 1:  [1/4][2/3][1/8][8T][1/16][16T][32][32T] ← Speed/Interval (unlit pads! Col 5 = default 1/16)
```

**Page 2 — `VELOGATE` *(default screen)*:**
```text
Rows 5–8:  Velocity per step (1 = softest on Row 5, 4 = loudest on Row 8)
Rows 2–4:  Gate / note length per step (1 = short on Row 2, 3 = full on Row 4)
Row 1:     Pattern length & playhead (tap any column to set length; ◀ / ▶ scroll)
```

**Page 3 — `MOTIF` (`▼` from default):**
```text
Rows 1–8:  Toggle motif steps/harmonies per column (Row 1 = root/0 … Row 8 = +7)
           Empty column = rest · Multiple lit pads in one column = chord/harmony
```

---

### `M3` → 3rd Screen: Latch

- Tap **(Row 7, Col 2)** to toggle Latch ON (bright pink) / OFF (rose).
- When ON, tapping a note latches it ON; tapping the same note again turns it OFF. Turning Latch OFF releases all held notes.

---

### `M1` → 1st Screen: Loop Controller

- **Arrows:** `▲` = Play mode · `▼` = Record mode · `◀` = Rewind (or **hold pad + `◀`** = Delete loop) · `▶` = Play / Pause.
- **Short tap (< 1 s):**
  - In `REC` (`▼`): arm/disarm pad for recording (fast blink).
  - In `PLAY` (`▲`): arm/disarm pad for playback (slow blink).
  - Initial default (`LEARN`): launch Simon-Says Teacher mode on an existing loop.
- **Long press (> 1 s):** open **Loop Editor** (tap pink start/end markers to trim; `▲` back, `▼` Step Sequencer).
- **Step Sequencer:** Bottom 4 rows pick note/drum; top 4 rows = 32 eighth-note steps (4 bars). `▲` back to Loop Editor.

---

### `M4` → 2nd & 3rd Screens: Mixer Faders & Tempo (BPM)

- **Mixer Faders:** 8 vertical faders (Row 1 = 0, Row 8 = 127). `◀` = Channels 1–8, `▶` = Channels 9–16. `▲` / `▼` switches between **Volume** → **Chorus** → **Reverb**.
- **Tempo (BPM):** Big 2- or 3-digit LED display (50–199 BPM). Bottom row controls:
  ```text
  Row 1:  [-10] [   ] [ -1] [   ] [   ] [ +1] [   ] [+10]
           Col 1       Col 3             Col 6       Col 8
  ```

---

### MIDI Channel Color Reference (RGB Launchpads)

| Channels 1–8 (Bright) | Color | Channels 9–16 (Dim) | Color |
| :--- | :--- | :--- | :--- |
| **Ch 1** (default) | Bright Red | **Ch 9** | Dim Red |
| **Ch 2** | Bright Amber | **Ch 10** | Dim Amber |
| **Ch 3** | Bright Yellow | **Ch 11** | Dim Yellow |
| **Ch 4** | Bright Green | **Ch 12** | Dim Green |
| **Ch 5** | Bright Sky Blue | **Ch 13** | Dim Sky Blue |
| **Ch 6** | Bright Blue | **Ch 14** | Dim Blue |
| **Ch 7** | Bright Orchid | **Ch 15** | Dim Orchid |
| **Ch 8** | Bright Magenta | **Ch 16** | Dim Magenta |
