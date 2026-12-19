# VS Code GitHub Copilot — phased prompts
Use Agent mode inside approved repo. Open this document plus PRD, reconcile rules and instructions. Run one phase per branch. Require a plan, changed files, tests and assumptions at each checkpoint. Never paste actual accounts/financial reports into unapproved chat.
## Phase 0: inspect and verify
```
Read README, .github/copilot-instructions.md, docs/PRD.md and all specs. Inspect actual code. Produce a matrix of C/P/U requirements vs implemented/partial/not started. Run existing backend tests and frontend build only after dependency installation approval. Do not deploy, connect internal systems or change scope. Report exact failures. Create an implementation checklist and list decisions needed from Madhu.
```
Exit: evidence matrix, tests, open decisions.
## Phase 1: harden deterministic reconciliation
```
Implement test-first ingestion validation with strict schemas, batch manifest, stable source IDs, integer cents/Decimal and explicit coverage. Version canonical mapping, never infer raw classifications. Handle missing, duplicate, conflict, unmapped, overcapture and signed corrections. Add lineage and immutable replay semantics with synthetic data. Add tests for mismatched months, unknown currency, annual grain, account-only rows and negative adjustments. Preserve blocked rows and diagnostic observed values. No guessed rates. Update API and data contracts.
```
Exit: deterministic run, blocked exceptions, signed gap, reproducible tests.
## Phase 2: dashboard and data review
```
Finish React TypeScript Fluent UI dashboard. Improve accessible data table, account detail, period/cohort filters, coverage indicators, blocked totals, proposed Connect/Grow/Protect and exception reason view. Display only complete-account aggregates, clear units and provenance, no authoritative finance claims. Implement monthly comparable cohort change with unknowns. Add UI tests for empty/loading/error, keyboard navigation, formatting signed gap and null. Use only synthetic fixtures.
```
Exit: demo usable, frontend builds, UI tests, no invisible missing values.
## Phase 3: execution loop
```
Implement append-only engagement events, assigned CSA and specialist, customer decision, blocker taxonomy, next action/due date, opportunity/milestone reference, CAF involvement, handoff/escalation. Build history/current state as projections. Implement resource catalog with owner/review date, link validation and access reminder. Keep MSX and SharePoint read/write integrations disabled. Add role/scoping design and mock authorization tests. No real customer records.
```
Exit: one complete synthetic journey and handoff.
## Phase 4: secure enterprise design
```
Design production identity and authorization before implementation. Use approved Entra tenant, token validation, account-specific role enforcement, managed identity and storage, secret scanning, threat model, retention/audit, secure export and redacted metrics. Provide migration scripts and local integration tests with fake identity. Default deny. Keep deployment gated. Document which corporate approvals remain and do not create cloud resources.
```
Exit: security review package and automated tests, no public deployment.
## Phase 5: governed source adapter
```
Use only approved source contracts supplied by owner. Implement connector interface, synthetic stub, then approved auth in separate environment after explicit approval. No scraping or broad API permission. Dry run a closed-month import, record hashes, source schema, period, currency and coverage. Compare against steward hand-calculated cases, resolve outliers, publish reviewed version only. Never backfill using estimated rates.
```
Exit: approved source manifest, signoff, reconciliation evidence.
## Phase 6: pilot and scale
```
Prepare one-territory pilot plan, runbook and training. Measure manual effort saved, coverage, exceptions, customer outcomes and documented realized changes without attributing all revenue to initiative. Provide rollout/rollback, owner and escalation path. Propose SharePoint/Teams distribution links; verify permission boundaries. Do not publish or send without approval.
```
Exit: pilot signoff, access review, support readiness.
## Parallel lab workstream
Use arcbox/SPEC.md in a separate repository/branch. Inspect pinned upstream before proposing patches. No resource provisioning, license changes or ESU charges until approval.
