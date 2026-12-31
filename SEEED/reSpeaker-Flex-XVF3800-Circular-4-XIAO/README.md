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
| USB audio | Core USB-C or internal PH2.0, UAC 2.0. Two processed channels or six channels at 16 kHz. The six-channel default is 1–2 processed L/R and 3–6 four raw microphone signals, numbered from 1. On Flex firmware v1.0.2+, CH3–CH6 are independently routable and saved configuration may persist; read the active route before calibration. ALSA stereo example requests S16_LE. |

**Rate discrepancy** — Product table lists 16 kHz maximum. Firmware tables also list circular 48 kHz stereo on USB and I²S. The v1.0.5 USB changelog describes 16 → 48 kHz upsampling. A host rate alone cannot establish microphone bandwidth. I²S MCLK is 24.576 MHz and BCLK is 64 × LRCLK.

## 3. Current field status

OBSERVED — Circular-4 with XIAO identified. EARS tracks upstream Flex v1.0.5 as the current project baseline. The image installed on this physical unit, host mode, active CH3–CH6 routes, physical mic mapping and synchronization remain PENDING.

PENDING — Current operating condition. The 2026-12-30 review covers documentation and operator reports only.

## 4. Non-invasive field checks

- [ ] With power off inspect ribbon seating, orientation and the marked supply connector. Keep speaker disconnected for initial checks.
- [ ] For USB use the core data port. Check `arecord -l` and the matching `/proc/asound/cardN/stream0` descriptor. Read firmware identity before changing anything. In EARS, `python scripts/read_flex_routes.py` passively reports the firmware version/build and CH3–CH6 `<category, source>` route tuples. With the vendor utility, equivalent route reads are `AUDIO_MGR_OP_CH3` through `AUDIO_MGR_OP_CH6` with no write values.
- [ ] For I²S compare firmware and clock roles with the XIAO example before changing firmware. Inspect existing telemetry first.
- [ ] Before physical channel calibration, record all four CH3–CH6 route tuples. Only treat 3–6 as raw microphones after the active route state or known factory defaults establish that mapping. Then use a non-speech stimulus at known angles to map physical microphones. Compare repeated shared impulses for offset and drift. Record settings and timing privately. Verify playback reference before judging AEC.

## 5. Fault evidence and working hypotheses

No confirmed field fault recorded. These are **INFERRED** possibilities for triage.

| If you see | Possible cause | Check first |
| --- | --- | --- |
| No USB capture endpoint | Factory I²S image or wrong connector | Identify core port and mode before DFU. |
| Raw lanes quieter | Processing gain on stereo pair | Compare unaltered channel levels. |
| Direction consistently rotated | Mounting offset or wrong geometry | Check image code and array orientation. |

## 6. Service route

Preserve version, build identity and active routes first. EARS currently tracks Flex v1.0.5 as the reproducible vendor baseline; that is a project baseline, not proof of the image installed on this unit and not a permanent version lock. Use Flex circular images matching interface, rate and channels. In the pinned firmware guide, geometry code `c` selects circular. Check the versioned filenames against that guide. USB firmware uses USB DFU, I²S uses I²C DFU. For documented recovery, remove power, hold the core Boot button while reconnecting, then inspect `dfu-util -l`. Safe Mode supports both paths. Confirm target and image before any write. For custom EARS firmware, preserve the upstream revision, build configuration, transport, geometry, sample rate, channel count and default routes with the image record. Re-enumerate and repeat channel and route checks. Refer damaged FPC latches to Seeed.

## 7. Manuals and technical references

- [Circular-4 with XIAO](https://www.seeedstudio.com/reSpeaker-Flex-XVF3800-Circular-4-with-XIAO-ESP32S3-p-6739.html) — SKU 100070894, factory image note and core board specifications.
- [Flex setup and recovery](https://wiki.seeedstudio.com/respeaker_flex_introduction/) — Safe Mode, circular firmware rows, ALSA and host commands.
- [Flex with XIAO](https://wiki.seeedstudio.com/respeaker_flex_xiao_introduction/) — Core board, circular array, FPC and I²S setup.
- [Upstream Flex firmware guide](https://github.com/respeaker/reSpeaker_Flex/blob/503bb34fb870b9bb6d62ea5b4520f1a5962952a0/xmos_firmwares/README.md) — Image naming, I²S clocks, six-channel mapping and changelog (v1.0.5 guide).
- [Flex XVF3800 host-control table](https://github.com/respeaker/reSpeaker_Flex/blob/503bb34fb870b9bb6d62ea5b4520f1a5962952a0/python_control/xvf_host.py) — Direct CH3–CH6 route register definitions used for passive verification.
- [Flex recording and playback](https://wiki.seeedstudio.com/respeaker_flex_xiao_record_playback/) — XIAO I²S example and pin assignments.
- [Flex direction and voice activity](https://wiki.seeedstudio.com/respeaker_flex_xiao_doa_vad/) — XMOS_ADDR and DOA/VAD test sketch.
- [XIAO ESP32S3](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) — Wireless specifications for the controller.
- [EARS Flex integration canon](https://github.com/SYSTEMS-OPERATOR/EARS/tree/b3f008b42ad6952f822dd93b4d85cc528057c1e7/hardware/respeaker_flex) — v1.0.5 project baseline, six-channel default-vs-active routing semantics and passive CH3–CH6 inspection.

## 8. Open questions / next review

- [ ] Read XVF3800 and XIAO versions and identify the active interface, firmware geometry and audio format.
- [ ] Read and archive the active CH3–CH6 route tuples before calibration.
- [ ] Map physical microphone positions to verified active channels and measure inter-device offset and drift against a shared stimulus.
- [ ] Verify supply current requirements with the fitted amplifier load.
