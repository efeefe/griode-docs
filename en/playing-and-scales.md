# Playing Notes, Scales & Drumkits

When Griode starts, it opens directly on the **Note Picker** (`M2`: `NOTE` / `USER 1` / `6`) in **C Major** on **Channel 1**. This guide covers all keyboard layouts, drumkit pads, and the **Scale Picker**.

---

## The Note Picker (`M2`)

### Color Legend (Melodic Modes)

| Pad Color (RGB) | Meaning |
| :--- | :--- |
| **Channel Color** *(e.g. Red on Ch 1)* | **Root note** of the current key/scale (e.g., all `C` notes in C Major). |
| **Grey / White** | Other notes **in the current scale** (like white keys on a piano in C Major). |
| **Off (Black)** | Notes **outside the current scale** (still playable in Chromatic and Magic Tone modes!). |
| **Bright Pink** | Note currently being **played by you** (all pads sharing that pitch light up together!). |
| **Pale Pink / Rose** | Note currently being played on this channel by the **Looper** or **another connected controller**. |

### Arrow Controls on the Note Picker

The four arrow buttons glow in the active channel's color and transpose the grid:

| Button | Action |
| :---: | :--- |
| **`▲` (`UP`)** | Shift grid **up 1 octave** (+12 semitones) |
| **`▼` (`DOWN`)** | Shift grid **down 1 octave** (−12 semitones) |
| **`◀` (`LEFT`)** | Shift grid **down 1 semitone** (−1) |
| **`▶` (`RIGHT`)** | Shift grid **up 1 semitone** (+1) |

*(Default starting root at bottom-left `(Row 1, Col 1)` is MIDI note `48` = **C3**.)*

---

### Cycling Keyboard Layouts (Press `M2` Again)

While on the Note Picker, pressing **`M2`** (`NOTE` / `USER 1` / `6`) again cycles through three melodic layouts:

#### 1. Chromatic Layout *(Default)*

An **isomorphic fourths grid** (just like strings on a bass or the lower strings of a guitar):
- Moving **right** 1 pad = **+1 semitone** (half-step).
- Moving **up** 1 pad = **+5 semitones** (perfect fourth).

Because the intervals between pads never change, **every chord shape or melody pattern can be moved anywhere on the grid** to transpose it into another key!

```text
Row 4:  A#3  B3  [C4]  C#4  D4   D#4  E4   F4
Row 3:  F3   F#3  G3   G#3  A3   A#3  B3  [C4]
Row 2: [C3]  C#3  D3   D#3  E3   F3   F#3  G3    ← (example shifted; default Row 1 Col 1 = C3)
Row 1:  ...
```
Exact default notes (with `root = 48 = C3` at bottom-left `(1,1)`):
- `(Row 1, Col 1)` = `C3`, `(Row 1, Col 8)` = `G3`
- `(Row 2, Col 1)` = `F3`, `(Row 2, Col 8)` = `C4`
- `(Row 8, Col 8)` = `F#6` (spanning 3.5 octaves!)

#### 2. Diatonic Layout ("No Wrong Notes")

Press **`M2`** once from Chromatic to enter **Diatonic mode**.

- **Every out-of-scale note is removed** — every single pad on the grid belongs to the current key and scale!
- Moving **right** 1 pad = **+1 scale degree**.
- Moving **up** 1 pad = **+3 scale degrees** (a diatonic fourth).
- The bottom-left pad automatically aligns to the root of the current key (e.g., `E3` if you select E Minor).

> **Tip (Improvising with zero theory):** Pick a key and scale in the Scale Picker (say, **E Minor** or **A Blues**), switch to **Diatonic mode**, and just explore the pads. You literally cannot play an out-of-scale note — making it effortless to solo or jam along with other musicians!

#### 3. Magic Tone Layout (Tonnetz / Harmonic Table)

Press **`M2`** again from Diatonic to enter **Magic Tone (Tonnetz)** mode:
- Moving **up** 1 pad = **+4 semitones** (major third).
- Moving **right** alternates **+7 semitones** (perfect fifth) and **−5 semitones** (down a fourth), stepping through the Circle of Fifths across columns (`C → G → D → A → E → B → F# → C#`).

Why is it called "magic"? Because **any three adjacent pads forming a triangle play a major or minor triad chord!**
- Upward/rightward triangle `(1,1) + (2,1) + (1,2)` = **C – E – G** (C Major).
- Adjacent triangle `(2,1) + (1,2) + (2,2)` = **E – G – B** (E Minor).

Press **`M2`** once more to return to **Chromatic** mode.

---

### Velocity Response

On velocity-sensitive controllers (such as the **Launchpad Pro**), Griode applies a gentle velocity curve (`63 + velocity // 2`) so soft taps remain clearly audible while hard hits still give strong dynamic accents. On non-velocity-sensitive controllers (MK2, S, Mini), pads send full velocity (`127`).

---

## Drumkit Layouts

Whenever you select a **drumkit** instrument on a channel in the [Instrument Picker](instruments-and-sound.md#instrument-picker-m3--1st-screen), Griode **automatically switches** that channel's Note Picker into Drumkit mode! Switching back to a melodic instrument automatically restores your melodic layout.

Mapped drum pads light up in the **channel color**; unmapped pads stay dark. Pressing **`M2`** while on a drumkit cycles between two layouts on the **bottom 4 rows** (Rows 1–4):

### Layout 1: `FOUR_EIGHT` (4×8 Full Kit — *Default*)

| Row | Col 1 | Col 2 | Col 3 | Col 4 | Col 5 | Col 6 | Col 7 | Col 8 |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Row 4** | Crash 1 *(49)* | Crash 2 *(57)* | Splash *(55)* | China *(52)* | Ride Bell *(53)* | Ride 2 *(59)* | Ride 1 *(51)* | — |
| **Row 3** | High Tom *(50)* | Hi-Mid Tom *(48)* | Lo-Mid Tom *(47)* | Low Tom *(45)* | Hi Floor Tom *(43)* | Lo Floor Tom *(41)* | — | Open Hi-Hat *(46)* |
| **Row 2** | Elec. Snare *(40)* | Ac. Snare *(38)* | Side Stick *(37)* | — | Hand Clap *(39)* | Tambourine *(54)* | — | Closed Hi-Hat *(42)* |
| **Row 1** | Kick 1 *(36)* | Ac. Kick *(35)* | — | — | Claves *(75)* | Cowbell *(56)* | — | Pedal Hi-Hat *(44)* |

*(Numbers in italics are General MIDI drum note numbers.)*

### Layout 2: `FOUR_FOUR` (4×4 Compact MPC-Style Kit)

Press **`M2`** once while on a drumkit to switch to the compact bottom-left 4×4 pad layout:

| Row | Col 1 | Col 2 | Col 3 | Col 4 |
| :---: | :--- | :--- | :--- | :--- |
| **Row 4** | Splash *(55)* | Crash 1 *(49)* | Cowbell *(56)* | Crash 2 *(57)* |
| **Row 3** | Lo Floor Tom *(41)* | Hi Floor Tom *(43)* | Lo-Mid Tom *(47)* | High Tom *(50)* |
| **Row 2** | Elec. Snare *(40)* | Ac. Snare *(38)* | Open Hi-Hat *(46)* | Ride Bell *(53)* |
| **Row 1** | Side Stick *(37)* | Kick 1 *(36)* | Closed Hi-Hat *(42)* | Ride 1 *(51)* |

---

## The Scale Picker (`M1` → 2nd Screen)

The Scale Picker controls the **global key and scale** shared across all controllers and channels (as well as the Arpeggiator's Scale Motif mode).

To open it:
1. Press **`M1`** (`SESSION` / `5`) to enter Menu 1 (opens Loop Controller).
2. Press **`M1`** **again** to switch to the **Scale Picker**.

### Visual Layout

```text
Row 8 (Magenta):  [C#] [D#]  .   [F#] [G#] [A#]  .    .     ← Root key (sharps/flats)
Row 7 (Magenta):  [C ] [D ] [E ] [F ] [G ] [A ] [B ]  .     ← Root key (natural notes)
Row 6:             .    .    .    .    .    .    .    .
Row 5 (Blue):     [b2] [b3]  .   [b5] [b6] [b7]  .    .     ← Custom scale intervals
Row 4 (Blue):     [1 ] [2 ] [3 ] [4 ] [5 ] [6 ] [7 ] [▶!]   ← Intervals + Col 8 = Play scale
Row 3:             .    .    .    .    .    .    .    .
Row 2 (Green):    [Maj][Dor][Phr][Lyd][Mix][Aeo][Loc] .     ← 7 Greek modes
Row 1 (Green):    [Min][Ara][HM ][Hun][Fre][Blu] .    .     ← 6 additional scales
```

Active selections glow **bright pink**.

### How to Use Each Zone

1. **Pick the Root Key (Rows 7–8, Magenta):**
   Laid out like a one-octave piano keyboard (`C D E F G A B` on Row 7; `C# D# _ F# G# A#` on Row 8). Tapping any key plays that root note so you can hear it and immediately transposes the global key.
2. **Pick a Preset Scale or Mode (Rows 1–2, Green):**
   Tap any green pad to select one of **13 built-in scales**:

   **Row 2 — The 7 Greek Modes:**

   | Col | Name | Notes (in C) | Feel / Character |
   | :---: | :--- | :--- | :--- |
   | **1** | **Major (Ionian)** *(default)* | `C D E F G A B` | Bright, happy, pop & classical |
   | **2** | **Dorian** | `C D Eb F G A Bb` | Minor with a bright 6th; jazz, funk, soul |
   | **3** | **Phrygian** | `C Db Eb F G Ab Bb` | Dark, Spanish / flamenco tension |
   | **4** | **Lydian** | `C D E F# G A B` | Dreamy, floating, sci-fi / film scores |
   | **5** | **Mixolydian** | `C D E F G A Bb` | Bluesy major; rock, jam bands |
   | **6** | **Aeolian (Natural Minor)** | `C D Eb F G Ab Bb` | Classic natural minor; emotional, cinematic |
   | **7** | **Locrian** | `C Db Eb F Gb Ab Bb` | Tense, dissonant, diminished |

   **Row 1 — Harmonic Minor, World & Blues Scales:**

   | Col | Name | Notes (in C) | Feel / Character |
   | :---: | :--- | :--- | :--- |
   | **1** | **Harmonic Minor** (`MINOR`) | `C D Eb F G Ab B` | Dramatic classical / neo-classical minor |
   | **2** | **Arabic (Double Harmonic Major)** | `C Db E F G Ab B` | Middle Eastern / flamenco |
   | **3** | **Hungarian Minor** | `C D Eb F# G Ab B` | Dramatic Eastern European / Romani |
   | **4** | **Hungarian** | `C D Eb F# G Ab Bb` | Folk / Eastern European with flat 7th |
   | **5** | **Freygish (Phrygian Dominant)** | `C Db E F G Ab Bb` | Klezmer, flamenco, Middle Eastern |
   | **6** | **Blues** | `C Eb F F# G Bb` | 6-note blues & rock soloing scale |

3. **Build or Tweak a Custom Scale (Rows 4–5, Blue):**
   Rows 4–5 show which intervals (relative to the root) are currently in your scale. Tap any pad (except the root `1` at `(4, 1)`, which is always kept) to add or remove that interval — it plays the note as you toggle it! Want a pentatonic scale? Start from Major and turn off `4` and `7` (or start from Aeolian and turn off `2` and `b6`).
4. **Audition Your Scale (`Row 4, Col 8`, Grey/Green Trigger):**
   Tap the rightmost pad on Row 4 to hear Griode play your entire current scale from root to octave using your active channel's instrument.

Press **`M2`** (`NOTE` / `USER 1` / `6`) whenever you're ready to return to the Note Picker and play!

---

**Next:** Explore instruments, drumkits, Latch, Mixer faders, and BPM in [Instruments, Latch, Mixer & Tempo](instruments-and-sound.md).
