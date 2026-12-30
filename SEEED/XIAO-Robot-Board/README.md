# XIAO Robot Board — field service sheet

[← SEEED index](../README.md) · [GEAR](../../README.md) · [Machine-readable specification](SPEC.json) · [SPEC contract](../../SPEC.md)

## 1. Identification

Standalone Seeed board `100025987`. Standard module is XIAO ESP32-S3 Plus with 8 MB PSRAM and 16 MB flash. Kit examples describe the carrier only. No particular motors, servos or battery are presumed attached.

**Role** — Distributed control, small actuators and mobile robotics.

## 2. Service-relevant baseline

**VERIFIED** — Manufacturer board configuration. **Start with loads and battery disconnected.**

- Two GC9112 H-bridges drive two 5 V DC channels. Each has a two-pin motor connection and a six-pin encoder motor option. Encoder A/B levels are 3.3 V.
- Four PWM servo channels use 5 V power and 3.3 V signaling. V1.0 sheet 6 marks the shared Motor_5V path Imax 4 A. **PENDING** continuous rail, per-driver peak and per-servo allowances. Never budget 4 A per port or substitute a kit motor stall rating.
- Main USB-C accepts 5 V and provides onboard charging for a compatible 7.4 V nominal 2S LiPo. V1.0 sheet 3 annotates ICHG at 0.525 A. Check the installed revision and pack. The XIAO USB-C is the controller programming port.
- LSM6DS3TR-C combines three accelerometer and three gyro axes. I²C target `0x6A`, WHO_AM_I register `0x0F` expects `0x6A`. Grove provides two I²C ports, UART and RGB. XIAO provides Wi-Fi and BLE.

| Function | ESP32 GPIO in Seeed examples |
| --- | --- |
| M1 drive / encoder A,B | 2, 3 / 4, 41 |
| M2 drive / encoder A,B | 11, 12 / 13, 9 |
| Servo 1, 2, 3, 4 | 42, 8, 1, 7 |
| SDA, SCL / UART TX, RX | 5, 6 / 43, 44 |
| Key / RGB / ADC / IMU heater | 38 / 40 / 10 / 39 |

Read the module marking first. For example, D11 means GPIO38. Leave heater and drive outputs inactive during identification.

## 3. Current field status

OBSERVED — Standalone board identified. PCB revision, fitted MCU and peripheral population remain PENDING.

PENDING — Current operating condition. The 2026-12-30 review covers documentation and operator reports only.

## 4. Non-invasive field checks

- [ ] With all power removed inspect polarity markings and connectors. Isolate moving parts and unplug loads before powering unknown firmware.
- [ ] Use a known-good data cable and the guide’s powered USB setup. Check supply and serial enumeration without a battery. Stop for heating or resets.
- [ ] Inspect existing serial output and check whether the key and IMU report data. Leave firmware unchanged during triage.
- [ ] Before connecting a load, establish startup and stall current against verified rail and driver limits. Keep a physical disconnect accessible. Test one unloaded channel at a time only after clearance.

## 5. Fault evidence and working hypotheses

No confirmed field fault recorded. These are **INFERRED** possibilities for triage.

| If you see | Possible cause | Check first |
| --- | --- | --- |
| Controller resets when motion starts | Shared rail droop | Remove loads and compare idle behavior. Do not stall motors. |
| IMU fails identity check | Bus conflict or wrong board | Isolate Grove peripherals and check the address and pin map. |
| No serial port | Charge-only cable or inadequate USB supply | Check selected USB connector, cable and power switch. |

## 6. Service route

Remove power for wiring changes. Stop on pack damage, uncommanded motion or abnormal heating. Preserve firmware before using Arduino or ESP-IDF. For authorized testing with loads removed, use Seeed’s button/serial example first and IMU example second. Skip motion sketches. Match V1.0 drawings to the actual board before relying on current annotations. Refer charger or driver faults to Seeed.

## 7. Manuals and technical references

- [Standalone XIAO Robot Board](https://www.seeedstudio.com/XIAO-Robot-Board-p-7055.html) — SKU 100025987, specifications and hardware overview.
- [XIAO Robot Board schematic](https://files.seeedstudio.com/wiki/xiao_gadgets_xiao_robot_kit/Getting_Started/Resources/XIAO_Robot_Board_V1_0_SCH_261111.pdf) — Sheets 1, 3, 4 and 6, charger, power mux and motor driver (V1.0).
- [Carrier mapping and firmware examples](https://wiki.seeedstudio.com/xiao_robot_kit_getting_started/) — On-board peripheral pin mapping, power notes, Examples 1–4 and Resources.

## 8. Open questions / next review

- [ ] Match board revision, MCU module, firmware and attached peripherals with power off.
- [ ] Check pack chemistry, polarity, protection and connector before battery use.
- [ ] Obtain continuous and transient channel limits, total rail budget and derating for the fitted board before loading.
