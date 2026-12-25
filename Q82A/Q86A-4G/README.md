# Q86A-4G cellular trail camera — field service sheet

[← Q82A family](../README.md) · [GEAR](../../README.md)

[Machine-readable specification](SPEC.json) · [SPEC contract](../../SPEC.md)

## 1. Identification

Retail marking: `Q86A-4G`. FCC hardware family: `Q82A-4G`; FCC ID `2BR3K-CAM-Q82A-4G`. Manufacturer listed in the filing: HK EKO ELECTRONICS LIMITED. One retail unit is reported in hand; serial, IMEI, ICCID and activation material are intentionally excluded.

## 2. Service-relevant baseline

- VERIFIED — cellular subsystem is a SIMCom A7670NA-series LTE Cat 1 module. The A7670 family exposes USB, UART, I2C and GPIO interfaces; this establishes module capability, not the populated board routing.
- VERIFIED — the FCC test report identifies LTE bands 2, 4, 5, 12, 13 and 66, hardware `Q82A_MAIN_V1.0`, software `Q82ANALK_115_164`, DC 5 V / 1 A input and a 6000 mAh battery for the tested configuration.
- VERIFIED — the manual describes a built-in 4G LTE SIM, the Gazing app, USB-C charging and the supplied solar panel.
- OBSERVED — FCC internal photographs show the A7670NA module, a separate Axera-branded host processor, a metal card socket and exposed gold test pads.
- INFERRED — the Axera device likely owns imaging, video and application logic while the A7670NA provides cellular modem/baseband service. UART is likely useful for AT control, diagnostics or a console; bulk network traffic may use USB. Board routing remains untraced.
- PENDING — no Wi-Fi radio or supported local network mode has been established.

## 3. Current field status

OBSERVED — 2026-12-25: retail Q86A-4G unit, separate solar panel with USB-C termination and rechargeable camera assembly are in hand. No enclosure opening, electrical probing, account activation or carrier test has been recorded.

The visible socket must not yet be called the subscriber-SIM socket. The manual calls the SIM built-in and non-removable; the photographed socket could instead be removable storage or a service/provisioning part. Resolve by label inspection and continuity tracing, not appearance.

## 4. Non-invasive field checks

- [ ] Photograph all labels and connectors while redacting identifiers and activation codes.
- [ ] Record cold-boot behavior with and without the solar panel, storage card and network service.
- [ ] Measure solar-panel open-circuit voltage and polarity before connecting it to anything except the intended camera.
- [ ] Confirm whether USB-C uses fixed 5 V or negotiates another mode before attaching an alternate source.
- [ ] Check app-visible firmware, carrier identity and storage status without publishing credentials or identifiers.
- [ ] Preserve the weather seal and establish baseline current draw before opening the housing.

## 5. Fault evidence and working hypotheses

No confirmed unit fault.

Working architecture: Axera host → USB and/or UART → A7670NA LTE modem → carrier → vendor service/app. The A7670NA is not a hidden Wi-Fi adapter; it is the cellular transport. A host or modem UART may expose useful diagnostics, but a UART alone does not remove cloud, account, SIM or application dependencies. Enforcement could reside in host firmware, modem/SIM provisioning, the Gazing backend, or a combination.

Candidate gold pads are PENDING identification. Do not assume 3.3 V logic: identify ground unpowered, measure idle voltage, begin receive-only through a level-safe high-impedance adapter, and distinguish host boot logs from modem AT traffic. `115200 8N1` is a reasonable first test setting, not a documented fact.

## 6. Service route

1. Characterize the intact unit and retain a known-good baseline.
2. If opened, document seals, fasteners, connector orientation and both PCB faces before disconnecting anything.
3. Trace the metal socket and candidate pads with the unit unpowered.
4. Probe receive-only first; add transmit only after voltage, ownership and pin function are established.
5. Favor documented interoperability and local-operation research; do not bypass battery protection, radio certification controls or access controls.

## 7. Manuals and technical references

- [FCC filing — 2BR3K-CAM-Q82A-4G](https://fccid.io/2BR3K-CAM-Q82A-4G)
- [FCC internal photographs — part 1](https://fccid.io/document/9436021)
- [FCC internal photographs — part 2](https://fccid.io/document/9436022)
- [FCC user manual exhibit](https://fccid.io/2BR3K-CAM-Q82A-4G/User-Manual/13-Q82A-4G-Users-Manual-9435999)
- [FCC test-report mirror](https://device.report/m/8cd0bae98a0348f62a6e3074d5c1fdd9ba9a83a22867194037941ce3be7c21bd)
- [SIMCom A7670 family product page](https://en.simcom.com/product/A7670X.html)

## 8. Open questions / next review

- [ ] Identify the Axera host part number and obtain its public datasheet or SDK references.
- [ ] Determine whether the visible card socket is microSD/TF, SIM or another service interface.
- [ ] Map pad ground, voltage, direction, owner and boot behavior without transmitting first.
- [ ] Determine whether host↔modem data is USB, UART, both, or another interface.
- [ ] Establish whether any local/offline capture path exists and which functions require the Gazing service.
- [ ] Measure solar-panel output and camera charge behavior under controlled light.

