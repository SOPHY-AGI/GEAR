# Crown — field service sheet

[← NEUROSITY index](../README.md) · [GEAR](../../README.md) · [Machine-readable specification](SPEC.json) · [SPEC contract](../../SPEC.md)

## 1. Identification

Neurosity Crown, eight-channel battery-powered EEG wearable. **Remove before charging. Do not wear or use while connected for charging.**

**Role** — Brain-computer interface research and physiological signal acquisition.

## 2. Service-relevant baseline

**VERIFIED** — Crown hardware and SDK reference.

| Lookup | Interpretation |
| --- | --- |
| Contacts | CP3, C3, F5, PO3, PO4, F6, C4, CP4. T7 and T8 serve reference and bias. Flexible dry Ag/AgCl electrodes. Verify actual channel names in the epoch. |
| Acquisition | Differential amplification and ADC, 256 Hz per EEG channel. ADC model, resolution and numeric scaling remain PENDING. |
| Compute | N3, quad core at 1.8 GHz with 400 MHz coprocessor, 1 GB RAM and 8 GB flash. |
| `brainwaves("raw")` | Channel-major arrays of 16 samples per channel with start time, channel names, rate and notch metadata. Device OS applies second-order Butterworth filtering, 2–45 Hz bandpass and 50 or 60 Hz notch. |
| `brainwaves("rawUnfiltered")` | Same layout without those signal filters or notch metadata. ADC register values and voltage calibration cannot be inferred from this name. |
| Focus and calm | Vendor-derived probabilities. Keep separate from EEG waveforms and spectral estimates. No diagnostic interpretation. |
| Power | Rechargeable lithium-ion. Use the included USB-C charger off-head. Yellow pulse indicates charging, solid green indicates full charge. |

**Access boundary** — Claim the device with the authorized account and use SDK sign-in or an ID token. Default Wi-Fi streaming traverses the vendor cloud. Bluetooth streaming is documented from OS v16 on supported clients. It allows local metrics without internet after setup. Authentication still applies. Check actual transport and fallback before acquisition. Keep device settings and offline provisioning separate from local streaming.

## 3. Current field status

OBSERVED — Crown identified. Hardware revision, installed OS and electrodes remain PENDING. No recordings or account data are included.

PENDING — Current operating condition. The 2026-12-30 review covers documentation and operator reports only.

## 4. Non-invasive field checks

- [ ] Inspect contacts and housing off-head. Stop for damaged contacts, swelling or excess heat. Check charge status before unplugging.
- [ ] Check fitted contact type and scalp contact with the vendor quality view. Minimize movement. Keep the charger disconnected during use.
- [ ] Confirm account authorization, client compatibility and active streaming transport. Avoid cloud fallback when local-only operation is required.
- [ ] Inspect names, sample count, rate, timestamps and notch metadata privately. Stop subscriptions when done. Never publish recordings, device identifiers or tokens.

## 5. Fault evidence and working hypotheses

No confirmed field fault recorded. These are **INFERRED** possibilities for triage.

| If you see | Possible cause | Check first |
| --- | --- | --- |
| Missing epochs | Authentication, unsupported client or inactive transport | Check SDK state and device claim before changing settings. |
| One noisy channel | Poor contact or movement | Inspect electrode seating and signal quality. |
| Unexpected frequency loss | Filtered raw stream | Check chosen API and notch metadata before analysis. |

## 6. Service route

End acquisition and shut down normally before handling contacts. Use the manufacturer’s electrode guidance and OS release instructions. Keep updates separate from recording sessions. Recheck transport and epoch format after updates. Refer persistent power, battery or contact faults to Neurosity.

## 7. Manuals and technical references

- [Crown tech specs](https://neurosity.co/tech-specs) — Sensors, Brain Imaging, Computing, Power and Connectivity.
- [Neurosity acquisition pipeline](https://neurosity.co/guides/how-does-bci-work) — Crown acquisition example, differential amplification and ADC.
- [Brainwaves API](https://docs.neurosity.co/docs/api/brainwaves/) — Crown sampling, Raw and Raw Unfiltered.
- [Wi-Fi and Bluetooth](https://docs.neurosity.co/docs/api/streaming/) — Comparison and streaming modes.
- [SDK authentication](https://docs.neurosity.co/docs/api/authentication/) — Claim prerequisite, email sign-in and ID token.
- [Power and charging](https://support.neurosity.co/articles/powering-up-and-charging-crown/) — Charging and LED state.
- [Updating Crown](https://support.neurosity.co/articles/updating-crown/) — Neurosity OS releases.
- [Electrode selection](https://support.neurosity.co/articles/picking-electrodes-for-your-hairstyle/) — Contact and fit.
- [Focus API](https://docs.neurosity.co/docs/api/focus/) — Prediction output.
- [Calm API](https://docs.neurosity.co/docs/api/calm/) — Prediction output.

## 8. Open questions / next review

- [ ] Confirm hardware revision, OS/firmware and electrode types and placement.
- [ ] Check SDK version, authorized transport, epoch metadata and offline prerequisites without exporting samples.
- [ ] Seek a revision-specific ADC part, resolution and sample scaling reference.
