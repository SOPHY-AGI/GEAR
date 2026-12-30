# Jetson AGX Orin 64 GB Developer Kit — field service sheet

[← NVIDIA index](../README.md) · [GEAR](../../README.md) · [Machine-readable specification](SPEC.json) · [SPEC contract](../../SPEC.md)

## 1. Identification

NVIDIA developer kit with T234 SoC. Match both module and carrier before selecting a flash target. Carrier designators below refer to the NVIDIA reference layout.

**Role** — Local inference, multimodal processing and embodied AI orchestration.

## 2. Service-relevant baseline

**VERIFIED** — Developer kit specifications and R36.4.4 reference tables.

| Lookup | Reference behavior |
| --- | --- |
| Compute | 12 Arm Cortex-A78AE cores, Ampere GPU with 2,048 CUDA and 64 Tensor cores. Shared 64 GB LPDDR5, 256-bit bus, peak 204.8 GB/s. |
| Power | Prefer bundled USB PD on J24 or J40. The how-to lists a 20 V / 4.5 A PD profile. The v1.2 carrier document mentions a 19 V adapter. Check the supplied unit label. J41 alternative on SP-10900-001 v1.2 is 7–20 V DC, center positive, 5.5 mm OD / 2.5 mm ID. Verify carrier first. |
| Modes | AGX 64 GB mode IDs 0 / 1 / 2 / 3 map to MAXN / 15 / 30 / 50 W. Default 2. MAXN lacks a fixed budget. Size the supply for the system including peripherals. |
| Cooling | Non-industrial CPU/GPU trip table gives software/hardware throttling at 99/103 °C and shutdown at 104.5/105 °C. These are protective junction thresholds. Check actual BSP trips and keep airflow clear. |
| USB and display | J40 beside the GPIO header handles host or device including flashing. J24 above the jack is host-only for data. Both are Gen 2. Type-A pairs are Gen 2 by Ethernet and Gen 1 by GPIO. J26 Micro-B gives debug UART at 115200 baud. J18 is DisplayPort. |
| Storage and PCIe | 64 GB eMMC 5.1, J10 microSD, J1 M.2 M-key x4, J505 E-key x1, J6 x16 slot wired x8. PCIe Gen4. |
| Network and vision | J17 up to 10GBASE-T. J509 carries 16 MIPI CSI-2 lanes. Verify camera adapter and driver. |
| CAN | J30 physical RX/TX pins 29/31 for CAN0 and 37/33 for CAN1. Check pinmux. Fit a compatible 3.3 V transceiver before CANH/CANL. |

JetPack 6.2.1 bundles Jetson Linux 36.4.4. NVIDIA also documents separate compute stack installation, so verify the BSP independently.

## 3. Current field status

OBSERVED — Prior deployment reports name a Samsung 990 PRO 2 TB NVMe and JetPack 6.2.1. Current root device and L4T release remain PENDING.

PENDING — Current operating condition. The 2026-12-30 review covers documentation and operator reports only.

## 4. Non-invasive field checks

- [ ] Inspect fan, vents and supply. Stop workload on fan failure or repeated thermal trips.
- [ ] Read `head -1 /etc/nv_tegra_release` and `dpkg-query -W nvidia-l4t-core nvidia-jetpack`. A missing metapackage alone is inconclusive.
- [ ] Check `sudo nvpmodel -q` and observe `tegrastats` briefly under the existing workload. Record profile and temperatures.
- [ ] Compare `findmnt -no SOURCE /`, `lsblk -o NAME,SIZE,MODEL,MOUNTPOINTS`, `lspci` and `lsusb -t`. Keep device logs private.

## 5. Fault evidence and working hypotheses

No confirmed field fault recorded. These are **INFERRED** possibilities for triage.

| If you see | Possible cause | Check first |
| --- | --- | --- |
| Host sees no recovery device | Wrong USB role or cable | Use a data cable at J40 and check host `lsusb`. |
| Inference slows | Mode cap or heat | Compare clocks and temperatures with the selected profile. |
| NVMe present but unexpected root | Boot target changed | Compare mounted root with block inventory before writing. |

## 6. Service route

Preserve boot media and backups first. For authorized host recovery, connect J40. With power off hold Force Recovery, apply power at J24, press Power if needed, then release. Verify host detection before selecting the matching board and storage in SDK Manager. Flashing can erase data. Refer persistent power or cooling faults to NVIDIA.

## 7. Manuals and technical references

- [Jetson Orin specifications](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) — Developer Kit and AGX Orin 64GB columns.
- [Carrier layout](https://docs.nvidia.com/jetson/agx-orin-devkit/user-guide/latest/hardware-layout.html) — Connector list and locations.
- [Developer kit how-to](https://docs.nvidia.com/jetson/agx-orin-devkit/user-guide/latest/howto.html) — USB roles, PD source, debug UART and Force Recovery.
- [NVIDIA download center](https://developer.nvidia.com/embedded/downloads) — Search SP-10900-001, AGX Orin Developer Kit Carrier Board Specification, power features and §3.6 (v1.2).
- [Power and thermal management](https://docs.nvidia.com/jetson/archives/r36.4.4/DeveloperGuide/SD/PlatformPowerAndPerformance/JetsonOrinNanoSeriesJetsonOrinNxSeriesAndJetsonAgxOrinSeries.html) — NVP Model Clock Configuration for AGX Orin 64GB and Thermal Specifications (36.4.4).
- [Controller Area Network](https://docs.nvidia.com/jetson/archives/r36.4.4/DeveloperGuide/HR/ControllerAreaNetworkCan.html) — J30 pin table and transceiver requirements (36.4.4).
- [JetPack 6.2.1](https://developer.nvidia.com/embedded/jetpack-sdk-621) — Release overview and alternative compute stack installation (6.2.1).
- [Flashing support](https://docs.nvidia.com/jetson/archives/r36.4.4/DeveloperGuide/SD/FlashingSupport.html) — Board configuration, backup and external NVMe (36.4.4).
- [Partition configuration](https://docs.nvidia.com/jetson/archives/r36.4.4/DeveloperGuide/AR/BootArchitecture/PartitionConfiguration.html) — AGX Orin partition files and processor naming (36.4.4).

## 8. Open questions / next review

- [ ] Match module and carrier part numbers and revisions against NVIDIA documentation.
- [ ] Record BSP, JetPack packages, nvpmodel profile, boot device and current NVMe configuration privately.
- [ ] Verify actual cooling trips, pinmux and transceiver before integration.
