# GEAR

**RTFM.** Field equipment technical reference and service records.

An indexed repository for power systems, tools, adapters, sensors, computing, networking, robotics, brain-computer interfaces and other deployed hardware. Content favors **field diagnostics, safe service disposition and repeatable evidence** over product advertising.

Machine-readable model specifications follow the [SPEC data contract](SPEC.md). Run `python _templates/validate_specs.py` to check the archive. Model sheets link their individual SPEC.json.

[Equipment directory](#equipment-directory) · [Model sheets](#model-sheets) · [Physical verification](#physical-verification) · [Repository conventions](#repository-conventions)

## Equipment directory

| Family | Coverage | Entry point |
| --- | --- | --- |
| M18 — Milwaukee 18 V batteries | HIGH OUTPUT XC6.0 and HIGH OUTPUT HD12.0 | [M18 index](M18/README.md) |
| HONDA — portable generators | EU2200i (two reported units) | [Honda index](HONDA/README.md) |
| BLUETTI — portable power and solar | EB70S, APEX 200, SORA 500 | [BLUETTI index](BLUETTI/README.md) |
| Q82A — 4G LTE solar trail cameras | Q86A-4G retail variant; Q82A FCC hardware family | [Q82A index](Q82A/README.md) |
| NVIDIA — Jetson computing | Jetson AGX Orin 64 GB | [NVIDIA index](NVIDIA/README.md) |
| ASUS — networking | RT-AX86S | [ASUS index](ASUS/README.md) |
| SEEED — computing, audio and robotics | reTerminal (CM4), reSpeaker Flex Circular-4 + XIAO, XIAO Robot Board | [SEEED index](SEEED/README.md) |
| NEUROSITY — brain-computer interfaces | Crown | [NEUROSITY index](NEUROSITY/README.md) |
| Future field equipment | Add one family directory per platform, and one model directory per exact variant | [Reusable gear README template](_templates/FIELD_GEAR_README.md) |

### Model sheets

- [M18 / XC6.0 — field service sheet](M18/XC6.0/README.md) — `48-11-1865`, includes a dated unresolved charger-fault case.
- [M18 / HD12.0 — field service sheet](M18/HD12.0/README.md) — `48-11-1812`, baseline reference, no documented unit fault.

- [Honda EU2200i](HONDA/EU2200i/README.md) — includes the 2026-12-11 closed fuel vent incident.
- [BLUETTI EB70S](BLUETTI/EB70S/README.md) — in hand; input-loss behavior pending validation.
- [BLUETTI APEX 200](BLUETTI/APEX-200/README.md) — back ordered, communications reference included.
- [BLUETTI SORA 500](BLUETTI/SORA-500/README.md) — solar panel; exact bundle SKU pending.
- [Q82A / Q86A-4G](Q82A/Q86A-4G/README.md) — in hand; LTE modem, host processor and candidate service pads documented.
- [NVIDIA / Jetson AGX Orin 64 GB](NVIDIA/AGX-ORIN-64GB/README.md) — Local inference, multimodal processing and embodied AI orchestration.
- [ASUS / RT-AX86S](ASUS/RT-AX86S/README.md) — Local routing, wired switching and Wi-Fi access.
- [SEEED / reTerminal (CM4)](SEEED/reTerminal/README.md) — EARS processing, human-machine interface and distributed computing.
- [SEEED / reSpeaker Flex Circular-4 + XIAO](SEEED/reSpeaker-Flex-XVF3800-Circular-4-XIAO/README.md) — Distributed auditory sensing and EARS integration.
- [SEEED / XIAO Robot Board](SEEED/XIAO-Robot-Board/README.md) — Distributed control, small actuators and mobile robotics.
- [NEUROSITY / Crown](NEUROSITY/CROWN/README.md) — Brain-computer interface research and physiological signal acquisition.

## Physical verification

R002 field checks remain **PENDING**. Keep identifiers, credentials, recordings and deployment details private. Update the relevant model after verification.

- [ ] [Jetson AGX Orin 64 GB](NVIDIA/AGX-ORIN-64GB/README.md) — Read module/carrier IDs, L4T and JetPack versions, root device and power profile.
- [ ] [RT-AX86S](ASUS/RT-AX86S/README.md) — Check suffix, revision, adapter label, firmware and operating mode.
- [ ] [reTerminal (CM4)](SEEED/reTerminal/README.md) — Confirm CM4 memory, eMMC, SKU, PCB, OS and working touch driver.
- [ ] [reSpeaker Flex Circular-4 + XIAO](SEEED/reSpeaker-Flex-XVF3800-Circular-4-XIAO/README.md) — Read both firmware versions, mode, sample format, channel order and clock drift.
- [ ] [XIAO Robot Board](SEEED/XIAO-Robot-Board/README.md) — Check PCB, XIAO, loads, pack and documented current budgets before motion.
- [ ] [Crown](NEUROSITY/CROWN/README.md) — Check revision, OS, electrode fit and authorized stream metadata privately.

## Repository conventions

```text
GEAR/
├── README.md
├── _templates/
│   └── FIELD_GEAR_README.md
├── M18/
│   ├── README.md
│   ├── XC6.0/
│   │   └── README.md
│   └── HD12.0/
│       └── README.md
├── HONDA/
│   ├── README.md
│   └── EU2200i/
│       ├── README.md
│       └── logs/
│           └── 2026-12-11-fuel-starvation.md
├── BLUETTI/
│   ├── README.md
│   ├── EB70S/README.md
│   ├── APEX-200/README.md
│   └── SORA-500/README.md
├── NVIDIA/
│   └── AGX-ORIN-64GB/
├── ASUS/
│   └── RT-AX86S/
├── SEEED/
│   ├── reTerminal/
│   ├── reSpeaker-Flex-XVF3800-Circular-4-XIAO/
│   └── XIAO-Robot-Board/
├── NEUROSITY/
│   └── CROWN/
└── Q82A/
    ├── README.md
    └── Q86A-4G/
        ├── README.md
        └── SPEC.json
```

Each family has an index. Each model pairs a field sheet with `SPEC.json`. For category navigation, derive the primary category from `classification.category` and use `classification.tags` and `classification.roles` for filtering.

Each model's README keeps the same numbered structure:

1. Identification
2. Service-relevant baseline
3. Current field status
4. Non-invasive field checks
5. Fault evidence and working hypotheses
6. Service route
7. Manuals and technical references
8. Open questions / next review

**Evidence tags:** `VERIFIED` / `OBSERVED` / `INFERRED` / `PENDING`. Preserve manufacturer catalog numbers and revision applicability. Record dated measurements and instrument setup; never promote an unverified hypothesis or third-party diagram to canonical wiring.

**Public-repository hygiene:** Do not commit full serial numbers, receipts containing personal information, precise equipment locations, API keys, sensitive photos or credentials.

## Expansion pattern

Add `<family>/README.md` as an index and `<family>/<model>/README.md` from the shared template. Later, store revision-specific documents in `manuals/`, `diagrams/`, `photos/`, and `logs/` within a model folder **only when there is an actual document to add**. Cross-link assets from the relevant README and cite their source/revision.

> This is a field-reference project, not a substitute for official service instructions or a declaration that internal battery repairs have been validated.

