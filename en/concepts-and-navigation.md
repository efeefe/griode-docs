# Core Concepts & Navigation

Griode's entire user interface lives directly on your Launchpad's LEDs — there is no computer screen required. Once you understand three simple ideas (**gridgets**, **the 4 menus**, and **16 MIDI channels**), you can navigate everything by muscle memory.

---

## Pads vs. Round Buttons

Griode divides your Launchpad into two control groups:

1. **The 8×8 Square Pads (64 pads):** The main interactive canvas — used to play notes, pick instruments, dial in faders, program arpeggios, or toggle loops.
   - On the **Launchpad Pro**, pads are pressure/velocity-sensitive.
   - In this documentation, pads are addressed as `(Row, Col)` where **Row 8 is the top row**, **Row 1 is the bottom row**, **Col 1 is the left column**, and **Col 8 is the right column**.
2. **The Top Row of 8 Round Buttons:** Griode only uses the **8 round buttons along the top edge** (the side/bottom round buttons on Launchpad Pro/MK2/S/Mini are unused for input, though the Launchpad Pro blinks its `Click` button as a visual metronome).

```text
   Top Buttons:   [ ▲ ] [ ▼ ] [ ◀ ] [ ▶ ]   [ M1 ] [ M2 ] [ M3 ] [ M4 ]
                  └─── Arrow Buttons ───┘   └────── Menu Buttons ─────┘

   Row 8 (top)    [ . ] [ . ] [ . ] [ . ]   [ . ]  [ . ]  [ . ]  [ . ]
   Row 7          [ . ] [ . ] [ . ] [ . ]   [ . ]  [ . ]  [ . ]  [ . ]
   ...
   Row 1 (bottom) [ . ] [ . ] [ . ] [ . ]   [ . ]  [ . ]  [ . ]  [ . ]
                  Col 1 Col 2 Col 3 Col 4   Col 5  Col 6  Col 7  Col 8
```

### Button Labels Across Launchpad Models

Different Launchpad models print different names on the 8 top buttons, but Griode maps them identically by position:

| Position | Internal Name | Launchpad Pro | Launchpad MK2 / S | Launchpad Mini |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `UP` | ▲ | ▲ | `1` |
| 2 | `DOWN` | ▼ | ▼ | `2` |
| 3 | `LEFT` | ◀ | ◀ | `3` |
| 4 | `RIGHT` | ▶ | ▶ | `4` |
| 5 | `BUTTON_1` (`M1`) | `SESSION` | `SESSION` | `5` |
| 6 | `BUTTON_2` (`M2`) | `NOTE` | `USER 1` | `6` |
| 7 | `BUTTON_3` (`M3`) | `DEVICE` | `USER 2` | `7` |
| 8 | `BUTTON_4` (`M4`) | `USER` | `MIXER` | `8` |

---

## Gridgets & The 4-Menu System

A **gridget** (*grid + widget*) is a screen or mini-app displayed on the 8×8 pads (and controlled by the 4 arrow buttons). Only one gridget is active on a controller at a time.

Gridgets are organized into **4 menus**, controlled by `M1`–`M4`:

- The **active menu button** glows **bright pink** (bright yellow-green on Launchpad S/Mini).
- The **other 3 menu buttons** glow **pale pink/rose** (dim red on Launchpad S/Mini).
- **To switch menus:** Press any other menu button. Griode immediately shows the last active gridget of that menu.
- **To cycle gridgets within a menu:** Press the **currently active** menu button again!

### Full Menu Structure

| Menu | Gridget Cycle Order | Purpose |
| :--- | :--- | :--- |
| **`M1`** (`SESSION` / `5`) | 1. **Loop Controller** *(long-press pad → Loop Editor → `▼` Step Sequencer)*<br>2. **Scale Picker** | Recording/playing loops, step sequencing, song learning, and setting the global key & scale. |
| **`M2`** (`NOTE` / `USER 1` / `6`) | **Note Picker** *(starts here on launch)*<br>Pressing `M2` while active cycles keyboard layout:<br>• Melodic: Chromatic → Diatonic → Magic Tone (Tonnetz)<br>• Drumkit: 4×8 → 4×4 | Playing notes and drum kits. |
| **`M3`** (`DEVICE` / `USER 2` / `7`) | 1. **Instrument Picker**<br>2. **Arpeggiator** *(3 pages via `▲`/`▼`)*<br>3. **Latch** | Per-channel sound design: switching channels, picking instruments, arpeggiating, and latching notes. |
| **`M4`** (`USER` / `MIXER` / `8`) | 1. **Color Picker**<br>2. **Mixer Faders** *(Volume / Chorus / Reverb)*<br>3. **Tempo (BPM)** | Global mixing, tempo, and LED palette inspection. |

### Arrow Buttons (`▲` `▼` `◀` `▶`)

The 4 arrow buttons belong to whichever gridget is currently on screen — their behavior changes depending on the gridget (for example, transposing octaves/semitones on the Note Picker, switching MIDI channels on the Instrument Picker, or controlling Play/Record/Rewind/Pause on the Loop Controller).

---

## 16 MIDI Channels & The Signal Flow

Under the hood, Griode provides **16 independent MIDI channels** (internally numbered `0`–`15`, displayed left-to-right as Channels `1`–`16`).

Each channel has its own **Device Chain** (like a guitar pedalboard or DAW track) with its own:
- **Instrument** (SoundFont, family, instrument, variation)
- **Latch** (on/off)
- **Arpeggiator** (on/off, speed, pattern, velocity/gate, motif)
- **Mixer settings** (Volume, Chorus, Reverb)
- **Note Picker state** (root note / transposition, melodic or drumkit layout)

Every note you play flows through this pipeline:

```text
  Launchpad / Keyboard
          │
          ▼
       Looper  (records notes if armed, plays back active loops)
          │
          ▼
    DeviceChain [Channel 0..15]
       ├── Latch        (holds/toggles notes)
       └── Arpeggiator  (rhythmic patterns & motifs)
          │
          ▼
     FluidSynth  (generates audio from loaded SoundFonts)
```

### Switching Channels

To switch which channel your Launchpad is controlling:
1. Press **`M3`** (`DEVICE` / `USER 2` / `7`) to open the **Instrument Picker**.
2. Press **`◀`** (`LEFT`) or **`▶`** (`RIGHT`) to move down or up through Channels 1–16.
   - Notice the `◀` and `▶` buttons glow with the color of the adjacent channels!
3. Press **`M2`** (`NOTE` / `USER 1` / `6`) to play on your newly selected channel.

### Channel Colors

Each channel has a signature color used across the Note Picker (for root notes and arrow buttons), Instrument Picker, Arpeggiator arrows, Mixer Faders, and Loop Controller pads:

| Channels 1–8 | RGB Color (Pro / MK2) | Channels 9–16 | RGB Color (Pro / MK2) |
| :---: | :--- | :---: | :--- |
| **1** | Bright Red | **9** | Dim Red |
| **2** | Bright Amber | **10** | Dim Amber |
| **3** | Bright Yellow | **11** | Dim Yellow |
| **4** | Bright Green | **12** | Dim Green |
| **5** | Bright Sky Blue | **13** | Dim Sky Blue |
| **6** | Bright Blue | **14** | Dim Blue |
| **7** | Bright Orchid | **15** | Dim Orchid |
| **8** | Bright Magenta | **16** | Dim Magenta |

> **Launchpad S / Mini (`RG` Palette):** Because Launchpad S and Mini only have red and green LEDs (4 brightness levels each), Griode automatically maps virtual colors to red/amber/yellow/green shades defined in [`palette.yaml`](https://github.com/jpetazzo/griode/blob/master/palette.yaml).

---

## Multiple Controllers & Hotplugging

Griode checks for newly connected or disconnected MIDI devices once every second:

- **Hotplugging:** You can plug in or unplug a Launchpad at any time without restarting Griode. (If a Launchpad Pro boots slowly into its default Note Mode, Griode catches its boot SysEx message and automatically re-initializes it into Programmer Mode.)
- **Multi-controller workflows:** Each connected Launchpad has its own active menu, active channel, and Note Picker transposition! You can:
  - Jam with friends on two or three Launchpads plugged into the same Raspberry Pi, each playing a different instrument on a different channel while sharing the **global key, scale, tempo, and looper**.
  - Use two Launchpads yourself — e.g., keep the **Note Picker** open on your left controller and the **Instrument Picker**, **Arpeggiator**, or **Loop Controller** open on your right controller!
  - Whenever notes play on a channel (from another Launchpad or from the Looper), any Note Picker viewing that same channel lights up those pads in **rose** so you can see what's playing in real time.

---

## Launchpad Pro Visual Metronome

On the **Launchpad Pro**, Griode blinks the side **`Click`** button (CC 70) in **bright pink** on every quarter note (once per beat, according to the global BPM). This acts both as a silent visual metronome and a quick heartbeat confirming Griode is running smoothly.

---

## Automatic Persistence (`state/`)

Griode automatically saves your settings to plain YAML files inside the `state/` directory whenever you change them — including:
- Global key, scale, BPM, and Mixer levels (Volume, Chorus, Reverb)
- Each channel's instrument, Latch state, and Arpeggiator configuration
- Each Launchpad's selected channel and Note Picker transposition/layout
- All recorded loops

When you restart Griode (or power-cycle your Raspberry Pi), you pick up right where you left off. To reset Griode back to factory defaults, stop Griode and delete the files in `state/` (keep `state/README.md`).

---

**Next:** Start making music with [Playing Notes, Scales & Drumkits](playing-and-scales.md).
