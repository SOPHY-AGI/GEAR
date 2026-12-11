# BLUETTI APEX 200 — field service sheet

[← BLUETTI](../README.md) · [GEAR](../../README.md)

[Machine-readable specification](SPEC.json) · [SPEC contract](../../SPEC.md)

## 1. Identification
BLUETTI APEX 200 expandable portable power station; one on order with 500 W solar panel. Exact SKU and hardware revision pending receipt.

## 2. Service-relevant baseline
VERIFIED — 2,560 Wh nominal storage; US product listings specify 3,200 W total AC output for the referenced configuration. Confirm actual received variant; manufacturer listings also advertise up to 3,600 W. Manufacturer lists Wi-Fi and Bluetooth app connectivity. BLE GATT services, local protocol, API and offline behavior not independently validated.

## 3. Current field status
OBSERVED — 2026-12-10: back ordered, manufacturer estimated shipment in late January 2027; arrival not guaranteed; not received or commissioned. No field measurements. Solar panel delivery pending.

## 4. Non-invasive field checks
- [ ] Confirm model/revision and accessories on receipt.
- [ ] Inspect connectors, ventilation and charging temperature limits.
- [ ] Verify app pairing and observe Bluetooth/Wi-Fi behavior without assuming local API access.
- [ ] Measure output and transfer behavior with noncritical loads within ratings before relying on backup operation.

## 5. Fault evidence and working hypotheses
No unit fault or field performance established. Backorder is a procurement status, not a hardware fault.

## 6. Service route
Follow manufacturer instructions and authorized support; no enclosure disassembly or protective-system bypass.

## 7. Manuals and technical references
- [Official APEX 200 support and manual library](https://support.bluettipower.com/en-us/products/apex-200)
- [Manufacturer product specifications](https://www.bluettipower.com/products/apex-200-expandable-power-station)

## 8. Open questions / next review
- [ ] Confirm receipt, SKU, ratings and applicable manual.
- [ ] Verify Wi-Fi/Bluetooth transport and local/offline capabilities.
- [ ] Validate transfer behavior and power quality for intended loads.
