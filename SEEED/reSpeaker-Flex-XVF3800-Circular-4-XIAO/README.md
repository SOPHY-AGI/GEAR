# reSpeaker Flex XVF3800 Circular-4 with XIAO ESP32S3 — field service sheet

[← SEEED index](../README.md) · [GEAR](../../README.md) · [Machine-readable specification](SPEC.json) · [SPEC contract](../../SPEC.md)

## 1. Identification

Seeed SKU `100070894`. Separate circular mic PCB and XVF3800 core joined by FPC, with XIAO ESP32-S3 fitted. Check both geometry and host option before choosing an image.

**Role** — Distributed auditory sensing and EARS integration.

## 2. Service-relevant baseline

**VERIFIED** — SKU baseline and image-specific behavior.

| Lookup | What to expect |
| --- | --- |
| Array | Four PDM MEMS microphones, 44 mm spacing, 73 mm diameter. Locking 24-pin FPC at 0.5 mm pitch. Power off before touching the latch. |
| Power and audio | 5 V via USB-C or designated 5 V JST. Only the dedicated 12 V input accepts 12 V. Identify the separate two-pin speaker output first. Headphones use the 3.5 mm jack. |
| DSP and radio | XVF3800 beamforming, 360° direction of arrival, echo cancellation, gain control, voice activity detection, noise suppression and dereverberation. Wi-Fi and BLE belong to XIAO. |
| Factory I²S | XIAO SKU ships with I²S. Example uses 16 kHz stereo, 32-bit, GPIO8 BCLK, 7 WS, 43 XIAO RX, 44 TX. XVF3800 sources clocks. I²C control example uses `0x2C`. |
| USB audio | Core USB-C or internal PH2.0, UAC 2.0. Two processed channels or six channels at 16 kHz. Six-channel guide uses 1–2 processed and 3–6 raw, numbered from 1. ALSA stereo example requests S16_LE. |

**Rate discrepancy** — Product table lists 16 kHz maximum. Firmware tables also list circular 48 kHz stereo on USB and I²S. The v1.0.5 USB changelog describes 16 → 48 kHz upsampling. A host rate alone cannot establish microphone bandwidth. I²S MCLK is 24.576 MHz and BCLK is 64 × LRCLK.

## 3. Current field status

OBSERVED — Circular-4 with XIAO identified. Installed images, host mode, physical mic mapping and synchronization remain PENDING.

PENDING — Current operating condition. The 2026-12-30 review covers documentation and operator reports only.

## 4. Non-invasive field checks

- [ ] With power off inspect ribbon seating, orientation and the marked supply connector. Keep speaker disconnected for initial checks.
- [ ] For USB use the core data port. Check `arecord -l` and the matching `/proc/asound/cardN/stream0` descriptor. With the vendor utility, read `python xvf_host.py VERSION` and `python xvf_host.py DOA_VALUE` where supported.
- [ ] For I²S compare firmware and clock roles with the XIAO example before changing firmware. Inspect existing telemetry first.
- [ ] Use a non-speech stimulus at known angles to map channels. Compare repeated shared impulses for offset and drift. Record settings and timing privately. Verify playback reference before judging AEC.

## 5. Fault evidence and working hypotheses

No confirmed field fault recorded. These are **INFERRED** possibilities for triage.

| If you see | Possible cause | Check first |
| --- | --- | --- |
| No USB capture endpoint | Factory I²S image or wrong connector | Identify core port and mode before DFU. |
| Raw lanes quieter | Processing gain on stereo pair | Compare unaltered channel levels. |
| Direction consistently rotated | Mounting offset or wrong geometry | Check image code and array orientation. |

## 6. Service route

Preserve version and settings first. Use Flex circular images matching interface, rate and channels. In the pinned firmware guide, geometry code `c` selects circular. Check the versioned filenames against that guide. USB firmware uses USB DFU, I²S uses I²C DFU. For documented recovery, remove power, hold the core Boot button while reconnecting, then inspect `dfu-util -l`. Safe Mode supports both paths. Confirm target and image before any write. Re-enumerate and repeat channel checks. Refer damaged FPC latches to Seeed.

## 7. Manuals and technical references

- [Circular-4 with XIAO](https://www.seeedstudio.com/reSpeaker-Flex-XVF3800-Circular-4-with-XIAO-ESP32S3-p-6739.html) — SKU 100070894, factory image note and core board specifications.
- [Flex setup and recovery](https://wiki.seeedstudio.com/respeaker_flex_introduction/) — Safe Mode, circular firmware rows, ALSA and host commands.
- [Flex with XIAO](https://wiki.seeedstudio.com/respeaker_flex_xiao_introduction/) — Core board, circular array, FPC and I²S setup.
- [Upstream Flex firmware guide](https://github.com/respeaker/reSpeaker_Flex/blob/503bb34fb870b9bb6d62ea5b4520f1a5962952a0/xmos_firmwares/README.md) — Image naming, I²S clocks, six-channel mapping and changelog (v1.0.5 guide).
- [Flex recording and playback](https://wiki.seeedstudio.com/respeaker_flex_xiao_record_playback/) — XIAO I²S example and pin assignments.
- [Flex direction and voice activity](https://wiki.seeedstudio.com/respeaker_flex_xiao_doa_vad/) — XMOS_ADDR and DOA/VAD test sketch.
- [XIAO ESP32S3](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) — Wireless specifications for the controller.

## 8. Open questions / next review

- [ ] Read XVF3800 and XIAO versions and identify the active interface, firmware geometry and audio format.
- [ ] Map microphone positions to channels and measure inter-device offset and drift against a shared stimulus.
- [ ] Verify supply current requirements with the fitted amplifier load.
