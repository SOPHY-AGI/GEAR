# BLUETTI EB70S — field service sheet

[← BLUETTI](../README.md) · [GEAR](../../README.md)

[Machine-readable specification](SPEC.json) · [SPEC contract](../../SPEC.md)

## 1. Identification
BLUETTI EB70S portable power station; one unit reported in hand. Exact regional revision, serial and inventory ID pending.

## 2. Service-relevant baseline
VERIFIED — 716 Wh, 800 W rated AC output (US product). Communications: no supported Bluetooth/app interface established in available references; treat as local-control only pending revision verification. Do not infer a local API.

## 3. Current field status
OBSERVED — 2026-12-10: unit in hand; cigarette-lighter output reported sustaining 150 W. Measurement method and voltage/current not recorded. Switching was observed while charging; loss of input was not tested. UPS continuity is not validated.

## 4. Non-invasive field checks
- [ ] Verify nameplate and per-port rating before loading; do not repeat a load exceeding the port rating.
- [ ] Inspect connectors and charger; check ventilation and operating temperature.
- [ ] Record voltage, current and load on correctly rated equipment.
- [ ] Verify input-loss behavior using a noncritical load within rated limits.

## 5. Fault evidence and working hypotheses
No confirmed unit fault. Charging-time observations do not establish UPS performance. Communications protocol and DC port measurement pending.

## 6. Service route
Use manufacturer instructions and support; do not open battery enclosure or bypass protections.

## 7. Manuals and technical references
- [Official EB70S support and manuals](https://support.bluettipower.com/en-us/products/eb70s)

## 8. Open questions / next review
- [ ] Verify nameplate, firmware if exposed, per-port limits, and communications support.
- [ ] Record safe input-loss and output measurements.
