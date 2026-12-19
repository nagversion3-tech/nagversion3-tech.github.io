# Acceptance and verification
## Executed automated baseline
Run from backend: python -m unittest discover -s tests -v. Cases cover same-month two-route capture, deduplication, period isolation, explicit zero coverage, AHB-only capture, PAYG protection, incomplete feed, overcapture/negative adjustments, unmapped rows, unknown model, complete-cohort summary, duplicate conflict, absent potential/coverage, invalid synthetic TPID, API period validation and append/read.
Phase 1 also executes strict actual-row fields, unsupported-currency rejection and unsupported-license-model rejection.
## Synthetic expected November values
| TPID | P cents | Arc observed | AHB observed | captured | signed gap | segment |
|---|---:|---:|---:|---:|---:|---|
| DEMO-001 | 1000000 | 400000 | 250000 | 650000 | 350000 | Grow |
| DEMO-002 | 600000 | 0 | 0 | 0 | 600000 | Connect |
| DEMO-003 | 500000 | 0 | 500000 | 500000 | 0 | Protect |
| DEMO-004 | 0 | 0 | 0 | 0 | 0 | Protect |
| DEMO-005 | 800000 | 100000 | 0 | null | null | Unknown |
| DEMO-006 | 200000 | 240000 | 0 | 240000 | -40000 | Protect |
| DEMO-007 | 300000 | 0 | 0 | null | null | Unknown |
| DEMO-008 | 0 | 0 | 0 | 0 | 0 | Review |
Complete-account potential 2300000 cents, captured 1390000, signed gap 910000; 6 complete out of 8. No claim that demo dollars are actual financials.
## Manual MVP tests (pending)
| ID | Scenario | Criteria |
|---|---|---|
| M01 | Start backend and frontend | Overview loads from local API, no external request |
| M02 | Change reporting period | All totals/table refresh; no mixed fiscal periods |
| M03 | Search/segment filter | Table matches intent; totals clearly month-wide |
| M04 | Blocked account | Unknown capture/gap, diagnostic reason and amounts |
| M05 | Overcapture | Negative signed gap shown, no silent clamp |
| M06 | Add demo engagement | Appended event persists through restart; no finance mutation |
| M07 | Keyboard/mobile | Focus visible, labels available, usable layout/table scrolling |
| M08 | API unavailable | Error visible, no fabricated placeholder amounts |
| M09 | Resources | Local references visible; unapproved links marked pending |
## Production release tests (not implemented)
| ID | Scenario | Criteria |
|---|---|---|
| P01 | Auth invalid/expired/wrong tenant | 401, no data leak |
| P02 | Cross-scope account request | Denied; no enumeration |
| P03 | Source schema/currency/period/grain mismatch | Reject or quarantine; no silent conversion |
| P04 | Changed batch/late adjustment | New snapshot, old immutable; reproducible lineage |
| P05 | Unmapped label and overlapping routes | Block until approved exact mapping |
| P06 | Partial source export | Unknown unless certified complete |
| P07 | Export malicious spreadsheet cell | Formula escaped, scoped authorization and audit |
| P08 | Snapshot publish replay/concurrent approval | Idempotent, version conflict, no double count |
| P09 | Engagement ownership and CAF visibility | Correct scope, event history, handoff, no MSX writes |
| P10 | Telemetry and retention | No confidential payload; approved policy tested |
| P11 | Current/prior missing or mapping changed | Unknown/noncomparable, not implicit zero |
| P12 | Approved real data pilot | Finance owner accepts report totals and explains material variance |
ArcBox tests are separate in arcbox/SPEC.md.
