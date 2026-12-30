# reTerminal (CM4) — field service sheet

[← SEEED index](../README.md) · [GEAR](../../README.md) · [Machine-readable specification](SPEC.json) · [SPEC contract](../../SPEC.md)

## 1. Identification

Original Seeed Studio reTerminal with Raspberry Pi Compute Module 4. Exclude reTerminal DM images and pinouts.

**Role** — EARS processing, human-machine interface and distributed computing.

## 2. Service-relevant baseline

**VERIFIED** — Standard configuration. Check the installed module separately.

| Lookup | Manufacturer reference |
| --- | --- |
| Power and heat | USB-C 5 V DC, supply rated at least 3 A. Quick start also shows 4 A. System 0–70 °C, LCD 0–60 °C. |
| Compute | BCM2711, four Cortex-A72 cores at 1.5 GHz, 4 GB LPDDR4, 32 GB eMMC. |
| HMI | 5-inch capacitive IPS touch panel, 1280 × 720 landscape. Micro-HDMI output and two-lane MIPI CSI input. |
| Network and USB | Gigabit Ethernet, dual-band Wi-Fi, Bluetooth 5.0/BLE, two USB 2.0 Type-A host ports. |
| Internal devices | PCF8563T RTC, LIS3DHTR accelerometer, LTR-303ALS-01 ambient light, ATECC608A secure element. See revision table for expander and secure element changes. |
| 40-pin header | Physical 16 → GPIO23, 19 → GPIO10, 21 → GPIO9. Seeed gives 16 mA per GPIO and 50 mA combined. Verify orientation and overlays before wiring UART, SPI, I²C or PWM. |
| Rear expansion | Lists 26 GPIOs, USB 2.0, PoE and PCIe Gen2 x1. The interface guide flags PCIe as reserved. PENDING usability. Do not assume direct PoE input. |

## 3. Current field status

OBSERVED — Original reTerminal reported with marking `211-210815`. Its meaning is PENDING. It establishes neither SKU nor PCB revision nor serial identity.

PENDING — Current operating condition. The 2026-12-30 review covers documentation and operator reports only.

## 4. Non-invasive field checks

- [ ] Confirm orientation against the pinout drawing with the display toward the indicated side. Inspect power and cables.
- [ ] Read `cat /etc/os-release`, `uname -r`, `free -h` and `lsblk -o NAME,SIZE,TYPE,MOUNTPOINTS`. Usable memory alone cannot identify the exact SKU.
- [ ] Check time with `timedatectl`, touch enumeration in `/proc/bus/input/devices` and kernel driver messages. Compare touch, LCD and external video separately.
- [ ] Save a private image and driver configuration before considering an OS change. Keep the working touchscreen stack intact.

## 5. Fault evidence and working hypotheses

No confirmed field fault recorded. These are **INFERRED** possibilities for triage.

| If you see | Possible cause | Check first |
| --- | --- | --- |
| External video works, panel dark | Panel driver or backlight | Check boot overlays and driver versions. |
| Touch fails after update | Kernel and driver mismatch | Compare input devices with the last working image. |
| Clock resets offline | RTC or backup path | Compare RTC and system time before network sync. |

## 6. Service route

For authorized eMMC recovery only, follow the original reTerminal guide. Power down before opening, set the boot switch per its diagram, connect USB-C data to the host and run rpiboot. Identify the exposed disk and back it up before imaging. Disconnect power, restore switch position and reassemble. Restore matched Seeed drivers and test touch before return to service. Refer connector damage to Seeed.

## 7. Manuals and technical references

- [Original reTerminal wiki](https://wiki.seeedstudio.com/reTerminal/) — Revision table, specifications, pinout, flashing and driver installation.
- [Hardware and interfaces](https://wiki.seeedstudio.com/reTerminal-hardware-interfaces-usage/) — 40-pin GPIO and SPI examples, rear expansion caveat.
- [Header orientation diagram](https://files.seeedstudio.com/wiki/ReTerminal/pinout-v2.jpg) — Original reTerminal pinout linked from Seeed wiki.

## 8. Open questions / next review

- [ ] Verify installed CM4, RAM, eMMC, SKU and carrier revision.
- [ ] Record OS, kernel, overlays, driver versions and a working touch baseline before any image change.
- [ ] Check rear expansion support against the fitted board and adapter.
