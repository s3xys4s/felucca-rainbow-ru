# Исходный README / Upstream README

[English — original](#english) · [Русский — перевод](#russian)

Архивная документация базы Rainbow/Felucca 1.1.5. Английский текст оригинала
сохранён ниже; русский перевод добавлен в этом форке. Ссылки на установку
и поддержку внутри оригинала относятся к upstream. О русской прошивке:
[README форка](README.md).

Archived documentation for the Rainbow/Felucca 1.1.5 baseline. The original
English text is preserved below, followed by a Russian translation added by
this fork. Its installation and support links belong to upstream. For the
Russian firmware, see the [fork README](README.md#english).

<a id="english"></a>

# Rainbow mode for the FM-1

A music toy for little hands: this fork of [Felucca](https://github.com/hugelton/Felucca) starts the M-VAVE FM-1 as a toy for
young children. 95 friends, each with its own picture, sound, sky and favorite beat; a color for every note; 21 beats with a
bass line that always fits; and a knob for big and small, day and night, echo and wiggle.

- **The website** (the link under *About* on this page) has a demo video and two buttons: **Try it in your browser**, no FM-1
  needed, and **Put it on an FM-1** (Chrome or Edge, USB).
- **Every control, and how it is built:** [RAINBOW.md](RAINBOW.md)
- **M-Vave SMK-37:** see [SMK-37 instructions](SMK37.md).

Installing firmware is at your own risk; the installer can put the official firmware back. This is an independent fan project, not
made or endorsed by M-VAVE. Everything below is Felucca's own README, by Leo Kuroshita and Hügelton Instruments (GPL-3.0).

---

# Felucca

[![License: GPL-3.0-only](https://img.shields.io/badge/license-GPL--3.0--only-blue.svg)](LICENSE)
[![Sponsor](https://img.shields.io/badge/Sponsor-ea4aaa?logo=githubsponsors&logoColor=white)](https://github.com/sponsors/hugelton)

![Felucca 1.0](docs/felucca-1.0.png)

**TL;DR:** Felucca 1.1.5 — Big New Features, field testing. Connect your FM-1 to a computer by USB,
open the [web installer](https://hugelton.github.io/Felucca/) in Chrome or Edge, and press Install;
no extra hardware is needed. Installing is at your own risk: M-VAVE's updater or the installer's
**Return to official V15** takes you back. Want to look around first?
[Try it in your browser](https://hugelton.github.io/Felucca/webapp/try/), no FM-1 needed.

Multi-engine synthesizer firmware for the M-VAVE FM-1. Please report what you find in
[Issues](https://github.com/hugelton/Felucca/issues).

- Install: [web installer](https://hugelton.github.io/Felucca/) (Chrome or Edge, USB), or `tools/fm1_install.py` from a terminal
- Try: [Felucca in your browser](https://hugelton.github.io/Felucca/webapp/try/): the same firmware compiled to
  WebAssembly, with the panel on screen (mouse, touch, computer keyboard, Web MIDI in)
- Editor: [web editor](https://hugelton.github.io/Felucca/webapp/editor/); its development has moved to
  [Felucca-WebApp](https://github.com/hugelton/Felucca-WebApp)
- Build: [BUILDING.md](BUILDING.md)

<a href="https://hugelton.itch.io/felucca"><img src="https://static.itch.io/images/badge-color.svg" alt="Available on itch.io" width="74"></a>

## Features

- **Thirteen engines** (below), each with its own factory presets
- **Four tracks**, one synth part each with its own engine and sound (drums are the DRUM engine);
  8 voices shared between them. ALGORITHM selects the track on every page
- **Sequencer:** 64 steps per track with chords, ties, accent, slide, per-step chance and ratchets
  (a step played 2, 3 or 4 times in its length); a piano roll of the steps; a drum grid (white keys =
  steps, black keys = lanes); automation (formerly motion):
  recording of knob moves per step (an automation icon marks the cards it drives); live loop recording
  with overdub; step recording at the cursor (REC on SEQ > STEP while stopped: each key writes the step
  under the cursor and moves on; without REC the keys only play); divisions listed by length, 4 bars
  to 1/32; loading a sound never touches your patterns
- **Parameter locks:** hold a step on SEQ > STEP (or the drum grid) and turn a knob to set that
  parameter for that step only; EDIT with the step held clears its locks. **SEQ > AUTO LIST** lists the
  track's locks and automation, step by step, to change their step, parameter or value, turn a lock into
  automation or back, add or delete one. SAVE held undoes lock edits. Loading another sound keeps the locks
  that still mean the same (all of them for the same engine)
- **SEQ TOOLS:** hold SEQ on STEP, PATTERN, CHANCE or AUTOMATION for tools on the keys: CLEAR, REVERSE,
  SHIFT < / >, **RANDOM** (a new beat, or new notes in the scale on the same rhythm) and **COOK** (changes
  the pattern a little each press); on a DRUM track also BEAT and each lane's CLEAR, REVERSE, FILL and
  RANDOM. Each tool is one undo (SAVE held); OCT− puts the track back as the layer found it
- **Metronome and count-in:** CLICK (OFF, while recording, or always) with three levels, and a count-in
  of 1 or 2 bars before recording from stop; the click goes to the headphones and speaker only, never to
  USB audio or into a pattern
- **Songs:** chain patterns A–D
- **Chord keys:** one finger plays an in-key chord (triads or sevenths of the scale, or fixed chord
  shapes), with voicings; on the keys, MIDI in, recording and the arpeggiator
- **Arpeggiator** with UP, DN, UPDN, RND, ORD, REPEAT and, for chords, DNUP, UP+8, CONV, DIVG,
  PINKY, THUMB, WALK and CHORD; a beat LED; 16 scales with a white-key mode, glide,
  MONO / LEGATO / UNISON
- **Modulation matrix:** 4 slots per track, MIDI controllers as sources
- **Effects:** distortion and the SLICER per track; chorus, delay and reverb sends (the reverb as
  ROOM or SPRING); master limiter
- **FX layer:** hold FX for repeat, reverse, filter sweeps, tape stop, freeze and a harmonizer
  (OCT UP / OCT DN with shimmer), and mutes on the black keys; MENU > FX LATCH makes them toggle, so
  nothing has to stay held
- **Quick layers:** hold FX, GLO, SCL or EDIT for shortcuts on the keys and knobs, or double-tap it to
  keep the layer open; hold REC for the REC layer (CLEAR the track's sequence, CLICK, COUNT-IN, CLICK
  LEVEL) and SEQ on the SEQ pages for SEQ TOOLS; one-step undo (SAVE held); REC on every page; OCT+
  confirms, OCT- goes back; what can be pressed breathes softly instead of blinking
- **Presets:** factory presets, 32 user preset slots and 4 projects, named on the device (an FM6
  sound keeps its own patch in both); projects from every earlier version load. The PRESETS knob
  changes the sound from every page that is not a list, and moves the step cursor on the SEQ pages.
  Turn the FM-1 off and on and the music is as you left it (MENU > RESTORE LAST, an autosave of its own,
  written only when stopped and idle)
- **Screen:** flat UI with Inter Tight and Fukiai icons, FLAT or LINE style, 10 palettes including
  grayscale, black and white, high contrast and NIGHT; tracks numbered 1–4 on small cushions;
  MENU > LARGE for tall knob cards with larger labels and values; the menu in four tabs. The header
  shows the track, the play state and the tempo in three parts; a new start-up screen; the screen can
  turn itself off when the panel is left alone (MENU > SCREEN OFF)
- **LEDs:** idle buttons and keys glow dim so the panel can be found in the dark (MENU > LEDS: OFF,
  DIM LO, DIM HI or INV, the official firmware's look); PLAY turns green while playing; the keys show
  the notes the sequencer and MIDI IN play, and on SEQ > STEP (stopped) the notes of the step under the cursor;
  the drum grid marks the beats (steps 1, 5, 9, 13); MENU > SCALE LEDS shows the track's scale on the keys;
  a soft light sweeps over the keys at power-on
- **USB:** class-compliant MIDI in and out, and a stereo audio input ("Felucca") at 44.1 or 48 kHz
  (the computer picks) that records the master output on the computer, no driver needed (at a fixed level with MENU > USB LEVEL FIXED;
  on macOS 13–15, set MENU > USB SERIAL to OFF so the audio input appears)
- **MIDI:** USB and TRS MIDI in; with ROUT CH1-4, channels 1–4 play tracks 1–4 and 5–16 are ignored
  (ROUT SEL: every channel plays the selected track), and the keys send on the track's channel; pitch
  bend, sustain, panic; clock from internal, USB or TRS. MIDI CCs set track parameters: 5 GLIDE, 7 LEVEL,
  10 PAN, 71 resonance, 72 / 73 / 75 release / attack / decay, 74 brightness, 91 / 93 / 94 the reverb,
  chorus and delay sends
- **Web:** editor for every parameter (with a 6-operator FM patch editor), step grid, mixer,
  preset library, sample upload and recording with trim, the MENU settings; full backup and restore;
  return to the official firmware; Felucca itself running in the browser

## Controls

![FM-1 controls with Felucca](docs/controls.jpg)

- Tap a page button for its page, again for the next; HOME returns home
- Hold FX, GLO, SCL or EDIT for its quick layer; hold SAVE to undo, HOME for the menu, SEQ for the song
  (on STEP, PATTERN, CHANCE and AUTOMATION, SEQ held opens SEQ TOOLS instead)
- Hold REC on any page for the REC layer: F3 clears the track's sequence (SAVE held undoes it), G3 CLICK,
  A3 COUNT-IN, B3 CLICK LEVEL. A tap of REC arms the track as before
- Double-tap FX, GLO, SCL, EDIT, REC or SEQ (TOOLS) to keep its layer open without holding; tap it again to close
- On SEQ > STEP, hold a step and turn KNOB 1–4 to lock those parameters on that step
- On action pages and in dialogs, OCT+ does it and OCT− goes back; in the menu, OCT+ / OCT− change the value and HOME closes it
- Save a sound: stop, tap SAVE, pick a slot with KNOB 1, then OCT+ and OCT+ again (name it with the keys)

## Menu

Hold **HOME** for the menu. Since 1.0.5 it is in four tabs: **DISPLAY** (COLOR to LEDS, SCREEN OFF),
**CONTROL** (HOLD to BPM LOCK, SCALE LEDS), **AUDIO** (SPEAKER EQ, USB LEVEL, CLICK, CLICK LEVEL, COUNT-IN) and
**SYSTEM** (USB SERIAL, RESTORE LAST, HARDWARE CALIBRATION, ABOUT).
ALGORITHM moves between the tabs and PRESETS through the rows of one; any of KNOB 1–4, or OCT+ / OCT−,
changes the value (OCT+ opens HARDWARE CALIBRATION and ABOUT); press HOME to close the menu. Every new
setting defaults to the earlier behaviour. From 1.0.4 the web editor's Settings tab reads and changes them
too (COLOR to USB SERIAL), saved the same way as from the menu; with 1.0.5 it groups them in the same tabs.

- **COLOR:** the palette. GREY (grayscale, called MONO up to 1.0.1), GREEN, AMBER, ICE, VIOLET, ROSE,
  PAPER (light), HI-CON (high contrast), NIGHT (the 0.9 look: true black, green-tinted text) and MONO
  (black and white)
- **STYLE:** FLAT (filled cards) or LINE (areas divided by thin lines)
- **LARGE:** OFF or ON: on HOME and the value pages the four knob cards grow tall, marked K1–K4, with
  larger labels and values about twice the size; the graph below becomes a strip. Lists, the piano roll,
  the drum grid and the quick layers keep their layout with larger labels
- **ANIM:** ON or OFF; OFF shows every change at once, without rolling digits, a gliding piano roll or
  the LED sweep at power-on
- **LEDS:** OFF (no glow), DIM LO, DIM HI (default) or INV (the idle LEDs lit, the active ones dark).
  What can be pressed breathes up to about 60 % of a lit LED, about 30 % with DIM LO
- **SCREEN OFF:** NEVER, 5 MIN, 15 MIN, 30 MIN (default) or 60 MIN: after that long with no button, key or
  knob touched, the screen and its backlight go off; the sound, the sequencer, MIDI and USB go on. The next
  button, key or knob only turns the screen back on
- **HOLD:** how long FX, GLO, SCL or EDIT is held before its map shows
- **KNOB ACCEL:** OFF (one step per click) or ON: a fast, steady turn of a wide value moves 2 to 4 steps
  per click, up to 8 on values of more than 64 steps, the FX and GLO layers' knobs included; lists never
  jump. ON or OFF, every click of a fast turn counts
- **FX LATCH:** ON, FX + an effect key turns the effect on until pressed again, the knob macros stay
  where you leave them, and FX + OCT− turns everything off
- **BPM LOCK:** ON, SELECT no longer changes the tempo; hold GLO and turn SELECT, tap F4 in the GLO
  layer or use GLO > GLOBAL instead
- **SCALE LEDS:** OFF or ON: the keys show the selected track's scale all the time (the root a little
  brighter); not on DRUM or SLICE tracks
- **SPEAKER EQ:** FLAT, LOWCUT or BASS+, a tone setting for the built-in speaker (not a switch). It also
  shapes the headphone out and USB audio, so keep it on FLAT when recording. The firmware cannot turn
  the speaker off, but headphones in the jack do
- **USB LEVEL:** MASTER (the MASTER knob sets the USB audio level too) or FIXED (USB always at full
  level, MASTER sets only the speaker and headphones)
- **CLICK:** OFF (default), REC (while a track is armed) or ON: a click on every beat while playing, the
  bar's first beat higher. **CLICK LEVEL:** LOW, MID (default) or HIGH; MASTER sets it too
- **COUNT-IN:** OFF (default), 1 BAR or 2 BARS: with a track armed, PLAY counts in first (clicking even with
  CLICK OFF), and a note played in the last half beat lands on step 1. Not with an external clock
- **USB SERIAL:** ON or OFF, applied when the menu closes (the FM-1 reconnects). OFF leaves out the
  serial console, a developer tool, so the FM-1 is a plain audio + MIDI device; this lets macOS 13–15
  see its USB audio input. MIDI, the editor and the installer work either way
- **RESTORE LAST:** ON (default) or OFF. ON, the FM-1 starts with the music you left (the header says
  RESTORED), kept in an autosave apart from the four projects; it is written when the music changed, the
  transport is stopped and nothing has been touched for 10 s, at most once a minute. OFF starts with the
  power-on sounds
- **HARDWARE CALIBRATION** and **ABOUT**

## Engines

In the order the device lists them:

- **ANALOG**: virtual analog; two oscillators, noise, drive, resonant low-pass filter
- **FM6**: classic 6-operator FM (Dexed-based): 32 algorithms, a full patch per track edited in the
  web editor (which imports .syx files), macros on the device, an algorithm chart on screen; SLOT
  picks a factory patch (F1–F8) or the track's own (OWN)
- **PHASE**: phase distortion (ported from CrispyZebra)
- **LOFI**: chiptune; pulse, triangle, saw, noise and a 4-bit wave RAM, stepped envelope, sweep, arpeggio
- **SAMPLE**: multisampled instruments and 3 user sample slots
- **VOICE**: formant oscillator, sung vowels
- **TRIO**: 3 oscillators with ring modulation and sync, multimode filter
- **WHEEL**: tonewheel-style organ; drawbar registrations, percussion, key click, drive, rotary speaker
- **GRAIN**: granular textures from the built-in samples or a user slot
- **PHYS**: physical models: modal resonators, strings, struck membranes, sympathetic strings
- **NOISE**: noise from analog to digital: colours, crackle, shift-register and metallic tones
- **SLICE**: a drum break, a piano note (both built in) or your own sample cut into slices, one per key;
  set the slices by hand on the SLICES page
- **DRUM**: an 8-lane kit of Felucca's own drum voices on the General MIDI key map. KIT picks the
  standard kit or one of five virtual-analog (VA) kits in the manner of
  classic analog drum machines (the numbers are a hint), every lane its own voice: **80** (deep sine kick with a long decay, noisy snare,
  six-square hats), **10** (swept kick, white-noise snare, long-tailed claps, a cymbal), **66** (soft
  round kick, bright snare, noise hats, a conga), **55** (dropping kick, high metal hats, a metal bell)
  and **77** (swelling kick, multi-burst claps, claves, a cymbal). All of them are synthesized by
  Felucca, no samples. EDIT > LANES and LANES 2 set each lane's level

The DIGITAL engine of 0.9 has been replaced by FM6: projects and presets with DIGITAL sounds load
as FM6 sounds converted from them. The SAMPLE engine's PERC kit was removed in 1.0.2: sounds and
projects that used it load as the DRUM engine's kit, on the same key map. FM6's patch bank (the B
slots) was removed in 1.0.3: user presets keep their own FM6 patch, and presets that used a B slot get
that patch on the first start of 1.0.3. SLICE gained a second built-in sound in 1.0.4, PIANO (the SAMPLE
engine's middle C), next to BREAK. Since 1.0.4 a missing sample (an empty user slot, or a set missing
from the build) plays a plain sine at the note's pitch on SAMPLE, GRAIN and SLICE, and the screen says
NO SAMPLE once. DRUM's KIT variants HAND, CYM and H+CYM were retired in 1.0.5: sounds and projects that
used them play the 66, 10 and 77 kits.

**SLICER** (FX page, every track): a tempo-synced 16-step gate or stutter, with 16 patterns.

## Scale keyboard

On the **SCL** page, set **QNT** to WHITE to play the selected scale using only the
white keys (SNAP keeps every key and rounds it down to the scale). C4 plays **ROOT**; consecutive white keys play consecutive scale notes
above and below it. Black keys are silent, including during live recording and
step entry. **TRN** transposes the resulting notes; the octave buttons shift them
by full octaves. Set QNT to OFF for the normal chromatic keyboard. QNT SEQ snaps the keys like SNAP and
also maps the sequenced notes onto the current ROOT / SCALE as they play (the steps are not changed; drum
kits are never quantized).

Available scales: chromatic (CHR), major (MAJ), natural minor (MIN), Dorian (DOR),
Mixolydian (MIX), major pentatonic (PEN), minor pentatonic (MPEN), harmonic minor
(HARM), Phrygian (PHRY), Lydian (LYD), Locrian (LOC), ascending melodic minor (MEL),
minor blues (BLUES), whole tone (WHOLE), half-whole diminished (DIMHW), and
whole-half diminished (DIMWH). Scales with other than seven notes continue across
the white keys without repeating notes; their roots need not fall on every C key.
Drum kits and incoming MIDI keep their own note mapping.

Press **SCL** again for the **CHORD** page: CHRD picks the chord keys (OFF, the scale's triads or
sevenths, or a fixed shape) and VOIC the voicing.

## Layout

| Path | What |
| --- | --- |
| `firmware/` | firmware sources: `src/` app, `hal/` hardware layer, `loader/` update loader |
| `tools/` | build script, generators, package maker, installer and sample uploader |
| `assets/` | UI font, icon names, CC0 instrument samples |
| `web/` | the web installer, the earlier editor and the browser emulator (`web/emu/`); the new editor: [Felucca-WebApp](https://github.com/hugelton/Felucca-WebApp) |
| `tests/` | tests that run on the build machine |
| `LICENSES/` | licence texts of the bundled fonts, icons, ported DSP and SDK files |

## If the FM-1 does not start

If an update is interrupted and the FM-1 stays black, check whether a computer sees it as a USB device named
**WL80UBOOT** (or a USB mass-storage device with ID 4C4A:8057). That is the chip's built-in boot mode, and
the FM-1 can be brought back:

- First try another USB data cable, and close every other app that uses MIDI, then run the web installer again.
- If it stays in boot mode, [FM-1 Transporter](https://github.com/kurogedelic/FM-1-transporter) reads and
  writes the FM-1's flash from a Mac through a Seeed XIAO RP2040 (three wires to the FM-1's USB lines). Back up
  the flash first, then write the official firmware (M-VAVE's FM-1.fwsc).
- Questions: [Issues](https://github.com/hugelton/Felucca/issues).

## Support

If Felucca is useful to you, [sponsoring on GitHub](https://github.com/sponsors/hugelton) or a donation
on [itch.io](https://hugelton.itch.io/felucca) helps keep its development going.

Issues are for reproducible bugs (one per issue). Ideas and requests go to
[Discussions](https://github.com/hugelton/Felucca/discussions), and feature requests posted as issues will be
moved there. Pull requests are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

- **[Hügelton Instruments](https://hugelton.com)** (Leo Kuroshita, [@kurogedelic](https://github.com/kurogedelic)):
  Felucca itself; the PHASE engine's waveforms (a C port of the oscillator of
  [CrispyZebra](https://github.com/hugelton/CrispyZebra), GPL-3.0); the DRUM voices and kits; the Hügelton Sample
  Pack (the drum samples, GPL-3.0-only, not CC0); the [Fukiai](https://github.com/hugelton/Fukiai) icon
  font ([MIT](LICENSES/MIT-Fukiai.txt))
- Fonts: [Inter Tight](https://github.com/rsms/inter-tight) by The Inter Project Authors, [SIL OFL 1.1](LICENSES/OFL-InterTight.txt);
  the browser emulator's labels: [DotGothic16](https://github.com/fontworks-fonts/DotGothic16) by The DotGothic16 Project Authors, [SIL OFL 1.1](LICENSES/OFL-DotGothic16.txt)
- Samples: [Versilian Studios](https://versilian-studios.com/) [VSCO-2 Community Edition](https://github.com/sgossner/VSCO-2-CE) and [VCSL](https://github.com/sgossner/VCSL), CC0 1.0: the SAMPLE sets, also SLICE's PIANO ([attribution](assets/samples-cc0/ATTRIBUTION.txt))
- VOICE engine: after [klattsch](https://github.com/tgies/klattsch) by Tony Gies (MIT); formant data from Klatt (1980) and Hillenbrand et al. (1995)
- PHYS engine: models ported from [DaisySP](https://github.com/electro-smith/DaisySP) by Electrosmith and Emilie Gillet ([MIT](LICENSES/MIT-DaisySP.txt)) and from Emilie Gillet's [eurorack](https://github.com/pichenettes/eurorack) code ([MIT](LICENSES/MIT-Rings.txt))
- FM6 engine: msfa from [Dexed](https://github.com/asb2m10/dexed) by Google Inc. and Pascal Gauthier ([Apache-2.0](LICENSES/Apache-2.0-msfa.txt))
- Browser emulator: after [X0X](https://github.com/charlesvestal/fm1-x0x) by [charlesvestal](https://github.com/charlesvestal) (GPL-3.0), a Felucca fork whose browser build showed the way
- Package format and boot files: [JieLi AC79 SDK](https://gitee.com/Jieli-Tech/fw-AC79_AIoT_SDK) ([Apache-2.0](LICENSES/Apache-2.0.txt); three of its files are in every package, none in this tree)
- Contributions: [keremimo](https://github.com/keremimo) (white-key scales, #2), [ChanceTheMaker](https://github.com/ChanceTheMaker)
  (TRS MIDI, bend, sustain and clock, palettes, favourites, editor display settings: #8, #10, #11, #12),
  [andreahaku](https://github.com/andreahaku) (sample recording and trim, #29; SLICE manual slices and tests, #27, #22),
  [spinkham](https://github.com/spinkham) (the boot fix for 0.9 projects, #111),
  [zednaked](https://github.com/zednaked) (ratchets, #100),
  [jasonpersinger](https://github.com/jasonpersinger) (the ROOM reverb click fix, #121)

## Licence

Free software: [GPL-3.0-only](LICENSE), the Hügelton Sample Pack included. The bundled fonts and the
ported DSP keep their own licences ([LICENSES/](LICENSES/)); details in [LICENSING.md](LICENSING.md).

M-VAVE and FM-1 are trademarks of their respective owners. Felucca is not affiliated with or endorsed by them.

Copyright (C) 2026 Leo Kuroshita (@kurogedelic), Hügelton Instruments

---

<a id="russian"></a>

## Русский перевод исходного README

Этот раздел переводит архивное описание базовой версии. Названия параметров
и кнопок оставлены как в оригинале, чтобы их можно было найти в интерфейсе.

### Rainbow для FM-1

Музыкальная игрушка для маленьких рук: этот форк
[Felucca](https://github.com/hugelton/Felucca) запускает M-VAVE FM-1 в режиме
для маленьких детей. В исходном описании — 95 друзей, у каждого своя картинка,
звук, небо и любимый ритм; каждой ноте соответствует цвет. Есть 21 ритм
с подходящей басовой линией и ручка, управляющая размером, днём и ночью,
эхом и вибрацией.

- **Сайт исходного Rainbow**, указанный в разделе About его репозитория:
  демонстрационное видео и кнопки **Try it in your browser** (прибор не нужен)
  и **Put it on an FM-1** (Chrome или Edge, подключение по USB).
- **Все органы управления и устройство режима:** [RAINBOW.md](RAINBOW.md).
- **M-Vave SMK-37:** [инструкция SMK-37](SMK37.md).

Установка прошивки выполняется на ваш риск; установщик умеет возвращать
официальную прошивку. Проект независимый, не создан и не одобрен M-VAVE.
Далее следует описание самой Felucca, написанное Leo Kuroshita
и Hügelton Instruments и распространяемое по GPL-3.0.

### Felucca

![Felucca 1.0](docs/felucca-1.0.png)

**Кратко:** Felucca 1.1.5 — крупные новые возможности на этапе полевых испытаний.
Подключите FM-1 к компьютеру по USB, откройте
[веб-установщик](https://hugelton.github.io/Felucca/) в Chrome или Edge
и нажмите Install. Дополнительное оборудование не требуется.
Обновляйте на свой риск: вернуться можно через программу обновления M-VAVE
или пункт **Return to official V15** в установщике. Сначала можно
[попробовать Felucca в браузере](https://hugelton.github.io/Felucca/webapp/try/).

Это прошивка синтезатора с несколькими звуковыми движками для M-VAVE FM-1.
Об ошибках оригинала сообщайте в [его Issues](https://github.com/hugelton/Felucca/issues).

- Установка: [веб-установщик](https://hugelton.github.io/Felucca/) (Chrome/Edge, USB)
  или `tools/fm1_install.py` в терминале.
- Демонстрация: [эмулятор в браузере](https://hugelton.github.io/Felucca/webapp/try/).
  Та же прошивка собрана в WebAssembly; панель поддерживает мышь, касания,
  компьютерную клавиатуру и вход Web MIDI.
- Редактор: [веб-редактор](https://hugelton.github.io/Felucca/webapp/editor/).
  Его разработка перенесена в [Felucca-WebApp](https://github.com/hugelton/Felucca-WebApp).
- Сборка: [BUILDING.md](BUILDING.md).
- Проект также доступен на [itch.io](https://hugelton.itch.io/felucca).

### Возможности

- **Тринадцать движков**, перечисленных ниже, с собственными заводскими пресетами.
- **Четыре дорожки**, у каждой свой движок и звук; барабаны используют DRUM.
  Восемь голосов распределяются между дорожками. ALGORITHM выбирает дорожку на любой странице.
- **Секвенсор:** 64 шага на дорожку, аккорды, связки, акценты, слайды,
  вероятность срабатывания и ratchet-повторы — 2, 3 или 4 срабатывания в пределах шага.
  Есть piano roll и барабанная сетка: белые клавиши выбирают шаги, чёрные — линии.
  Автоматизация, ранее называвшаяся motion, записывает движения ручек по шагам;
  значок отмечает управляемые карточки. Живая запись петли поддерживает наложение.
  Для пошагового ввода остановите воспроизведение и нажмите REC на SEQ > STEP:
  клавиша запишет ноту и сдвинет курсор. Без REC клавиши только играют.
  Длительности указаны от четырёх тактов до 1/32. Загрузка звука не меняет паттерны.
- **Фиксация параметров на шаге:** удерживайте шаг на SEQ > STEP или в барабанной
  сетке и поверните ручку. EDIT при удерживаемом шаге очищает его фиксации.
  **SEQ > AUTO LIST** показывает фиксации и автоматизацию дорожки по шагам:
  можно менять шаг, параметр и значение, преобразовывать один тип в другой,
  добавлять и удалять записи. Удержание SAVE отменяет правку.
  При смене звука сохраняются фиксации параметров с тем же смыслом;
  при том же движке сохраняются все.
- **SEQ TOOLS:** удерживайте SEQ на страницах STEP, PATTERN, CHANCE или AUTOMATION.
  На клавишах доступны CLEAR, REVERSE, SHIFT < / >, RANDOM (новый ритм либо новые
  ноты выбранной гаммы с прежним ритмом) и COOK (небольшое изменение при каждом нажатии).
  На DRUM также есть BEAT и CLEAR, REVERSE, FILL, RANDOM для каждой линии.
  Каждое действие отменяется одним удержанием SAVE. OCT− возвращает дорожку
  к состоянию на момент открытия слоя.
- **Метроном и отсчёт:** CLICK выключен, работает при записи или постоянно;
  есть три уровня громкости. Перед записью из остановленного состояния можно
  отсчитать один или два такта. Щелчок идёт только в динамик и наушники,
  не в USB-аудио и не в паттерн.
- **Песни:** цепочки паттернов A–D.
- **Аккордовые клавиши:** одним пальцем играются трезвучия или септаккорды гаммы
  либо фиксированные формы аккордов с выбором расположения голосов.
  Работает с клавишами, MIDI-входом, записью и арпеджиатором.
- **Арпеджиатор:** UP, DN, UPDN, RND, ORD, REPEAT; для аккордов также DNUP, UP+8,
  CONV, DIVG, PINKY, THUMB, WALK и CHORD. Есть индикатор доли, 16 гамм,
  режим белых клавиш, glide и режимы MONO / LEGATO / UNISON.
- **Матрица модуляции:** четыре слота на дорожку; MIDI-контроллеры могут быть источниками.
- **Эффекты:** distortion и SLICER на каждой дорожке; посылы в chorus, delay
  и reverb (ROOM или SPRING); общий лимитер.
- **Слой FX:** удерживайте FX для повтора, реверса, проходов фильтра, остановки ленты,
  freeze и гармонайзера OCT UP / OCT DN с shimmer. Чёрные клавиши отключают дорожки.
  MENU > FX LATCH превращает эти действия в переключатели без удержания.
- **Быстрые слои:** удержание FX, GLO, SCL или EDIT открывает функции на клавишах
  и ручках; двойное нажатие закрепляет слой. Удержание REC открывает CLEAR
  последовательности дорожки, CLICK, COUNT-IN и CLICK LEVEL. Удержание SEQ
  на страницах секвенсора открывает SEQ TOOLS. SAVE отменяет одно действие;
  REC доступен на каждой странице. OCT+ подтверждает, OCT− возвращает назад.
  Доступные элементы плавно пульсируют вместо мигания.
- **Пресеты:** заводские звуки, 32 пользовательских слота и четыре проекта,
  которым можно дать имена на приборе. Звук FM6 сохраняет свой патч в обоих случаях.
  Загружаются проекты всех прежних версий. PRESETS меняет звук на страницах,
  не являющихся списками, а на SEQ перемещает курсор шага. MENU > RESTORE LAST
  восстанавливает музыку после выключения и включения; отдельное автосохранение
  записывается только при остановленном воспроизведении и отсутствии действий.
- **Экран:** плоский интерфейс, Inter Tight и значки Fukiai; стили FLAT и LINE.
  Десять палитр, включая серую, чёрно-белую, контрастную и NIGHT.
  Дорожки обозначены цифрами 1–4 в маленьких плашках. MENU > LARGE увеличивает
  карточки ручек, подписи и значения. Меню разбито на четыре вкладки.
  Заголовок отдельно показывает дорожку, воспроизведение и темп.
  Есть новый стартовый экран и отключение экрана при бездействии (MENU > SCREEN OFF).
- **Подсветка:** неактивные кнопки и клавиши тускло светятся для игры в темноте.
  MENU > LEDS: OFF, DIM LO, DIM HI или INV, похожий на заводской вариант.
  PLAY зелёный во время воспроизведения. Клавиши показывают ноты секвенсора
  и MIDI IN; при остановке на SEQ > STEP — ноты выбранного шага.
  Барабанная сетка выделяет шаги 1, 5, 9, 13. MENU > SCALE LEDS показывает гамму.
  При включении по клавишам проходит мягкая световая волна.
- **USB:** стандартный MIDI-вход и выход, а также стереоисточник аудио «Felucca»
  для компьютера на 44,1 или 48 кГц — частоту выбирает компьютер.
  Записывается мастер-выход, отдельный драйвер не нужен.
  MENU > USB LEVEL FIXED задаёт постоянный уровень. На macOS 13–15 выключите
  MENU > USB SERIAL, чтобы появился аудиовход.
- **MIDI:** входы USB и TRS. При ROUT CH1-4 каналы 1–4 играют дорожки 1–4,
  каналы 5–16 игнорируются; при ROUT SEL все каналы играют выбранную дорожку.
  Клавиши отправляют данные на канале дорожки. Поддерживаются pitch bend,
  sustain, panic и синхронизация от внутреннего источника, USB или TRS.
  CC: 5 GLIDE, 7 LEVEL, 10 PAN, 71 резонанс, 72/73/75 release/attack/decay,
  74 яркость, 91/93/94 посылы в reverb/chorus/delay.
- **Веб-инструменты:** все параметры, редактор шестиоператорного FM-патча,
  сетка шагов, микшер, библиотека пресетов, загрузка и запись сэмплов с обрезкой,
  настройки MENU, полное резервное копирование и восстановление,
  возврат к официальной прошивке и сама Felucca в браузере.

### Управление

![Органы управления FM-1 с Felucca](docs/controls.jpg)

- Нажмите кнопку страницы для перехода; ещё раз — для следующей страницы. HOME возвращает домой.
- Удерживайте FX, GLO, SCL или EDIT для быстрого слоя; SAVE — для отмены,
  HOME — для меню, SEQ — для песни. На STEP, PATTERN, CHANCE и AUTOMATION
  удержание SEQ вместо песни открывает SEQ TOOLS.
- Удерживайте REC на любой странице: F3 очищает последовательность дорожки
  (SAVE отменяет), G3 — CLICK, A3 — COUNT-IN, B3 — CLICK LEVEL.
  Короткое нажатие REC по-прежнему подготавливает дорожку к записи.
- Дважды нажмите FX, GLO, SCL, EDIT, REC или SEQ (TOOLS), чтобы закрепить слой;
  ещё одно нажатие закрывает его.
- На SEQ > STEP удерживайте шаг и вращайте KNOB 1–4 для фиксации параметров на нём.
- В диалогах и на страницах действий OCT+ выполняет действие, OCT− возвращает назад.
  В меню OCT+/OCT− меняют значение, HOME закрывает меню.
- Для сохранения звука остановите воспроизведение, нажмите SAVE, выберите слот
  ручкой KNOB 1, затем нажмите OCT+ дважды. Имя вводится клавишами.

### Меню

Удерживайте **HOME**. Начиная с 1.0.5 меню имеет четыре вкладки:
**DISPLAY** (от COLOR до LEDS и SCREEN OFF), **CONTROL** (от HOLD до BPM LOCK
и SCALE LEDS), **AUDIO** (SPEAKER EQ, USB LEVEL, CLICK, CLICK LEVEL, COUNT-IN)
и **SYSTEM** (USB SERIAL, RESTORE LAST, HARDWARE CALIBRATION, ABOUT).

ALGORITHM выбирает вкладку, PRESETS — строку. Любая KNOB 1–4 или OCT+/OCT−
меняет значение; OCT+ открывает HARDWARE CALIBRATION и ABOUT.
HOME закрывает меню. Значения новых настроек по умолчанию сохраняют прежнее
поведение. С 1.0.4 настройки от COLOR до USB SERIAL доступны во вкладке Settings
веб-редактора; с 1.0.5 они сгруппированы в те же вкладки и сохраняются так же.

- **COLOR:** GREY (оттенки серого, до 1.0.1 называлась MONO), GREEN, AMBER,
  ICE, VIOLET, ROSE, PAPER (светлая), HI-CON (контрастная), NIGHT
  (вид 0.9: чёрный фон и зеленоватый текст), MONO (чёрно-белая).
- **STYLE:** FLAT — заполненные карточки; LINE — области, разделённые тонкими линиями.
- **LARGE:** OFF/ON. На HOME и страницах значений четыре карточки становятся выше,
  получают обозначения K1–K4, крупные подписи и значения примерно вдвое больше.
  График превращается в полоску. Списки, piano roll, барабанная сетка и быстрые
  слои сохраняют расположение, но увеличивают подписи.
- **ANIM:** ON/OFF. При OFF изменения появляются сразу, без прокрутки цифр,
  плавного движения piano roll и световой волны при включении.
- **LEDS:** OFF — нет фонового свечения; DIM LO, DIM HI (по умолчанию), INV —
  неактивные светятся, активные темнеют. Доступные элементы пульсируют примерно
  до 60% обычной яркости, при DIM LO — до 30%.
- **SCREEN OFF:** NEVER, 5 MIN, 15 MIN, 30 MIN (по умолчанию), 60 MIN.
  После указанного времени без нажатий и вращений экран и подсветка выключаются;
  звук, секвенсор, MIDI и USB продолжают работать. Следующее действие только будит экран.
- **HOLD:** время удержания FX, GLO, SCL или EDIT до показа схемы слоя.
- **KNOB ACCEL:** OFF — один шаг на щелчок; ON — быстрое ровное вращение
  больших диапазонов даёт 2–4 шага на щелчок, до восьми при диапазоне больше 64.
  Работает и в слоях FX/GLO; списки не перескакивают. Каждый щелчок учитывается в обоих режимах.
- **FX LATCH:** при ON сочетание FX с клавишей эффекта включает его до повторного
  нажатия, макросы ручек остаются на месте, FX + OCT− выключает всё.
- **BPM LOCK:** при ON SELECT не меняет темп. Вместо этого удерживайте GLO
  и вращайте SELECT, нажмите F4 в слое GLO или используйте GLO > GLOBAL.
- **SCALE LEDS:** OFF/ON. Постоянно показывает гамму выбранной дорожки,
  чуть ярче выделяя тонику. Не работает для DRUM и SLICE.
- **SPEAKER EQ:** FLAT, LOWCUT или BASS+ — тембр динамика, не выключатель.
  Влияет также на наушники и USB-аудио, поэтому при записи оставляйте FLAT.
  Прошивка не может отключить динамик; подключение наушников отключает его.
- **USB LEVEL:** MASTER — MASTER регулирует и USB; FIXED — USB всегда на полном
  уровне, MASTER влияет только на динамик и наушники.
- **CLICK:** OFF (по умолчанию), REC (при подготовленной к записи дорожке), ON.
  Во время воспроизведения щелчок звучит на каждую долю, первая доля такта выше.
  **CLICK LEVEL:** LOW, MID (по умолчанию), HIGH; MASTER также влияет на громкость.
- **COUNT-IN:** OFF (по умолчанию), 1 BAR или 2 BARS. Если дорожка подготовлена
  к записи, PLAY сначала отсчитывает такты, даже при CLICK OFF. Нота в последней
  половине доли попадает на первый шаг. С внешней синхронизацией не работает.
- **USB SERIAL:** ON/OFF, применяется при закрытии меню с переподключением FM-1.
  OFF убирает последовательную консоль разработчика, оставляя аудио и MIDI;
  так macOS 13–15 видит аудиовход. MIDI, редактор и установщик работают в обоих режимах.
- **RESTORE LAST:** ON (по умолчанию) или OFF. При ON восстанавливается последняя
  музыка и показывается RESTORED. Автосохранение отделено от четырёх проектов:
  записывается после изменений, при остановке и 10 секундах бездействия,
  не чаще раза в минуту. OFF запускает стартовые звуки.
- **HARDWARE CALIBRATION** — аппаратная калибровка; **ABOUT** — сведения о проекте.

### Движки

В порядке, показанном на приборе:

- **ANALOG:** виртуальный аналоговый синтез; два осциллятора, шум, перегруз,
  резонансный фильтр нижних частот.
- **FM6:** классический шестиоператорный FM на основе Dexed. 32 алгоритма,
  полноценный патч на дорожку, редактируемый в веб-редакторе с импортом `.syx`;
  на приборе — макросы и схема алгоритма. SLOT выбирает F1–F8 или собственный OWN.
- **PHASE:** фазовые искажения, порт из CrispyZebra.
- **LOFI:** чиптюн — импульс, треугольник, пила, шум, 4-битная память волны,
  ступенчатая огибающая, sweep и арпеджио.
- **SAMPLE:** мультисэмплированные инструменты и три пользовательских слота.
- **VOICE:** формантный осциллятор, поющий гласные.
- **TRIO:** три осциллятора с кольцевой модуляцией и синхронизацией, многорежимный фильтр.
- **WHEEL:** электромеханический орган; регистры, перкуссия, щелчок клавиш,
  перегруз и вращающийся динамик.
- **GRAIN:** гранулярные текстуры из встроенных сэмплов либо пользовательского слота.
- **PHYS:** физические модели — модальные резонаторы, струны, ударные мембраны,
  резонирующие соседние струны.
- **NOISE:** аналоговый и цифровой шум: цветные шумы, треск, сдвиговый регистр,
  металлические тембры.
- **SLICE:** встроенный барабанный брейк, нота пианино или свой сэмпл,
  разрезанный на фрагменты по одному на клавишу. Ручная нарезка — на SLICES.
- **DRUM:** восемь линий собственных барабанных голосов Felucca с раскладкой
  General MIDI. KIT выбирает стандартный или один из пяти виртуально-аналоговых
  наборов в духе классических ритм-машин. **80:** глубокая синусоидальная бочка
  с длинным затуханием, шумовой малый и хай-хэты из шести прямоугольных волн.
  **10:** бочка со sweep, малый из белого шума, длинные хлопки и тарелка.
  **66:** мягкая округлая бочка, яркий малый, шумовые хай-хэты и конга.
  **55:** падающая по высоте бочка, высокие металлические хай-хэты и колокол.
  **77:** нарастающая бочка, хлопки из нескольких импульсов, клавесы и тарелка.
  Все звуки синтезируются, сэмплов нет. EDIT > LANES и LANES 2 регулируют уровни линий.

DIGITAL из 0.9 заменён FM6: прежние звуки проектов и пресетов преобразуются
при загрузке. Набор SAMPLE PERC удалён в 1.0.2; использовавшие его звуки
и проекты открываются с DRUM и той же раскладкой нот. Банк патчей FM6 B
удалён в 1.0.3: пользовательские пресеты хранят свой патч, а прежние B-патчи
переносятся при первом запуске 1.0.3.

В 1.0.4 у SLICE появился PIANO — средняя ДО из SAMPLE, рядом с BREAK.
С той же версии отсутствующий сэмпл (пустой пользовательский слот или набор,
не включённый в сборку) на SAMPLE/GRAIN/SLICE заменяется синусом нужной высоты;
экран однократно показывает NO SAMPLE. Наборы DRUM HAND, CYM и H+CYM убраны
в 1.0.5; прежние звуки и проекты используют соответственно 66, 10 и 77.

**SLICER** на странице FX каждой дорожки — синхронизированный с темпом
16-шаговый gate или stutter с 16 паттернами.

### Клавиатура гаммы

На странице **SCL** выберите **QNT = WHITE**, чтобы играть выбранную гамму
только белыми клавишами. SNAP сохраняет все клавиши, округляя их вниз к гамме.
C4 играет **ROOT**; соседние белые клавиши идут по ступеням выше и ниже.
Чёрные клавиши молчат, в том числе при живой записи и пошаговом вводе.
**TRN** транспонирует результат, кнопки октавы сдвигают на целые октавы.
QNT OFF возвращает обычную хроматическую клавиатуру.

QNT SEQ работает на клавишах как SNAP и при воспроизведении также отображает
ноты секвенсора на текущие ROOT/SCALE, не меняя сохранённые шаги.
Барабанные наборы никогда не квантуются.

Гаммы: хроматическая CHR, мажор MAJ, натуральный минор MIN, дорийская DOR,
миксолидийская MIX, мажорная пентатоника PEN, минорная пентатоника MPEN,
гармонический минор HARM, фригийская PHRY, лидийская LYD, локрийская LOC,
восходящий мелодический минор MEL, минорный блюз BLUES, целотоновая WHOLE,
уменьшённые полутон–тон DIMHW и тон–полутон DIMWH. Если ступеней не семь,
они продолжаются по белым клавишам без повторов; тоника не обязана совпадать
с каждой ДО. Барабаны и входящий MIDI сохраняют собственную раскладку.

Нажмите **SCL** ещё раз для **CHORD**. CHRD выбирает OFF, трезвучия или
септаккорды гаммы либо фиксированную форму; VOIC задаёт расположение голосов.

### Структура исходников

| Путь | Содержимое |
| --- | --- |
| `firmware/` | `src/` — приложение, `hal/` — аппаратный слой, `loader/` — загрузчик обновления |
| `tools/` | Сборка, генераторы, упаковка, установщик и загрузчик сэмплов |
| `assets/` | Шрифт интерфейса, имена значков, инструментальные сэмплы CC0 |
| `web/` | Установщик, прежний редактор и эмулятор `web/emu/`; новый редактор — [Felucca-WebApp](https://github.com/hugelton/Felucca-WebApp) |
| `tests/` | Тесты на компьютере сборки |
| `LICENSES/` | Лицензии шрифтов, значков, перенесённого DSP и файлов SDK |

### Если FM-1 не запускается

После прерванного обновления при чёрном экране проверьте, видит ли компьютер
устройство **WL80UBOOT** или USB-накопитель с ID **4C4A:8057**.
Это встроенный режим загрузки микросхемы; прибор можно восстановить.

- Сначала попробуйте другой USB-кабель с передачей данных, закройте остальные
  MIDI-приложения и снова запустите веб-установщик.
- Если режим загрузки сохраняется, [FM-1 Transporter](https://github.com/kurogedelic/FM-1-transporter)
  читает и записывает Flash с Mac через Seeed XIAO RP2040, соединённый тремя
  проводами с USB-линиями FM-1. Сначала сохраните Flash, затем запишите
  официальную прошивку M-VAVE `FM-1.fwsc`.
- Вопросы об оригинале: [Issues](https://github.com/hugelton/Felucca/issues).

### Поддержка оригинала

Если Felucca полезна, [поддержка на GitHub](https://github.com/sponsors/hugelton)
или пожертвование на [itch.io](https://hugelton.itch.io/felucca) помогает её развитию.

Issues предназначены для воспроизводимых ошибок, по одной на запись.
Идеи и пожелания — в [Discussions](https://github.com/hugelton/Felucca/discussions);
запросы функций из Issues будут перенесены туда. Pull request приветствуются.
Правила исходного проекта сохранены в
[его CONTRIBUTING.md на базовом коммите](https://github.com/joshbartlettband-web/felucca-rainbow/blob/752452d0950ca984dda607c0c742da793a5f75e3/CONTRIBUTING.md).

### Авторы и использованные компоненты

- **[Hügelton Instruments](https://hugelton.com)** — Leo Kuroshita,
  [@kurogedelic](https://github.com/kurogedelic): Felucca; волны PHASE,
  перенесённые на C из [CrispyZebra](https://github.com/hugelton/CrispyZebra)
  (GPL-3.0); голоса и наборы DRUM; Hügelton Sample Pack — барабанные сэмплы,
  GPL-3.0-only, не CC0; шрифт значков [Fukiai](https://github.com/hugelton/Fukiai)
  ([MIT](LICENSES/MIT-Fukiai.txt)).
- Шрифты: [Inter Tight](https://github.com/rsms/inter-tight), The Inter Project Authors,
  [SIL OFL 1.1](LICENSES/OFL-InterTight.txt); подписи эмулятора —
  [DotGothic16](https://github.com/fontworks-fonts/DotGothic16), The DotGothic16
  Project Authors, [SIL OFL 1.1](LICENSES/OFL-DotGothic16.txt).
- Сэмплы: [Versilian Studios](https://versilian-studios.com/),
  [VSCO-2 Community Edition](https://github.com/sgossner/VSCO-2-CE)
  и [VCSL](https://github.com/sgossner/VCSL), CC0 1.0; наборы SAMPLE и PIANO
  у SLICE. [Источники](assets/samples-cc0/ATTRIBUTION.txt).
- VOICE: на основе [klattsch](https://github.com/tgies/klattsch) Tony Gies (MIT);
  формантные данные Klatt (1980) и Hillenbrand et al. (1995).
- PHYS: модели из [DaisySP](https://github.com/electro-smith/DaisySP), Electrosmith
  и Emilie Gillet ([MIT](LICENSES/MIT-DaisySP.txt)), и
  [eurorack](https://github.com/pichenettes/eurorack) Emilie Gillet
  ([MIT](LICENSES/MIT-Rings.txt)).
- FM6: msfa из [Dexed](https://github.com/asb2m10/dexed), Google Inc.
  и Pascal Gauthier ([Apache-2.0](LICENSES/Apache-2.0-msfa.txt)).
- Эмулятор: по примеру [X0X](https://github.com/charlesvestal/fm1-x0x)
  от [charlesvestal](https://github.com/charlesvestal), GPL-3.0.
- Формат пакета и загрузочные файлы: [JieLi AC79 SDK](https://gitee.com/Jieli-Tech/fw-AC79_AIoT_SDK),
  [Apache-2.0](LICENSES/Apache-2.0.txt). Три файла SDK включены в каждый пакет;
  в исходном описании они не распространялись отдельными файлами дерева исходников.
- Участники: [keremimo](https://github.com/keremimo) — гаммы на белых клавишах, #2;
  [ChanceTheMaker](https://github.com/ChanceTheMaker) — TRS MIDI, bend, sustain,
  синхронизация, палитры, избранное и экранные настройки редактора, #8, #10, #11, #12;
  [andreahaku](https://github.com/andreahaku) — запись и обрезка сэмплов, #29,
  ручная нарезка SLICE и тесты, #27, #22;
  [spinkham](https://github.com/spinkham) — исправление запуска проектов 0.9, #111;
  [zednaked](https://github.com/zednaked) — ratchet-повторы, #100;
  [jasonpersinger](https://github.com/jasonpersinger) — исправление щелчка ROOM, #121.

### Лицензия

Свободное ПО: [GPL-3.0-only](LICENSE), включая Hügelton Sample Pack.
Шрифты и перенесённый DSP сохраняют собственные лицензии:
[LICENSES](LICENSES), [LICENSING.md](LICENSING.md).

M-VAVE и FM-1 — товарные знаки соответствующих владельцев.
Felucca не связана с ними и ими не одобрена.

Copyright (C) 2026 Leo Kuroshita (@kurogedelic), Hügelton Instruments
