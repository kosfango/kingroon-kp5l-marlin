# Kingroon KP5L · Marlin 2.1.3 TFT2

> **No BLTouch?** Use the [separate Z-min release · EN / RU](https://github.com/kosfango/kingroon-kp5l-marlin/releases/tag/v2.1.3-tft2-zmin) and [its source branch](https://github.com/kosfango/kingroon-kp5l-marlin/tree/no-bltouch). Requires an active-low physical Z-min switch on PA11. Check M119 before homing. The builds below use BLTouch.

[**Download firmware**](https://github.com/kosfango/kingroon-kp5l-marlin/releases/tag/v2.1.3-tft2) · [Инструкция на русском](README.ru.md) · [Build from source](#build-from-source) · [GPL v3](LICENSE)

Community firmware for the **Kingroon KP5L with a portrait 2.4″ display and BLTouch**. The two packages contain the same printer settings and both languages. Choose the language you want to appear first.

| Download | Default | Second language |
| --- | --- | --- |
| [English · EN](https://github.com/kosfango/kingroon-kp5l-marlin/releases/download/v2.1.3-tft2/KP5L-2.1.3-TFT2-EN.zip) | English | Русский |
| [Русский · RU](https://github.com/kosfango/kingroon-kp5l-marlin/releases/download/v2.1.3-tft2/KP5L-2.1.3-TFT2-RU.zip) | Русский | English |

Each ZIP contains **Robin_nano.bin**. Extract just one package. To switch languages over USB, send `M414 S0` for the default or `M414 S1` for the second language. Save with `M500` if needed. EEPROM stores a language index, so an existing selection may override the default.

## Check your hardware first

> **KP5L printers vary.** Verify the board profile, motor directions, steps and probe wiring before flashing. The [Robin Nano V2 / TMC2209 profile in PR #858](https://github.com/MarlinFirmware/Configurations/pull/858) uses different settings. A mismatched profile can cause a crash during homing.

| Component | This build |
| --- | --- |
| Board profile | `BOARD_MKS_ROBIN_NANO` (V1 pin map), STM32F103VE target, Robin Nano SD bootloader |
| Display | MKS Robin TFT24, 240 × 320, 270° rotation, black theme |
| Motion | Cartesian, 310 × 310 × 330 mm, TMC2208 standalone profile |
| Steps/mm | X 160 · Y 160 · Z 800 · E 798 |
| Probe | BLTouch, PA8 servo, PA11 Z-min, safe Z homing, X +30 / Y 0 mm |
| Leveling | Bilinear 4 × 4, double probing, 10 mm fade, valid mesh enabled after G28 |
| Extrusion | Linear Advance K 0.084, M600 filament change, M125 pause |
| Input shaping | X and Y 40 Hz, damping 0.15 |
| USB serial | 250000 baud |

The board and driver names describe the firmware configuration. The exact chip markings on the reference machine have not been verified. Laser control is disabled. The probe Z offset defaults to **0.00 mm** and must be checked on your machine.

## What changed in TFT2

- The status screen displays X, Y and Z on one line. Each value starts seven pixels after its label, including low heights such as `Z 0.60`.
- Switching between keypad and slider clears the previous controls and touch regions. The decimal key sits to the right of zero.
- The STM32F1 display uses DMA1 channel 1. The TFT buffer is 9,600 words to leave more RAM available.

**Test status.** The previous TFT build ran on the reference KP5L. Both TFT2 variants were compiled and checked locally. The final spacing change and the English-first build still need on-printer verification.

## Install and verify

1. Finish any print. Record the output of `M115`, `M503`, `M851`, `M900`, `M593` and `M420 V`. Keep a known working firmware file for rollback. Do not replay the entire report as commands, since some lines can start heating.
2. Compare the downloaded archive with [SHA256SUMS.txt](https://github.com/kosfango/kingroon-kp5l-marlin/releases/download/v2.1.3-tft2/SHA256SUMS.txt). Copy **Robin_nano.bin** to the root of a FAT32 microSD card. Eject it safely.
3. Let the hotend cool, disconnect USB and turn off the printer. Insert the card, power on and wait for the update to finish. Do not interrupt power. Calibrate touch if prompted.
4. Verify `M115` and compare `M503` with your backup. TFT and TFT2 share EEPROM V91. An older V87 installation will reset its settings. Avoid `M502` unless you intend to reset calibration.
5. Confirm plausible cold temperatures, test the endstops and BLTouch, then supervise the first homing with power-off within reach. Check the nozzle clearance and calibrate Z offset before printing.
6. If the mesh is missing or the mechanics changed, stabilize the bed at printing temperature, run `G28`, `G29`, then `M500`. Check all 16 points with `M420 V`. Supervise the first layer.

## Build from source

Use Python 3 and PlatformIO Core (tested with 6.2.0). From the repository root run the following commands. Replace `en` with `ru` for the Russian default. The checked-in default is Russian.

```sh
python language.py en
pio run -e mks_robin_nano_v1v2
```

The script changes the two language definitions in the working tree. Copy `.pio/build/mks_robin_nano_v1v2/Robin_nano.bin` before switching languages and rebuilding. Use the Robin Nano image for SD updates.

## Credits and license

Based on [Marlin 2.1.3](https://github.com/MarlinFirmware/Marlin/releases/tag/2.1.3) and the KP5L configuration attributed to woxem, with earlier work credited to Igor Samatov. See the [upstream README](README-Marlin.md) and [GNU GPL v3 license](LICENSE). This community project is independent of Kingroon.
