# Honda EU2200i — field service sheet

[← HONDA](../README.md) · [GEAR](../../README.md)

[Machine-readable specification](SPEC.json) · [SPEC contract](../../SPEC.md)

## 1. Identification
| Field | Record |
| --- | --- |
| Manufacturer | Honda |
| Model | EU2200i inverter generator |
| Inventory | OBSERVED — two previously reported; affected unit identity PENDING |
| Exact variant / serial range | PENDING; retain full serial privately |

## 2. Service-relevant baseline
VERIFIED — GXR120 engine; 120 V AC, 1,800 W rated, 2,200 W maximum (manufacturer product reference below). Fuel cap vent must be ON during operation. ECO throttle varies engine speed with load. Do not defeat protective systems. Operate outdoors at least 20 ft from occupied structures, with exhaust directed away from openings. Shut down and cool before refueling or servicing.

## 3. Current field status
OBSERVED — 2026-12-11: one unit recovered provisionally after opening the fuel cap vent. Duration under load not yet established. Other unit status PENDING.

## 4. Non-invasive field checks
- [ ] Fuel cap vent ON; sufficient fresh fuel; no visible leaks.
- [ ] Generator outdoors and level; oil level per manual, air filter installed per manual.
- [ ] Inspect indicators (oil alert, overload and CO-MINDER if equipped).
- [ ] Disconnect loads, start per applicable manual, disengage choke after warm-up.
- [ ] Check stable operation with ECO off, then gradually restore suitable loads and test ECO.
- [ ] Stop if fuel leaks, abnormal operation or safety warnings occur.

## 5. Fault evidence and working hypotheses
See [2026-12-11 fuel starvation incident](logs/2026-12-11-fuel-starvation.md). Closed vent was observed; fuel starvation is the leading inference. Sustained recovery remains pending. Carburetor obstruction was not established.

## 6. Service route
If symptoms recur with the cap vent ON, refer to the applicable Honda troubleshooting procedure or authorized service. Check recall applicability privately using serial number. Do not bypass safety sensors.

## 7. Manuals and technical references
- [Honda EU-series official manual library](https://powerequipment.honda.com/support/owners-manuals/generators/eu)
- [Honda EU2200i specifications and serial-specific manuals](https://powerequipment.honda.com/generators/models/eu2200i)
- [2023 owner manual, reference revision](https://cdn.powerequipment.honda.com/pe/pdf/manuals/00X31Z446160.pdf) — applicability to individual units pending.
- [Third-party carburetor video considered during incident](https://youtu.be/P0xsrWo1c98) — not a factory service procedure; not needed for this incident.

## 8. Open questions / next review
- [ ] Assign unit IDs, confirm variants and applicable manuals privately.
- [ ] Verify sustained operation unloaded and under normal load.
- [ ] Confirm recall/service history.
