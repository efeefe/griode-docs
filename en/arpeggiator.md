# Arpeggiator & Riff Maker

Each of Griode's 16 MIDI channels has its own independent **Arpeggiator** — capable of everything from classic pulsing 80s synth basslines to complex velocity/gate grooves and scale-aware generative riffs.

To open the Arpeggiator for your current channel:
1. Press **`M3`** (`DEVICE` / `USER 2` / `7`) → Instrument Picker.
2. Press **`M3`** **again** → **Arpeggiator**.

---

## Navigating the 3 Arpeggiator Pages

The Arpeggiator has **3 vertically stacked pages**. Use the **`▲` (`UP`)** and **`▼` (`DOWN`)** arrow buttons to scroll between them:

```text
   ▲   Page 1: ARPSETUP   — On/Off, Note Order, Motif Mode, Scale Root, Speed
   │
       Page 2: VELOGATE   — Step Velocity, Gate Length, Pattern Length  (default)
   │
   ▼   Page 3: MOTIF      — Per-step Octaves, Scale Degrees, or Chord Harmonies
```

- **`▲` (`UP`) / `▼` (`DOWN`)**: Move between `ARPSETUP` ↔ `VELOGATE` ↔ `MOTIF`.
- **`◀` (`LEFT`) / `▶` (`RIGHT`)**: Scroll the 8-column step window left/right on `VELOGATE` and `MOTIF` (so patterns can be longer than 8 steps!).

---

## Page 1: `ARPSETUP` (`▲` from default)

```text
Row 8:  [ON ]  .    .    .    .    .    .    .    ← (8,1) Enable / Disable Arpeggiator
Row 7:   .     .    .    .    .    .    .    .
Row 6:  [1st][Lst][Asc][Dsc][Bnc]  .    .    .    ← Note Order (Cols 1–5)
Row 5:   .     .    .    .    .    .    .    .
Row 4:  [Off][Scl][Buf]  .    .    .    .    .    ← Motif Mode (Cols 1–3)
Row 3:   .     .    .    .    .    .    .    .
Row 2:  [1st][Lst][Low][Hi ][Nxt]  .    .    .    ← Scale Key Root (Cols 1–5)
Row 1:  [1/4][2/3][1/8][8T][1/16][16T][32][32T]   ← Speed / Interval (unlit pads!)
```

*(Active options glow **bright pink**; inactive options glow **rose**.)*

### 1. Enable / Disable — `(Row 8, Col 1)`

Tap the top-left pad to turn the Arpeggiator **ON** (bright pink) or **OFF** (rose). While OFF, notes pass straight through to FluidSynth untouched.

### 2. Note Order — `Row 6, Cols 1–5`

Determines the order in which held notes (your note buffer) are cycled:

| Col | Mode | Behavior |
| :---: | :--- | :--- |
| **1** | **First** *(default)* | Newly pressed notes are inserted at the current playback position so they play immediately. |
| **2** | **Last** | Newly pressed notes are appended after already-held notes. *(Note: has a known bug in `arpeggiator.py` when adding a note while `next_note > 0` — prefer Col 1, 3, 4, or 5.)* |
| **3** | **Ascending** | Plays held notes from lowest pitch to highest pitch. |
| **4** | **Descending** | Plays held notes from highest pitch to lowest pitch. |
| **5** | **Bouncing** | Up-and-down (pendulum) arpeggio across held notes. |

### 3. Motif Mode — `Row 4, Cols 1–3`

Controls what the rows on **Page 3 (`MOTIF`)** mean! This is the secret behind Griode's **Riff Maker**:

| Col | Mode | What Each Row on `MOTIF` (Rows 1–8) Plays |
| :---: | :--- | :--- |
| **1** | **Disabled** *(default)* | Classic arpeggiator: uses the current note from the buffer as a 1-note scale, so Row 1 = fundamental, Row 2 = **+1 octave**, Row 3 = **+2 octaves**, etc.! |
| **2** | **Scale ("Riff Maker")** | Maps motif rows onto the **global Scale** (from the Scale Picker), rooted on the held note chosen by **Scale Key** (Row 2). Hold a single pad and Griode plays a full melodic riff in key! |
| **3** | **Buffer** | Maps motif rows directly onto the **notes you are currently holding** (Row 1 = 1st note in buffer, Row 2 = 2nd note, Row 3 = 3rd note, wrapping up by octaves). |

### 4. Scale Key Root — `Row 2, Cols 1–5`

When **Motif Mode = Scale** (Row 4, Col 2) and you hold multiple notes, this decides which held note becomes the root of the scale:

| Col | Option | Root Note Used |
| :---: | :--- | :--- |
| **1** | **First** *(default)* | First note in the buffer |
| **2** | **Last** | Last note in the buffer |
| **3** | **Lower** | Lowest pitch currently held |
| **4** | **Higher** | Highest pitch currently held |
| **5** | **Next** | Advances through held notes on each step (combines arpeggiation + scale motifs!) |

### 5. Speed / Step Interval — `Row 1, Cols 1–8`

> **Hidden UI Note:** Row 1 on `ARPSETUP` is currently **unlit (dark)**, even though all 8 pads are active and respond when tapped!

Griode's clock runs at **24 ticks per quarter note**. Tapping Row 1 sets how many ticks pass between each arpeggiator step:

| Col | Ticks | Musical Value |
| :---: | :---: | :--- |
| **1** | `24` | Quarter note (`1/4`) |
| **2** | `16` | Quarter-note triplet (`2/3` beat) |
| **3** | `12` | Eighth note (`1/8`) |
| **4** | `8` | Eighth-note triplet (`1/8T`) |
| **5** | `6` | **Sixteenth note (`1/16`) — *default*** |
| **6** | `4` | Sixteenth-note triplet (`1/16T`) |
| **7** | `3` | Thirty-second note (`1/32`) |
| **8** | `2` | Thirty-second-note triplet (`1/32T`) |

---

## Page 2: `VELOGATE` *(Default Screen)*

`VELOGATE` controls the **rhythm, loudness, note length, and pattern length** of every step in your arpeggio (default pattern length = **4 steps**):

```text
Row 8:  [V]  .   .   .   .   .   .   .   ┐
Row 7:  [V]  .  [V]  .   .   .   .   .   │  Velocity (1–4 → MIDI 31, 62, 93, 124)
Row 6:  [V]  .  [V]  .   .   .   .   .   │  Lime green = active step; Grey = rest
Row 5:  [V] [V] [V] [V]  .   .   .   .   ┘
Row 4:  [G]  .   .   .   .   .   .   .   ┐
Row 3:  [G] [G]  .  [G]  .   .   .   .   │  Gate / Note Length (1–3 thirds of step)
Row 2:  [G] [G] [G] [G]  .   .   .   .   ┘  Spring green = active step; Grey = rest
Row 1:  [●] [●] [●] [●] [·] [·] [·] [·]  ←  Pattern length & playhead (pink = playing)
        St1 St2 St3 St4 St5 St6 St7 St8
```

- **Row 1 (Pattern Length & Playhead):**
  - **Bright green** pads are inside your active pattern; **grey** pads are beyond the pattern length; the currently playing step flashes **bright pink**.
  - **Tap any pad on Row 1** to immediately set the pattern length to that column! (Want an 8-step pattern? Tap `(1, 8)`. Want a hypnotic 5-step or 7-step polyrhythm? Tap `(1, 5)` or `(1, 7)`!)
  - To make patterns longer than 8 steps, press **`▶` (`RIGHT`)** to scroll the window and tap Row 1 further out.
- **Rows 2–4 (Gate / Note Length):**
  - Tap Row 2 for short staccato notes (`1/3` step), Row 3 for medium (`2/3` step), or Row 4 for full legato (`3/3` step).
- **Rows 5–8 (Velocity / Accent):**
  - Tap Row 5 (softest, velocity `31`) up to Row 8 (loudest accent, velocity `124`) to sculpt a groove!
- **Color hint:** If a step has no notes toggled on the `MOTIF` page (a rest/silence), its Velocity and Gate bars dim to **grey** instead of green.

---

## Page 3: `MOTIF` (`▼` from default)

`MOTIF` lets you program **which pitch(es)** fire on each step of the pattern:

```text
Row 8:   .   .   .   .   .   .   .   .   ← Step +7 (e.g. 8th degree / +7 octaves)
Row 7:   .   .   .   .   .   .   .   .   ← Step +6
Row 6:   .   .   .   .   .   .   .   .   ← Step +5
Row 5:   .   .   .   .   .   .   .   .   ← Step +4 (5th in scale)
Row 4:   .   .   .   .   .   .   .   .   ← Step +3 (4th in scale)
Row 3:   .   .   .   .   .   .   .   .   ← Step +2 (3rd in scale)
Row 2:   .   .  [●]  .   .   .   .   .   ← Step +1 (2nd in scale, or +1 octave in Disabled mode)
Row 1:  [●]  .   .   .   .   .   .   .   ← Step  0 (Root / Fundamental)
        St1 St2 St3 St4 St5 St6 St7 St8
```

- **Tap any pad** to toggle that harmony/degree ON or OFF for that step.
- **Empty column** = rest (silence on that step!).
- **Multiple lit pads in one column** = simultaneous chord/interval!
- Active pads glow **bright green** (velocity ≥ 2) or **dim grey** (velocity = 1), and flash **bright pink** as the playhead sweeps across.

---

## Practical Recipes

### Recipe 1: Classic 80s Synth Bassline (Octave Pump)

Inspired by Jérôme's [YouTube Demo #4](https://www.youtube.com/watch?v=pRFFJKflDMU):

1. Open the **Instrument Picker** (`M3`), select **Bass** (`Row 7, Col 5`), then pick **Synth Bass 1** or **Synth Bass 2** (`Row 5, Col 7` or `8`).
2. Press **`M3`** again to open the **Arpeggiator** (`VELOGATE` page).
3. Press **`▲`** (`UP`) to go to `ARPSETUP` and tap **`(Row 8, Col 1)`** to enable the Arpeggiator (turns bright pink). Leave Motif Mode at Col 1 (`DISABLED` = octaves).
4. Press **`▼`** (`DOWN`) twice to reach the **`MOTIF`** page.
   By default, Steps 1–4 all have Row 1 lit (`[●] [●] [●] [●]`).
5. Tap to sculpt a bouncing octave pattern:
   - **Step 1:** keep `Row 1` ON (low root)
   - **Step 2:** turn `Row 1` OFF (rest)
   - **Step 3:** turn `Row 1` OFF, turn `Row 2` ON (+1 octave!)
   - **Step 4:** turn `Row 1` OFF (rest)
6. Switch back to **Note Picker** (`M2`), press `▼` if needed to drop an octave, and hold any single bass note — instant *Stranger Things* / 80s disco octave bass! Hold two or three notes to weave a full bassline.

### Recipe 2: Hands-Free Generative Riff Maker

1. Pick a **Minor** or **Dorian** scale in the [Scale Picker](playing-and-scales.md#the-scale-picker-m1--2nd-screen).
2. On Channel 1, pick a plucky synth or electric guitar in the **Instrument Picker** (`M3`).
3. Open **Arpeggiator** (`M3` again) → `▲` (`ARPSETUP`):
   - Enable Arpeggiator at **`(Row 8, Col 1)`**.
   - Set **Motif Mode = Scale** at **`(Row 4, Col 2)`**.
   - Optionally tap **`(Row 1, Col 3)`** (`1/8` notes) or **`(Row 1, Col 5)`** (`1/16` notes).
4. Go to **`VELOGATE`** (`▼`) and tap **`(Row 1, Col 8)`** to make an 8-step pattern. Vary velocities on Rows 5–8 for dynamics.
5. Go to **`MOTIF`** (`▼`) and draw a rising/falling melody across Columns 1–8 (remember: Row 1 = root, Row 3 = 3rd, Row 5 = 5th, Row 8 = octave!).
6. Press **`M3`** once more to open **Latch** and tap **`(Row 7, Col 2)`** to turn Latch ON.
7. Go to **Note Picker** (`M2`) and tap a single note — your riff runs continuously hands-free! Now switch to **Channel 2** (`M3` → `▶`), pick a lead synth or drumkit, and jam right on top of your own riff!

---

**Next:** Record multi-track loops, program drum beats, and try Learn Mode in [Looper, Step Sequencer & Learn Mode](looper-and-sequencer.md).
