# RT-AX86S — field service sheet

[← ASUS index](../README.md) · [GEAR](../../README.md) · [Machine-readable specification](SPEC.json) · [SPEC contract](../../SPEC.md)

## 1. Identification

ASUS RT-AX86S, AX5700 dual-band Wi-Fi 6. Read the suffix on the label. Exclude RT-AX86U and Pro images and port maps.

**Role** — Local routing, wired switching and Wi-Fi access.

## 2. Service-relevant baseline

**VERIFIED** — RT-AX86S rows and model manual.

| Lookup | S variant |
| --- | --- |
| CPU and memory | Dual core at 1.8 GHz, 512 MB RAM, 256 MB flash. |
| Ethernet | One WAN and four LAN RJ45 ports, each 10/100/1000 Mb/s. No dedicated 2.5 GbE jack. |
| USB | One USB 3.2 Gen 1 and one USB 2.0. |
| Radio | 2.4 GHz 3×3 up to 861 Mb/s, 5 GHz 4×4 up to 4,804 Mb/s. PHY rates exceed usable throughput. Channel widths up to 160 MHz where supported. |
| Modes | Router, access point, repeater, media bridge or AiMesh node. Management address depends on mode. |
| Adapter | Listed DC outputs are 12 V / 3 A or 19.5 V / 2.31 A. Use only the matching original supply. Never try the two voltages in turn. Ambient 0–40 °C. |

## 3. Current field status

OBSERVED — Operator identified the S model. Installed firmware, hardware revision and active mode remain PENDING.

PENDING — Current operating condition. The 2026-12-30 review covers documentation and operator reports only.

## 4. Non-invasive field checks

- [ ] Check adapter label, switch, LED toggle and link indicators before disturbing cables.
- [ ] Use a known-good wired LAN connection. Find the management IP from the gateway in router mode or upstream DHCP leases in AP mode. Sign into the local Web GUI.
- [ ] Before reboot, inspect System Log → General Log, Wireless Log, DHCP Leases and Routing Table. Logs reset at reboot. Keep copies private.
- [ ] Compare LAN reachability, WAN lease and DNS. If available, Network Tools → Network Analysis offers ping, traceroute and nslookup. Use authorized destinations only.

## 5. Fault evidence and working hypotheses

No confirmed field fault recorded. These are **INFERRED** possibilities for triage.

| If you see | Possible cause | Check first |
| --- | --- | --- |
| Wired LAN works, internet fails | WAN lease or DNS | Compare WAN state with IP versus name reachability. |
| No visible LEDs | Indicators disabled | Check LED toggle and wired link. |
| Power LED flashes slowly | Rescue mode | Confirm pattern and previous firmware operation. |

## 6. Service route

Save settings privately before changes. Use normal ASUSWRT firmware upgrade for a functioning router. After a failed flash, follow §5.2 over wired LAN with the RT-AX86S image and ASUS Firmware Restoration utility. From power off, hold Reset while restoring power and release on slow power LED flash. Keep power stable. Avoid factory reset during diagnosis. Escalate failed recovery to ASUS.

## 7. Manuals and technical references

- [ASUS AX86 series specifications](https://www.asus.com/networking-iot-servers/wifi-routers/asus-wifi-routers/rt-ax86u/techspec/) — RT-AX86S rows for processor, memory, ports and power, shared radio and operating modes.
- [RT-AX86S user guide](https://dlcdnets.asus.com/pub/ASUS/wireless/RT-AX86S/E19942_RT-AX86S_UM_WEB.pdf?model=rt-ax86s) — pp. 7–8 and §§4.6, 4.7, 5.2 (E19942).
- [ASUSWRT network analysis](https://www.asus.com/ca-en/support/faq/1011924/) — LAN access and Network Tools, conditional on firmware.
- [RT-AX86S support](https://www.asus.com/supportonly/rt-ax86s/helpdesk_download/) — Model downloads and utilities.

## 8. Open questions / next review

- [ ] Read the hardware revision, firmware build, operating mode and matching adapter output.
- [ ] Check which diagnostic menus are present and confirm backup availability before service.
