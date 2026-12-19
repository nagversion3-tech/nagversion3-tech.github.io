# Architecture
## Local baseline (implemented)
```mermaid
flowchart LR
 P[Synthetic potential CSV] --> R[Python exact reconciliation]
 A[Synthetic actual CSV] --> R
 C[Coverage CSV] --> R
 M[Versioned mapping] --> R
 R --> F[FastAPI JSON]
 E[(Local SQLite engagements)] <--> F
 F --> U[React + Fluent UI]
```
Backend computes deterministic results from files at request time; no network calls. SQLite stores append-only engagement records. Vite proxies /api to loopback FastAPI. No authentication in synthetic-only local runtime; never bind to a public interface. All periods are ISO YYYY-MM labels, not asserted official fiscal-calendar mapping. 
## Proposed enterprise target (not implemented)
```mermaid
flowchart TB
 A[Authorized ADS Accelerate export] --> S[Governed staging]
 B[Authorized ACR SL hierarchy export] --> S
 L[Approved license reference] --> S
 S --> V[Validation + immutable source batches]
 V --> R[Deterministic rules / exceptions]
 R --> D[(Approved Azure SQL or equivalent)]
 D --> API[FastAPI authenticated API]
 E[Entra ID + scoped roles] --> API
 API --> UI[React Fluent UI]
 UI --> SP[Authorized SharePoint resource links]
 API --> AUD[Restricted audit and monitoring]
```
Do not assume model endpoints or permission grants exist. Prefer approved feeds or manually certified exports before an automated connector. Source snapshots live in controlled storage; store hash and lineage; version rules and produce immutable published snapshots. Use least-privilege managed identity for ingestion, distinct application read/write identities, private networking if required. Source data remains within approved tenant and boundaries. ArcBox is isolated from app and never supplies customer data.
## Boundaries
- Ingestion: schema validation, explicit data coverage at account-month/source level, stable source record ID, correction/version metadata.
- Reconciliation: pure deterministic function, integer cents, no external calls, mapping registry.
- Workflow: event-sourced engagement notes; no change to financial facts.
- Presentation: filters, money formatting, exception explanations; no financial arithmetic except safe formatting.
- Audit: snapshot hash, user/role, change, reason, timestamp, rule version; no sensitive payload in telemetry.
## Alternatives and decisions
SQLite for low-friction development only; use approved managed relational DB for concurrent users. React + FastAPI supports Copilot code iteration; native Teams/SharePoint links are distribution, not authorization. Avoid microservices until usage warrants them. The report is a read model, not a finance system of record.
## Reliability
Staging -> validate -> reconcile -> review -> publish. Never edit historical snapshot in place. Replay same input and version deterministically. Separate stale vs missing. Retry idempotently with batch hash, preserve adjustments, use transaction for publish. Proposed operational metrics: import failure, reconciliation exceptions, age of last certified snapshot, API latency. Alert data steward, not customers. Recovery and retention require approved policy.
