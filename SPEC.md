# GEAR / SPEC — Equipment data contract

**Status:** v0.1.0 — initial operational standard, 2026-12-10  
**Scope:** model-level technical knowledge for deployed gear, from micro-scale infrastructure to macro-scale computer power supplies.  
[GEAR index](README.md) · [Field reference template](_templates/FIELD_GEAR_README.md)

## 1. Purpose and authority

`SPEC.json` is the machine-readable counterpart to a model's eight-section field README. It describes what a piece of equipment is, what it can do, how it connects, what limits its operation, what is known about its internals, and how those claims were established. It is an equipment reference, not live telemetry, a private asset inventory, or permission to operate equipment.

Use one specification per exact model/variant, under the existing family/model hierarchy:
`<FAMILY>/<MODEL>/SPEC.json`. Retain the established README naming, links and evidence vocabulary. Do not create empty model files or directories simply to satisfy this guide.

The README remains the human-readable field reference; SPEC.json is canonical for structured, sourced claims. Manufacturer limits and applicable safety instructions take precedence over inferences and measurements. If sources conflict, retain the alternatives and flag the conflict rather than silently reconciling it.

## 2. Storage and discovery

- Root: `README.md` indexes families; `SPEC.md` defines this contract. Family README indexes exact variants. Model README links its SPEC.json when created.
- Model folder: `SPEC.json` contains normalized claims and small interface descriptions; `manuals/`, `diagrams/`, `photos/`, `protocols/`, `logs/` contain actual supporting artifacts only when available.
- Detailed register maps, packet captures, large part tables, schematics, test logs and raw vendor data belong in linked, revision-specific artifacts, not embedded as giant JSON strings. Prefer open, documented formats (JSON for structured maps, CSV/JSONL for measured series, SVG for diagrams).
- Use relative paths for repository-local references; use persistent upstream URLs or commit-pinned URLs for external material. Record rights/license and provenance before copying third-party material; link when redistribution rights are unclear.
- Discover equipment via the family indexes or recursively find files named exactly `SPEC.json`. Derive cross-model indexes from these files; do not maintain a second hand-edited database of their values.
- No live logs, serial-number inventory or credentials in the public repository. Private deployment mappings and telemetry belong in the runtime or private store, keyed by model ID plus a private asset ID.

## 3. Canonical envelope

Every file uses UTF-8 strict JSON, no comments, duplicate keys, NaN or Infinity. Two-space indentation, trailing newline, ISO 8601 dates, and consistent field ordering for review. Identifiers are stable lowercase ASCII snake_case except externally defined protocol IDs, exact model numbers and units. Arrays with identifiers use stable ordering. No binary/base64 blobs.

| Root field | Type | Requirement / role |
| --- | --- | --- |
| `schema_version` | string | Required; contract version, initially `0.1.0`. |
| `identity` | object | Required; stable model_id, manufacturer, family, exact model, catalog_number (nullable), aliases (array). |
| `scope` | object | Required; hardware revisions, firmware versions, market/region, applicability notes; null or empty arrays mean not established. |
| `classification` | object | Required; primary category, tags, functional roles, scale (micro/macro/both/unknown). Scale describes infrastructure role, not physical size. |
| `review` | object | Required; last_reviewed date, status (draft/reviewed), open_questions array. Review is not certification. |
| `sources` | array | Required; unique source records referenced by ID. |
| `claims` | array | Required; atomic structured facts with evidence and applicability. |
| `interfaces` | array | Required; named physical or logical endpoints, capability references and protocol links; [] means none documented, not verified absence. |
| `constraints` | array | Required; conditional limits and compatibility rules. |
| `artifacts` | array | Required; linked supporting documents/maps/logs; [] if none. |
| `extensions` | object | Optional; category-specific structured additions, namespaced, documented, not a substitute for common fields. |

Recommended categories: battery, power_station, generator, solar_panel, power_converter, charger, computer, controller, sensor, actuator, tool, adapter, network_device, other. This list is extensible. Roles can include energy_storage, energy_generation, power_conversion, power_distribution, compute, sensing, communication, actuation, service. Multiple roles are normal.

## 4. Claims, quantities and evidence

A claim has `id` (stable unique within model), `property` (semantic key, e.g. electrical.storage.nominal_energy), `value`, `unit` (string or null), `evidence`, `source_refs` (array of source IDs), `applicability` (object), and optionally `basis`, `notes`, `supersedes`. Use one claim per property/condition/source interpretation; competing claims may share a property but never an ID.

Values are JSON numbers, booleans, strings, arrays, or typed objects as appropriate. Use null for unknown; false for verified negative; zero only for actual zero. Do not turn unknown into false or infer absent hardware from absent documentation. A PENDING claim may have a null value and empty sources. A verified negative still requires evidence.

Evidence matches GEAR:
- **VERIFIED** — applicable primary source or reproducible characterized measurement; specify basis (manufacturer_rating, reproduced_measurement, etc.).
- **OBSERVED** — reported event or measurement, with date, setup, conditions, uncertainty where available.
- **INFERRED** — calculation or engineering hypothesis, with inputs/formula or reasoning and dependencies.
- **PENDING** — unresolved value, applicability, or verification.

Keep rated, nominal, absolute maximum, typical, measured and calculated values distinct; use explicit property suffixes or basis. Do not treat typical or measured performance as a guaranteed limit. Derived numbers cite inputs and method even if arithmetic is trivial. A field test may verify an observed capability on a particular revision; it does not override a manufacturer's limit.

Units: use canonical case-sensitive symbols V, A, W, Wh, Ah, Hz, s, ms, mm, kg, degC, Pa, N, Nm, bit/s, B, and % (0–100); use documented additions where necessary. Normalize temperature to degC, dimensions to mm, mass to kg; preserve original source values/units in source notes where conversion matters. Use explicit byte counts for memory (not ambiguous MB). Ranges use objects such as {"min": 12, "max": 28, "min_inclusive": true, "max_inclusive": true}. Do not encode numerical values in strings like "12–28 V". State AC/DC, RMS/peak, per-port/shared, continuous/peak and test conditions explicitly. Include tolerances and significant precision when known.

Sources: each source has unique `id`, `type` (manufacturer, regulatory, upstream_code, independent_test, field_observation, third_party, calculation), `title`, `url` or `path` (as applicable), `locator` (page, section, commit, line, register, or timestamp), `revision`, `accessed_on`, and optional notes/license. Exact dates/revisions may be null if unknown. A source existing is not proof that its claims apply to this revision.

## 5. Common property vocabulary

Use dot-separated stable semantic property names. Prefer existing properties to synonyms. Extend only when a distinct physical meaning is necessary.

| Domain | Examples |
| --- | --- |
| electrical.storage | chemistry, nominal_voltage, rated_capacity, nominal_energy, cell_configuration |
| electrical.input / output | voltage_range, max_current, max_power, continuous_power, surge_power, surge_duration |
| electrical.conversion | efficiency, idle_power, transfer_time, topology |
| electrical.generation | rated_power, voc, vmp, isc, imp, voc_temp_coefficient |
| mechanical | dimensions, mass, mounting, enclosure_rating, connector_geometry |
| environment | operating_temperature, charging_temperature, storage_temperature, humidity |
| compute | processor, clock_frequency, ram_capacity, flash_capacity, accelerator |
| communication | supported_transport, offline_support, authentication, protocol_revision |
| service | warranty_duration, serviceability, diagnostic_capability |
| safety | protective_features, certification, prohibited_operation |

Attach port-specific claims to the appropriate interface via IDs instead of encoding arbitrary connector names in the property vocabulary. Mechanical dimensions use named axes or labeled length/width/height and a declared orientation. For gear with no relevant domain, omit those claims; for an expected but unresolved property, record PENDING. Do not force a generator or sensor into a battery-shaped record.

## 6. Interfaces and protocol strategy

Every accessible electrical or communications endpoint should have an interface record when known. Interface records: `id`, `kind` (power/data/mechanical/other), `name`, `direction` (input/output/bidirectional/passive/unknown), `transport` (AC, DC, BLE, Wi-Fi, USB, UART, CAN, proprietary, etc., as applicable), `connector` (nullable), `claim_refs`, `protocol_refs` (artifact IDs), and optional `parent_id` for logical endpoints within physical ones. Evidence for existence, pinout, capability, or lack thereof lives in referenced claims. Do not assume every pack exposes Bluetooth or an external diagnostic bus; document verified absence and untested possibilities separately.

For communication endpoints, record where applicable:
- physical medium, signaling levels, pinout/revision, transport role, topology, discovery and connection prerequisites;
- BLE service/characteristic UUIDs, access types, notifications, encoding, framing and timing; wired bus addressing, baud rate, message/register definitions;
- authentication/pairing, encryption, cloud dependency, offline availability, firmware compatibility and known error states; describe mechanisms without publishing secrets;
- machine-readable register/message maps as linked protocol artifacts when sufficiently established; include data types, units, scaling, endian order, validity, read/write access and provenance per entry.

Separate read-only telemetry, diagnostic queries, configuration writes, and hazardous or state-changing operations. Unknown access is not write permission. Prefer passive observation and documented read-only access on owned hardware. Do not bypass protections, authentication, interlocks or service restrictions. No automated actuation merely because an interface is documented.

## 7. Constraints and compatibility

A flat max-watts field is not enough. Record simultaneous/shared budgets, mode-specific limits, voltage-dependent current caps, temperature derating, surge duration, input/output coupling, firmware prerequisites and incompatible combinations independently.

Each constraint has `id`, `kind` (limit, shared_budget, dependency, exclusion, compatibility, safety, derating), `scope_refs` (interface/claim IDs), `when` (structured condition or null for unconditional), `assertion` (structured relation), `evidence`, `source_refs`, and optionally notes. Use conditions as data, never executable code: {"all":[{"field":"operating_mode","op":"eq","value":"example_mode"},{"field":"temperature","op":"gte","value":0,"unit":"degC"}]}. Supported operators: eq, ne, lt, lte, gt, gte, in; use all/any/not for Boolean composition. Assertions may compare a named quantity to a limit or sum named quantities against a shared cap, e.g. {"metric":"input_power","aggregate":"sum","op":"lte","value":1000,"unit":"W"}. Named fields resolve to documented operating variables or referenced interfaces; define them in notes or claims. Use an explicit PENDING rule with human-readable notes if a relationship cannot yet be encoded without ambiguity.

Keep open-circuit voltage separate from loaded voltage, and allowable source short-circuit current separate from controller draw. Conditions must identify which quantity is bounded. For power stations distinguish PV1/PV2/AC limits, combined charging ceiling, battery-dependent changes, pass-through/UPS behavior and charging priority. No summation of individual maxima unless supported. Unknown limits must not be interpreted as unlimited.

## 8. Illustrative instance (not an equipment file)

The following is an intentionally minimal example using the existing M18 field sheet. It demonstrates the contract only; do not copy it into a new model directory during this design pass.

```json
{
  "schema_version": "0.1.0",
  "identity": {
    "model_id": "milwaukee.m18.high_output.xc6_0",
    "manufacturer": "Milwaukee Tool",
    "family": "M18 REDLITHIUM HIGH OUTPUT",
    "model": "XC6.0",
    "catalog_number": "48-11-1865",
    "aliases": []
  },
  "scope": {
    "hardware_revisions": [],
    "firmware_versions": [],
    "region": null,
    "notes": "Exact PCB revision not established."
  },
  "classification": {
    "category": "battery",
    "tags": ["m18"],
    "roles": ["energy_storage"],
    "scale": "macro"
  },
  "review": {
    "last_reviewed": "2026-12-10",
    "status": "draft",
    "open_questions": ["Confirm model-specific diagnostic transport and pinout."]
  },
  "sources": [
    {
      "id": "manufacturer_catalog",
      "type": "manufacturer",
      "title": "M18 HIGH OUTPUT XC6.0 battery pack",
      "url": "https://www.milwaukeetool.com/products/details/m18-redlithium-high-output-xc6-0-battery-pack/48-11-1865",
      "locator": "Model listing; referenced by existing field README",
      "revision": null,
      "accessed_on": null
    }
  ],
  "claims": [
    {
      "id": "nominal_voltage",
      "property": "electrical.storage.nominal_voltage",
      "value": 18,
      "unit": "V",
      "evidence": "VERIFIED",
      "source_refs": ["manufacturer_catalog"],
      "applicability": {},
      "basis": "manufacturer_rating"
    },
    {
      "id": "rated_capacity",
      "property": "electrical.storage.rated_capacity",
      "value": 6,
      "unit": "Ah",
      "evidence": "VERIFIED",
      "source_refs": ["manufacturer_catalog"],
      "applicability": {},
      "basis": "manufacturer_rating"
    },
    {
      "id": "nominal_energy",
      "property": "electrical.storage.nominal_energy",
      "value": 108,
      "unit": "Wh",
      "evidence": "INFERRED",
      "source_refs": ["manufacturer_catalog"],
      "applicability": {},
      "basis": "calculation",
      "notes": "nominal_voltage * rated_capacity; not measured usable energy."
    }
  ],
  "interfaces": [],
  "constraints": [],
  "artifacts": []
}
```

Example identity and ratings are inherited from the existing model README, not newly field-tested. The empty interface and constraint arrays deliberately assert nothing about their presence. The example is a shape demonstration, not a complete model specification.

## 9. Operational workflow and acceptance

1. Identify exact hardware, model/variant and revision; use the existing family/model README.
2. Gather primary specifications, manuals, regulatory filings, service documents, independent measurements and applicable upstream code. Record sources first.
3. Normalize atomic claims, scope them to their revision/conditions, and preserve disagreements. Map endpoints and conditional constraints. Mark gaps explicitly.
4. Link detailed protocol, topology, and diagnostic artifacts with stable IDs, paths and applicability. Keep large evidence and mutable measurements outside the model specification.
5. Validate strict JSON; required fields/types; ID uniqueness; reference integrity; allowed evidence/status/units; explicit applicability; range ordering; source coverage for non-PENDING claims; and numeric/unit consistency. Verify that no sensitive identifiers or credentials are included. Compare key limits against the README and original source.
6. Review changes in Git. Do not mark reviewed until relevant evidence, conflicts and safety constraints are checked. Keep live validation separate from archival work.

A later implementation may introduce a versioned JSON Schema (Draft 2020-12) and semantic linter under `_templates/`. JSON Schema validates structure, not truth or electrical safety. Cross-references, conditional rules and unit consistency require semantic checks. This initial guide is the operational contract; no schema file, validator, index generator or equipment SPEC.json is created by this pass.

Versioning: use semantic versioning for the contract; breaking changes require a major version once stable (pre-1.0 breaking changes must be explicitly documented). Preserve old evidence and stable IDs when possible. Do not silently reinterpret old units or properties. Consumers should reject unsupported major versions and treat unknown fields conservatively. Model updates use Git history, not contract-version changes.

## 10. Public repository and operational safety

Do not publish serial numbers, MAC addresses of owned devices, pairing keys, API tokens, account credentials, identifiable captures or precise deployment locations. Sanitize packet captures and logs. Model-level protocol identifiers such as standard service UUIDs and register addresses are not device identifiers. Do not execute a control command from a specification file, treat an inferred pinout as canonical, or bypass equipment protections. Preserve source attribution and license constraints.

**Design objective:** uniform knowledge across heterogeneous gear, so humans and SOPHY can inspect, compare and reason about micro-scale infrastructure and macro-scale computer power supplies using the same contract, without mistaking documentation for operational authority.
