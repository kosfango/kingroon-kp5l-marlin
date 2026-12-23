# Kingroon KP5L · Marlin 2.1.3 TFT2 · Physical Z-min

[Русский](README.ru.md) · [Release and checksums](https://github.com/kosfango/kingroon-kp5l-marlin/releases/tag/v2.1.3-tft2-zmin) · [BLTouch edition](https://github.com/kosfango/kingroon-kp5l-marlin/tree/main)

> **Requires a physical Z-min switch on PA11, active LOW.** This variant has no BLTouch support. It has been compiled and checked in software only. Verify the switch before any homing, printing or tramming. An open wire can prevent the printer from stopping.

| Download | Default language | Second language |
| --- | --- | --- |
| [EN · No BLTouch](https://github.com/kosfango/kingroon-kp5l-marlin/releases/download/v2.1.3-tft2-zmin/KP5L-2.1.3-TFT2-NoBLTouch-EN.zip) | English | Russian |
| [RU · Без BLTouch](https://github.com/kosfango/kingroon-kp5l-marlin/releases/download/v2.1.3-tft2-zmin/KP5L-2.1.3-TFT2-NoBLTouch-RU.zip) | Russian | English |

## Hardware and behavior

- MKS Robin Nano V1 pin map, STM32F103VE target, Robin Nano SD bootloader. Portrait MKS Robin TFT24, 240 × 320.
- 310 × 310 × 330 mm. TMC2208 standalone profile. Steps/mm X160 Y160 Z800 E798. Z homes toward minimum, INVERT_Z_DIR false.
- Z-min uses a pull-up. A normally open dry contact connects the signal to ground when pressed. Verify the board pinout with power disconnected. Do not use these binaries with an active-high switch, Z-max homing, a probe in place of the switch, or a different motor profile.
- Manual bed tramming at four corners and the center. No automatic mesh, probe offsets or automatic leveling after G28. Remove G29, M420 and M851 from start code. Set nozzle clearance mechanically.
- Linear Advance K 0.084, X/Y input shaping at 40 Hz with damping 0.15, M600 and M125. TFT2 includes single-row coordinates and keypad redraw fixes.

## Installation and first start

1. Save M115 and M503 output, any existing mesh and a known working firmware. Check compatibility before switching variants. EEPROM may reset. Never replay a complete settings dump or restore old probe values.
2. Extract one archive. Copy only Robin_nano.bin to the root of a FAT32 microSD and eject safely. Cool the hotend, disconnect USB, power off and insert the card. Power on and let the update finish.
3. Check M115 for **KP5L Z-min** and confirm plausible cold temperatures. Connect at 250000 baud. With the nozzle safely above the bed and motors stationary, run M119 with the Z switch released, pressed and released again. **z_min must read open → TRIGGERED → open.** Check X and Y as well. Stop if the result differs.
4. Verify that the switch physically trips before the nozzle can hit the bed. Check each direction and supervise the first homing with power-off within reach. Adjust the stop and tram the bed manually. Verify settings before M500 and supervise the first layer.

## Build

Use Python 3 and PlatformIO Core on the **no-bltouch** branch or the source archive for this tag. Replace en with ru to change the default. M414 S0 selects the default language, M414 S1 selects the other.

```sh
python language.py en
pio run -e mks_robin_nano_v1v2
```

Output is .pio/build/mks_robin_nano_v1v2/Robin_nano.bin. Copy it before changing languages.

Based on [Marlin 2.1.3](https://github.com/MarlinFirmware/Marlin/releases/tag/2.1.3), the KP5L configuration attributed to woxem and earlier work by Igor Samatov. [Upstream README](README-Marlin.md) · [GPL v3](LICENSE).
