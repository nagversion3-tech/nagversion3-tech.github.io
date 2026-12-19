# API contracts
**Implemented** local HTTP, no authentication, synthetic data only; never expose publicly. JSON response; currency integers in USD cents or null for unknown. FastAPI-generated OpenAPI: docs/openapi.json (generated from current demo). Input errors 422, unknown account 404, source failure 503. List endpoints not paginated in small fixture; production requires pagination, sorting allowlist and scope.
| Method | Route | Inputs / Output |
|---|---|---|
| GET | /api/health | status, mode |
| GET | /api/periods | array of reporting month labels |
| GET | /api/accounts?period=2026-11 | account reconciliation rows |
| GET | /api/summary?period=2026-11 | complete-account sums, coverage counts, currency |
| GET | /api/engagements?tpid=DEMO-001 | append-only events newest first |
| POST | /api/engagements | creates demo event; returns event + ID/UTC timestamp; 201 |
| GET | /api/resources | resource catalog, local paths or pending links |
Example account row (synthetic):
```json
{"tpid":"DEMO-001","period":"2026-11","territory":"Demo North","currency":"USD","rule_version":"synthetic-v1","potential_cents":1000000,"observed_arc_cents":400000,"observed_ahb_cents":250000,"arc_cents":400000,"ahb_cents":250000,"captured_cents":650000,"signed_gap_cents":350000,"ranking_gap_cents":350000,"status":"COMPLETE","exceptions":[],"segment":"Grow","overcapture":false}
```
Blocked record: captures/gaps null; observed amounts may be diagnostic. Summary sums complete accounts only; zero complete accounts produces null money totals. 
Engagement input:
```json
{"tpid":"DEMO-001","workstream":"SQL_RECLASS","owner":"Demo CSA","status":"DISCOVERY","blocker":"","next_action":"Schedule synthetic workshop","milestone_ref":"DEMO-MS-1"}
```
Accepted workstreams SQL_RECLASS, WINDOWS_ESU, SQL_ESU, MODERNIZATION, CUSTOMER_VALUE. Status DISCOVERY, ENGAGED, BLOCKED, CUSTOMER_DECLINED, PLANNED, DELIVERED. Owner 1–80 chars, blocker <=500, next action 1–500, milestone optional synthetic reference. No MSX writeback.
## Proposed authenticated v1 (not implemented)
| Endpoint | Authorization | Purpose |
|---|---|---|
| POST /v1/imports | steward | dry run approved artifact manifest, idempotency key; 202 |
| GET /v1/imports/{id} | steward | validation issues, counts, hash, scope |
| POST /v1/snapshots | steward | create draft using selected certified batch IDs and rule version |
| POST /v1/snapshots/{id}/publish | authorized reviewer | approve immutable snapshot, optimistic concurrency |
| GET /v1/reconciliations?period=&scope=&cursor= | scoped reader | paginated snapshot-specific results |
| GET /v1/exceptions?state=&cursor= | scoped steward/CSA | diagnostics and ownership |
| POST /v1/exceptions/{id}/resolve | steward | reason + reviewed mapping/coverage reference; recompute not mutate published fact |
| GET /v1/accounts/{tpid}/history | scoped reader | monthly comparison and evidence |
| POST /v1/accounts/{tpid}/engagements | scoped CSA | validated append event, actor from token |
| GET /v1/resources | authorized reader | approved links |
Production common error envelope: code, message, correlation_id, optional structured field errors. 401/403 for auth failure, 409 idempotency/version conflict, 429 throttling; avoid account enumeration. No real connectors or deployment until approvals.
