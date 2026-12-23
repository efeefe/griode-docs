# Getting Started & Installation

Griode runs on any **Linux** computer (including a **Raspberry Pi**) and has partial support for **macOS**. You do not need a desktop environment or monitor once it is set up — a headless Raspberry Pi with a USB power bank and a small speaker is enough for a completely portable instrument.

---

## Requirements

- **Computer:** Linux PC/laptop or Raspberry Pi (Raspberry Pi OS Lite or Desktop).
- **Python 3** (with `venv` and `pip`, or another manager like `uv`).
- **FluidSynth** — open-source software synthesizer that generates audio from SoundFonts.
- **At least one SoundFont (`.sf2`)** — instrument sample bank loaded by FluidSynth.
- **MIDI Controller:**
  - **Novation Launchpad Pro** — full RGB palette, velocity-sensitive pads, visual metronome on the `Click` button, automatic Programmer Mode via SysEx.
  - **Novation Launchpad MK2** (aka Launchpad RGB) — full RGB palette.
  - **Novation Launchpad S** & **Launchpad Mini** — supported using the red/green (`RG`) LED palette.
  - **Yamaha reface** MIDI keyboards — auto-detected as direct keyboard inputs (see [Troubleshooting & Customization](troubleshooting-and-customization.md#external-midi-keyboards) for adding other MIDI keyboards).
  - **Multiple controllers at once:** You can plug in multiple Launchpads (even different models!) and hotplug them while Griode is running.

> **Note on MIDI Port Detection:** Griode identifies controllers by the MIDI port name reported by `mido` (`Launchpad Pro Standalone Port`, `Launchpad MK2`, `Launchpad S`, `Launchpad Mini`, or `reface`). This has been tested on Linux; port names may differ on macOS or Windows.

---

## Quick Start (Debian / Ubuntu / Raspberry Pi OS)

Plug in your Launchpad over USB, then run:

```bash
git clone https://github.com/jpetazzo/griode.git
cd griode
sudo apt-get update
sudo apt-get install -y python3-pip python3-venv python3-dev libasound2-dev libjack-dev fluidsynth curl unzip
systemctl --user mask fluidsynth.service --now
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
( cd soundfonts && ./download-soundfonts.sh )
.venv/bin/python griode.py
```

When Griode starts:
1. FluidSynth loads your SoundFont(s) and opens a virtual MIDI port named `griode`.
2. Your Launchpad lights up with a **red and white (grey) grid pattern** (C Major on Channel 1).
3. Pressing pads plays piano notes!

To exit Griode cleanly, press `Ctrl+C`. (A single pink pad lights up at bottom-left `(1,1)` to confirm shutdown.)

---

## Detailed Setup Walkthrough

### 1. System Packages & Python Virtual Environment

On Debian, Ubuntu, and Raspberry Pi OS, install the system headers needed to build `python-rtmidi` along with FluidSynth:

```bash
sudo apt-get install python3-dev python3-venv libasound2-dev libjack-dev fluidsynth
```

Create a virtual environment and install Griode's Python dependencies (`colorama`, `mido`, `python-rtmidi`, `pyyaml`):

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

> **Important (`python-rtmidi` vs `rtmidi`):** If compiling `python-rtmidi` fails due to missing headers, install the missing dev libraries — **do not** install the unrelated `rtmidi` package instead. They have subtle incompatibilities that cause cryptic runtime errors later.

### 2. Why Mask the Default FluidSynth User Service?

Installing the `fluidsynth` package on Debian/Ubuntu often enables a background `fluidsynth.service` systemd user unit. Griode **does not** use that instance — it launches its own `fluidsynth` subprocess with custom flags (`synth.midi-bank-select=mma`, `synth.dynamic-sample-loading=1`, `synth.sample-rate=44100`, `-p griode`).

Stopping and masking the default service saves RAM and CPU (especially helpful on a Raspberry Pi):

```bash
systemctl --user mask fluidsynth.service --now
```

### 3. Installing & Managing SoundFonts (`.sf2`)

SoundFonts are instrument sample banks used by FluidSynth. At startup, Griode scans `soundfonts/` for every file matching **`?.sf2`** (a single character before `.sf2`, such as `0.sf2`, `1.sf2`, `2.sf2`, `a.sf2`) and loads them in alphabetical order.

The included helper script downloads two free General MIDI SoundFonts and links them automatically:

```bash
cd soundfonts
./download-soundfonts.sh
```

This creates:
- `0.sf2` → `generaluser.sf2` (**GeneralUser GS v1.471** — 128 GM instruments, variations, and drum kits)
- `1.sf2` → `fluidsoundfont.sf2` (**FluidR3_GM** — full General MIDI bank)

#### Adding Your Own SoundFonts

You can add any `.sf2` file (retro 8-bit synths, giant Steinway pianos, orchestral banks, custom drumkits):

1. Copy your `.sf2` file into `soundfonts/` (or anywhere on disk).
2. Create a single-character symlink in `soundfonts/`:
   ```bash
   cd soundfonts
   ln -s my-synth.sf2 2.sf2
   ```
3. Restart Griode — your new SoundFont automatically appears as new button(s) on **Row 8** of the [Instrument Picker](instruments-and-sound.md#instrument-picker-m3--1st-screen)!

> **Note:** Griode's `InstrumentPicker` Row 8 has 8 columns, and each SoundFont takes 1 column (melodic only or drumkit only) or 2 columns (both melodic and drumkit banks). So up to 4 full GM SoundFonts fit comfortably on Row 8.

#### Where to Find Free SoundFonts

- [GeneralUser GS](https://schristiancollins.com/generaluser.php)
- [Fluid SoundFont (FluidR3_GM)](https://packages.debian.org/source/sid/fluid-soundfont)
- [Musical Artifacts](https://musical-artifacts.com/) (including chiptune banks like `8bitsf.SF2`)
- [Soundfonts4U](https://sites.google.com/site/soundfonts4u/)

---

## Configuring Audio Output

Griode lets you control how FluidSynth outputs audio via two environment variables:

### `GRIODE_AUDIO_DRIVER`

Sets the audio driver passed to `fluidsynth -a <driver>` (for example: `alsa`, `pulseaudio`, `pipewire`, `jack`, `coreaudio`).

If unset, Griode auto-detects in this order:
1. Checks if a PulseAudio PID exists at `/run/user/<uid>/pulse/pid` and is running → uses `pulseaudio`.
2. Otherwise on Linux → uses `alsa`.
3. Otherwise on macOS → uses `coreaudio`.

Example:
```bash
GRIODE_AUDIO_DRIVER=alsa .venv/bin/python griode.py
```

### `GRIODE_ALSA_DEVICE`

When using the `alsa` driver, you can specify a preferred ALSA card name (for example, an external USB audio interface):

```bash
GRIODE_ALSA_DEVICE=AI1 .venv/bin/python griode.py
```

- If `/proc/asound/<name>` exists at startup, Griode tells FluidSynth to use `plughw:<name>`.
- If the USB interface is not plugged in, Griode gracefully falls back to the default ALSA device (such as the Raspberry Pi's built-in headphone jack).

To list your available ALSA card names:
```bash
find /proc/asound -maxdepth 1 -type l
# or:
cat /proc/asound/card*/id
```

---

## Starting Automatically on Boot (Raspberry Pi / Linux)

Griode ships with two ready-to-use `systemd` unit files so your Raspberry Pi boots straight into a playable instrument with zero keyboard or screen attached. Make sure Griode works manually first, then choose **one** option below:

### Option 1: User Service (Most Portable, No Root Needed)

Uses [`systemd-user/griode.service`](https://github.com/jpetazzo/griode/blob/master/systemd-user/griode.service), which assumes Griode is installed in `~/griode` with its virtualenv at `~/griode/.venv`.

```bash
systemctl --user enable "$PWD/systemd-user/griode.service" --now
loginctl enable-linger "$USER"
```

Check status or logs anytime:
```bash
systemctl --user status griode
journalctl --user -u griode -f
```

### Option 2: System Service (Fastest Boot on Raspberry Pi)

Uses [`systemd-system/griode.service`](https://github.com/jpetazzo/griode/blob/master/systemd-system/griode.service), which starts as early as possible in the boot process (`DefaultDependencies=no`, waiting only for `udevd` and `sound.target`). On a Raspberry Pi 3B, this cuts boot-to-sound time from ~23 seconds down to ~15 seconds.

1. Edit [`systemd-system/griode.service`](https://github.com/jpetazzo/griode/blob/master/systemd-system/griode.service) to verify `User=`, `WorkingDirectory=`, and `ExecStart=` match your installation path (and optionally uncomment `Environment=GRIODE_ALSA_DEVICE=...`).
2. Enable and start it:
   ```bash
   sudo systemctl enable "$PWD/systemd-system/griode.service" --now
   ```

Check status or logs:
```bash
systemctl status griode
journalctl -u griode -f
```

---

## Optional ALSA `udev` Rules (Headless Raspberry Pi)

Two helper `udev` rules are included in the repository:

1. **Automatically set ALSA PCM volume to 0 dB (maximum):**
   Handy on headless Raspberry Pis where you can't easily open `alsamixer`.
   ```bash
   sudo cp set-pcm-volume.rules /etc/udev/rules.d/
   ```
   Takes effect the next time a USB audio device is plugged in (or on reboot for built-in audio).

2. **RØDE AI-1 44.1 kHz workaround:**
   If you use a RØDE AI-1 USB audio interface and hear loud digital noise at 48/96 kHz, copy [`rode-ai-1.rules`](https://github.com/jpetazzo/griode/blob/master/rode-ai-1.rules) to `/etc/udev/rules.d/` to force it to 44.1 kHz upon detection:
   ```bash
   sudo cp rode-ai-1.rules /etc/udev/rules.d/
   ```

---

**Next:** Learn how Griode's buttons, menus, and gridgets work in [Core Concepts & Navigation](concepts-and-navigation.md).
