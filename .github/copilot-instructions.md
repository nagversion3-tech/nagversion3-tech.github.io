# Repository-wide Copilot instructions
You are implementing an internal HLS modernization execution tool, not a pricing calculator.
- Follow docs/PRD.md and docs/reconciliation.md. Mark confirmed requirements C, proposed P, unverified U; do not implement U as a production rule.
- Start with synthetic fixtures only. Never access internal services, scrape Power BI, authenticate, upload data, deploy resources, change licensing, or activate ESU without separately approved scope. Never add confidential names, IDs, exports, credentials, or report links to Git.
- Stack: React TypeScript, Fluent UI v9, FastAPI, Python Decimal or integer cents, SQLite local only. Production design is proposed, not enabled.
- Treat month and TPID as compound business key; fiscal calendar from owner; preserve source period, lineage, rule version, coverage, currency, signed amounts. No fuzzy customer-name joins, missing-to-zero, summing annual/monthly, inferred rates, double-counted rows, or classification by broad substring.
- Explicit source-completeness certification required before absent captured amounts may be zero. Unmapped rows block the corresponding result pending review. Distinct Arc and Azure AHB routes are summed only after mapping and deduplication. Windows, ESU, PAYG and compute are separate.
- Use exact money arithmetic; API money is integer USD cents. UI labels monthly figures and incompleteness. Keep raw signed gap; ranking gap floor at zero is display only. Never call gap guaranteed new revenue.
- No LLM for financial computation. If adding a copilot later, use approved retrieval, read-only data, citations, and explicit human confirmation for any action.
- Maintain accessible Fluent UI controls, keyboard navigation, loading/error/empty states, semantic labels and responsive layout.
- Tests first for changes to reconciliation. Run Python unittest and TypeScript build; update contracts and acceptance criteria. Do not claim validation if not run.
- Keep local server bound to loopback. Production auth is fail-closed, tenant-scoped with per-account permissions, managed identity, audits and review. No silent fallback to demo auth.
- ArcBox work is a separate branch/repository; do not put lab provisioning into application runtime. Respect licensing, budget, approved region, image provenance and teardown.
- Ask for human decisions on ambiguous report taxonomy, period definitions, coverage, retention and access. Explain assumptions in PR summaries.
