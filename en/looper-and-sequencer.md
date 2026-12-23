# Looper, Step Sequencer & Learn Mode

Press **`M1`** (`SESSION` / `5`) to open the **Loop Controller** — Griode's 64-slot MIDI loop recorder, loop trimmer, step sequencer, and "Simon Says" song-learning mode.

---

## 1. Loop Controller (`M1` → 1st Screen)

All **64 pads** on the 8×8 grid represent **64 independent loop slots**:
- **Dim grey pad:** Empty slot (no loop recorded yet).
- **Channel-colored pad:** Existing loop (its color matches the MIDI channel it plays on).
- **Slow blink (1× per beat):** Armed for **playback**.
- **Fast blink (2× per beat):** Armed for **recording**.
- **Alternating slow/fast blink:** Armed for **both playback and recording** (overdubbing!).

### Arrow Controls on the Loop Controller

| Button | Role | LED Feedback |
| :---: | :--- | :--- |
| **`▲` (`UP`)** | Switch pad-tap mode to **`PLAY`** | Bright pink when in `PLAY` mode; blinks slowly if any loop is armed for playback |
| **`▼` (`DOWN`)** | Switch pad-tap mode to **`REC`** | Bright pink when in `REC` mode; blinks fast if any loop is armed for recording |
| **`◀` (`LEFT`)** | **Rewind** all playing/recording loops to their start (`tick_in`)<br>*(Or **hold a loop pad + press `◀`** to **DELETE** that loop!)* | Bright pink while any pad is being held (indicating delete is ready) |
| **`▶` (`RIGHT`)** | **Play / Pause** global looper transport | Bright pink = running · Rose = paused |

> **Important Default Mode Note:** When Griode starts, the Loop Controller initializes in **`LEARN`** mode (neither `▲` nor `▼` is bright pink). Before tapping pads to record or play loops, press **`▼`** (`REC`) or **`▲`** (`PLAY`) first!

---

### Walkthrough: Recording & Playing Your First Loop

1. Make sure you're on the channel/instrument you want to record (e.g., Channel 1 piano or Channel 2 drums).
2. Press **`M1`** (`SESSION` / `5`) to open the **Loop Controller**.
3. Press **`▼`** (`DOWN`) to enter **`REC`** mode.
4. Tap any empty (grey) pad — it turns your **channel color** and **blinks fast** (armed for recording).
5. Press **`◀`** (`LEFT`) to rewind to the start, then press **`▶`** (`RIGHT`) to start transport (turns bright pink).
6. Press **`M2`** (`NOTE` / `USER 1` / `6`) and **play your notes!**
   - *(Tip: If you have a Launchpad Pro, watch the blinking `Click` metronome button to stay on beat!)*
7. When you're done, press **`M1`** to return to the Loop Controller and press **`▶`** (`RIGHT`) to stop transport.
8. Now switch that loop from recording to playback:
   - Still in `REC` mode (`▼`), tap your loop pad **again** to **disarm recording** (stops fast blinking).
   - Press **`▲`** (`UP`) to enter **`PLAY`** mode.
   - Tap your loop pad **again** to **arm playback** (starts blinking slowly).
   - Press **`◀`** (`LEFT`) to rewind, then **`▶`** (`RIGHT`) to play!
9. **Layer another track:** Switch to Channel 2 (`M3` → `▶`), pick a new instrument, return to `M1` → `▼` (`REC`), arm a *different* empty pad while your first loop stays armed for playback, press `◀` then `▶`, and record right over it!

### Deleting a Loop

To permanently clear a loop slot:
1. On the Loop Controller, **press and hold** the loop pad (for less than 1 second — before Loop Editor opens).
2. While holding the pad, press **`◀`** (`LEFT`).
3. Release — the pad returns to dim grey and is removed from playback/recording.

---

## 2. Loop Editor (Hold Any Loop Pad > 1 Second)

Want to **trim the start or end point** of a recorded loop (or enter the Step Sequencer)?

On the Loop Controller, **press and hold any loop pad for more than 1 second** to open the **Loop Editor** for that loop.

### Visual Layout

The 64 pads represent a timeline of **64 eighth-note cells** (12 ticks per pad; **each row of 8 pads = 1 bar of 4/4 time**, reading left-to-right from top Row 8 down to bottom Row 1):

```text
Row 8 (Bar 1):  [IN] [ · ] [ · ] [ · ] [ · ] [ · ] [ · ] [ · ]
Row 7 (Bar 2):  [ · ] [ · ] [ · ] [ · ] [ · ] [ · ] [ · ] [OUT]
Row 6 (Bar 3):   .     .     .     .     .     .     .     .
...
Row 1 (Bar 8):   .     .     .     .     .     .     .     .
```

| Pad Color | Meaning |
| :--- | :--- |
| **Bright Pink** | Loop start (`tick_in`) and loop end (`tick_out`) boundaries |
| **Dim Grey** | Cell contains recorded notes |
| **Channel Color** | Live playback cursor (while transport is running) |
| **Black** | Empty cell |

### Editing Loop Boundaries

- **Move the Start (`tick_in`) or End (`tick_out`) marker:**
  1. Tap the **bright pink** `tick_in` (or `tick_out`) pad.
  2. Tap the **new destination pad** where you want the loop to begin (or end).
  - *(Note: If a newly recorded loop has `tick_out == 0`, tapping the top-left `(8, 1)` pad arms setting `tick_out`, and your next tap sets the loop length!)*
- **Audition notes:** Tapping any non-marker pad previews the notes stored in that cell.

### Arrow Controls on the Loop Editor

| Button | Action |
| :---: | :--- |
| **`▲` (`UP`)** | Return to the **Loop Controller** |
| **`▼` (`DOWN`)** | Open the **Step Sequencer** for this loop |

---

## 3. Step Sequencer (`▼` from Loop Editor)

The **Step Sequencer** is ideal for programming tight **drum beats**, basslines, and rhythmic patterns on a 32-step grid (4 bars of eighth notes).

### How to Open It

1. On the Loop Controller (`M1`), create a loop on your desired channel (e.g., switch to a drumkit channel, press `▼` `REC`, tap an empty pad, then tap it again to disarm recording — or hold an existing loop pad directly).
2. **Hold that loop pad for > 1 second** → opens **Loop Editor**.
3. If your loop has no end point yet, tap `(8, 1)` then tap `(Row 7, Col 8)` (2 bars) or `(Row 8, Col 8)` (1 bar) to set `tick_out`!
4. Press **`▼`** (`DOWN`) → opens the **Step Sequencer**!

### Visual Layout

The grid splits into **two halves**:

```text
Row 8 (Bar 1):  [●] [ ] [●] [ ] [●] [ ] [●] [ ]   ┐
Row 7 (Bar 2):  [●] [ ] [●] [ ] [●] [ ] [●] [ ]   │  Top 4 rows: 32 eighth-note steps
Row 6 (Bar 3):  [ ] [ ] [ ] [ ] [ ] [ ] [ ] [ ]   │  (4 bars of 4/4, top-left to bottom-right)
Row 5 (Bar 4):  [ ] [ ] [ ] [ ] [ ] [ ] [ ] [ ]   ┘
─────────────────────────────────────────────────
Row 4 (Picker): [   Bottom 4 rows of your current Note Picker / Drumkit   ]
Row 3 (Picker): [   Tap any pad here to choose which drum or note to      ]
Row 2 (Picker): [   program (lights up bright pink when selected!)        ]
Row 1 (Picker): [                                                         ]
```

### Step Pad Colors (Top 4 Rows)

| Color | Meaning |
| :--- | :--- |
| **Amber** | Current live playhead position (while transport is playing) |
| **Bright Pink** | The **currently selected note/drum** is programmed on this step |
| **White** | *Other* notes/drums are programmed right on this step's beat |
| **Dim Grey** | Notes exist off-grid inside this step (from live recording) |
| **Black** | Empty step |

### Programming a Beat

1. Tap a pad in the **bottom 4 rows** (e.g., Kick Drum at `(Row 1, Col 1)` in `FOUR_EIGHT` drumkit mode). You hear the sound and the pad turns **bright pink**.
2. Tap pads in the **top 4 rows** to toggle that drum ON or OFF on each eighth-note step!
3. Tap Snare (`Row 2, Col 2`), place it on beats 2 and 4 (`Cols 3 & 7`), then tap Closed Hi-Hat (`Row 2, Col 8`) and place it across the row!
4. Press **`▲`** (`UP`) to go back to the Loop Editor, press **`▲`** again to go back to the Loop Controller, arm the loop in `PLAY` mode (`▲`), and hit **`▶`** (`RIGHT`) to hear your beat! *(Pro tip: if you start playback before entering the Step Sequencer, you can edit your beat live while it loops!)*

---

## 4. Learn Mode ("Simon Says" Teacher) & Importing MIDI Files

Originally built by Jérôme for his young nephews, Griode includes an interactive **"Simon Says" song-learning mode**:

1. **Griode plays a phrase** of a song (e.g., 2 or 4 bars) and lights up the notes on the Note Picker in rose so you can watch where the notes fall.
2. The entire grid **flashes yellow** — your turn!
3. **Play the phrase back** on the Note Picker:
   - **Got all the right notes?** The grid **flashes green** and Griode advances to the next phrase of the song!
   - **Wrong note or took too long?** The grid **flashes red** and Griode replays the same phrase so you can try again.
   - When the song ends (silence for a full phrase), Teacher mode stops automatically.

### Launching Learn Mode

- When Griode first boots, the Loop Controller (`M1`) starts directly in **`LEARN`** mode.
- Simply tap any existing loop pad in `LEARN` mode — Griode switches your grid to that loop's channel, focuses the Note Picker, and begins teaching the song!

### Importing `.mid` Songs for Learn Mode (`mid2loop.py`)

Griode includes a command-line helper [`mid2loop.py`](https://github.com/jpetazzo/griode/blob/master/mid2loop.py) to convert a standard MIDI file into a teaching loop stored in `state/`:

```bash
.venv/bin/python mid2loop.py <song.mid> <row> <col> <bars_per_phrase>
```

Example: import `melody.mid` into Loop Controller pad `(Row 1, Col 1)` with 2-bar teaching phrases:
```bash
.venv/bin/python mid2loop.py melody.mid 1 1 2
```

There is also a batch script [`mid2loop.sh`](https://github.com/jpetazzo/griode/blob/master/mid2loop.sh) that imports `songs/1.mid` through `songs/8.mid` into Row 1 (2-bar phrases) and Row 2 (4-bar phrases).

*(Notes: `mid2loop.py` assigns imported loops to Channel 4 (`channel = 3`) and quantizes notes to 16th-note boundaries (`6` ticks). Restart Griode after importing so it loads the new YAML state files.)*

---

**Next:** Customize LED colors, troubleshoot audio or hardware, and inspect persistence in [Troubleshooting & Customization](troubleshooting-and-customization.md).
