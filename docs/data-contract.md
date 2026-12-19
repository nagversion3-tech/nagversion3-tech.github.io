# Data contracts and ingestion design
## Implemented synthetic files
All currency is USD monthly; integer cents are deliberately not rates. TPIDs are synthetic DEMO-NNN. Period YYYY-MM is a normalized label (official fiscal lookup pending). CSV UTF-8, header required. Demo loader deliberately local, not a production import interface.
| File | Grain | Required columns |
|---|---|---|
| potential.csv | TPID + period unique | tpid, period, potential_cents (nonnegative integer), license_model (SA/PAYG_ONLY/UNKNOWN), territory |
| actual.csv | globally stable demo event_id | event_id, tpid, period, meter_code, amount_cents (signed integer) |
| coverage.csv | TPID + period unique | tpid, period, arc_complete, ahb_complete (true/false) |
| meter-map.json | version + exact normalized meter code | version, routes dictionary ARC/AHB/EXCLUDED |
| resources.json | resource ID | id,title,audience,purpose,path,status |
No data from real source report copied. Sample mapping intentionally fictional. Additional raw columns and IDs needed in production.
## Proposed production ingestion contract
- batch: UUID, source enum (ADS_ACCELERATE, ACR_SL5, LICENSE_REFERENCE), owner/steward, extract timestamp UTC, fiscal period ID, source version, SHA-256, currency, measure grain, status, certification actor/time, original storage reference in approved storage.
- potential facts: batch ID, TPID, fiscal month ID, reported monthly USD amount, source measure ID, territory mapping version, upstream record ID, entitlement reference (if allowed).
- actual events: batch ID, upstream record ID + adjustment ID/revision, TPID/month, source hierarchy IDs/labels SL1–5, currency, signed amount, raw provenance; normalized route only after approved mapping.
- coverage: account+period+source+route, explicit complete/incomplete/unknown with attestation, extract range, reason, certification timestamp. Absence means unknown.
- account master: canonical TPID as opaque text, effective-dated territory and authorization scope, account alias only approved. No inferred merges.
- source mapping registry: rule version, source, exact full hierarchy key, route classification, reviewer, effective dates, approval ticket. Unknown quarantined.
## Validation and error policy
Reject invalid headers, ambiguous grain/currency, invalid periods, malformed amount, duplicate/conflicting keys, unexpected source schema, missing stable row IDs, invalid scope. Distinguish blocking batch errors from account exceptions. Verify total cents before/after dedup and classification; store counts and reconciliation totals, not raw payloads in logs. Production upload max bytes/rows, formula safety and type constraints required; demo has no upload endpoint.
## Month-over-month
Use immutable snapshot IDs and same cohort/comparable mapping; report full outer join of current/prior, missing months as unknown, new/removed accounts separately, mapping changes as noncomparable. No initiative causation without evidence.
