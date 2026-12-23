# Troubleshooting & Customization

This guide helps you debug issues, customize Griode's color palette or hardware setup, manage saved state, and navigate known quirks.

---

## Debugging with `LOG_LEVEL`

Set the `LOG_LEVEL` environment variable to any standard Python `logging` level (`DEBUG`, `INFO`, `WARNING`, `ERROR` — case-insensitive; default is `INFO`):

```bash
LOG_LEVEL=DEBUG .venv/bin/python griode.py
```

At `DEBUG` level (very verbose), Griode logs:
- MIDI port enumeration every second
- Every incoming MIDI message from Launchpads and keyboards
- CPU usage percentage every second
- Arpeggiator step evaluations and computed scales
- Every persistent YAML attribute write

If you run Griode via `systemd`, check logs with:
```bash
# User service:
journalctl --user -u griode -f

# System service:
journalctl -u griode -f
```

---

## Resetting or Inspecting Saved State (`state/`)

Griode stores all persistent settings as human-readable **YAML files** inside the [`state/`](https://github.com/jpetazzo/griode/tree/master/state) directory, named `<ClassName>.<id>.<attribute>` (for example, `Clock.None.bpm`, `Griode.None.scale`, `DeviceChain.0.instr_index`, `Loop.1,1.notes`).

- **Factory reset everything:** Stop Griode, remove the generated files in `state/` (keep `state/README.md`), and restart Griode.
- **Reset just one subsystem:** Delete only the matching files (e.g., `rm state/Arpeggiator.0.*` to reset Channel 1's arpeggiator, or `rm state/Loop.*` to clear all loops).
- **Edit settings manually:** Because files are plain YAML, you can inspect or edit them while Griode is stopped.

---

## Customizing LED Colors (`palette.yaml`)

All LED colors are configured in [`palette.yaml`](https://github.com/jpetazzo/griode/blob/master/palette.yaml) in two sections:

1. **`PALETTES`**: Maps human-readable color names to hardware color numbers for `RGB` devices (Launchpad Pro & MK2) and `RG` devices (Launchpad S & Mini, 4 intensity levels each for red and green).
2. **`COLORS`**: Maps Griode's semantic UI colors (`ACTIVE`, `CHANNEL`, `INSCALE`, `PLAY`, `MENU`, `SWITCH`, `BANK`, `GROUP`, `INSTR`, `VAR`, `VELO`, `GATE`, `TRIG`, `MOTIF`, `DIGIT`, `SCALEROOT`, `SCALENOTES`, `SCALEPICK`) to lists of palette names.

**Tip:** Use the **Color Picker** gridget (`M4` → 1st screen) to preview raw Launchpad colors `0`–`63` directly on your pads while reading the printed `Color #N` numbers in your terminal.

---

## Common Issues & Fixes

### "No soundfont could be found. Fluidsynth cannot start."

Griode looks specifically for files matching **`soundfonts/?.sf2`** (a single character before `.sf2`, like `0.sf2`).
- Run `( cd soundfonts && ./download-soundfonts.sh )`, or
- Create a symlink such as `ln -s myfont.sf2 soundfonts/0.sf2`.
- Make sure you run `griode.py` **from the repository root directory** (the working directory must contain `soundfonts/` and `palette.yaml`).

### No Audio Output or Wrong Sound Card

1. Check which driver Griode picked in the startup logs (`Using audio driver: ...`).
2. Override the driver explicitly if needed:
   ```bash
   GRIODE_AUDIO_DRIVER=alsa .venv/bin/python griode.py
   # or: pulseaudio, pipewire, jack, coreaudio
   ```
3. For a specific USB audio interface under ALSA, find its name via `cat /proc/asound/card*/id` and set:
   ```bash
   GRIODE_AUDIO_DRIVER=alsa GRIODE_ALSA_DEVICE=<CardName> .venv/bin/python griode.py
   ```
4. Check volume with `alsamixer` (or install [`set-pcm-volume.rules`](https://github.com/jpetazzo/griode/blob/master/set-pcm-volume.rules) to `/etc/udev/rules.d/` on a headless Pi).
5. If playing into a PA system or studio mixer, consider a USB audio interface with balanced outputs to avoid ground-loop hum.
6. **RØDE AI-1 noise bug:** Install [`rode-ai-1.rules`](https://github.com/jpetazzo/griode/blob/master/rode-ai-1.rules) to `/etc/udev/rules.d/` so the interface stays locked at 44.1 kHz.

### Launchpad Not Detected or Stuck in Note Mode

- **Check MIDI port names:** Run:
  ```bash
  .venv/bin/python -c "import mido; print(mido.get_ioport_names())"
  ```
  Griode automatically matches port names containing:
  - `"Launchpad Pro Standalone Port"`
  - `"Launchpad MK2"`
  - `"Launchpad S"`
  - `"Launchpad Mini"`
  - `"reface"`
- **Launchpad Pro stuck in Note Mode after hotplug:** Unplug and replug, or switch it into Programmer Mode manually (hold `Setup` → press the orange Programmer Mode pad). Griode also catches the Launchpad Pro boot SysEx `(0, 32, 41, 2, 16, 47, 0)` and resets it automatically.
- **`python-rtmidi` errors:** Make sure you installed `python-rtmidi` (not `rtmidi`!). Reinstall from `requirements.txt` inside your virtualenv.

### Sluggish LED Updates on Raspberry Pi

Griode already includes a built-in workaround (`active_sensing` MIDI messages sent every tick in `launchpad.py`) to prevent USB MIDI output buffering delays on Raspberry Pi. If you still see clock lag warnings (`We're running late by ... seconds!`):
- Stop and mask the default system/user `fluidsynth.service` (`systemctl --user mask fluidsynth.service --now`).
- Use lighter SoundFonts if RAM is tight on older Pis.
- Check CPU load with `LOG_LEVEL=DEBUG`.

---

## External MIDI Keyboards

Griode includes experimental support (`keyboard.py`) for plugging in a standard MIDI keyboard alongside your Launchpad. Currently, any MIDI port whose name contains `"reface"` (such as Yamaha reface synths) is auto-detected and routed straight into `devicechains[message.channel]` — meaning it automatically uses the channel's selected FluidSynth instrument, Latch, and Arpeggiator!

To add your own MIDI keyboard model:
1. Run `.venv/bin/python -c "import mido; print(mido.get_ioport_names())"` to find its exact port name.
2. Add a matching condition in `detect_devices()` inside [`griode.py`](https://github.com/jpetazzo/griode/blob/master/griode.py) (next to `if "reface" in port_name: klass = Keyboard`).

---

## Launchpad Pro Hidden Passthrough

On the Launchpad Pro, any incoming MIDI message received on **MIDI channel 9** (0-indexed `channel == 8`) bypasses Griode's gridget routing and is sent directly to FluidSynth.

---

## Known Bugs & Quirks

These are known behaviors in the current codebase:

- **Held notes when switching gridgets:** If you keep a pad pressed while switching to another gridget, the note will continue to sustain until released or reset (mostly by design).
- **Zero-length recorded notes:** Keeping a note held down while stopping loop recording (or triggering a sync) can record a zero-duration note.
- **Mixer Faders `UP`/`DOWN` boundary:** Pressing `▲` while already on **Volume** or `▼` while already on **Reverb** raises an unhandled `ValueError` in `mixer.py`. Stay within the 3 pages (`Volume ↔ Chorus ↔ Reverb`).
- **Arpeggiator `NoteOrder.LAST` (Row 6, Col 2):** Has a bug when adding a note while `next_note > 0` (`arpeggiator.py` missing the note argument in `insert()`). Use `FIRST` (Col 1), `ASCENDING` (Col 3), `DESCENDING` (Col 4), or `BOUNCING` (Col 5) instead.
- **Arpeggiator speed row is unlit:** On `ARPSETUP`, Row 1 sets step speed (`1/4` to `1/32T`) even though the LEDs stay dark — see the [Arpeggiator speed table](arpeggiator.md#5-speed--step-interval--row-1-cols-18).
- **`quantize.py` CLI script:** Currently disabled (`NotImplemented`) because it was written for the older `shelve` persistence backend before Griode migrated to YAML.

---

**Next:** Watch demos, read the story behind Griode, and explore talks and developer docs in [Videos, Talks & Resources](resources.md).
