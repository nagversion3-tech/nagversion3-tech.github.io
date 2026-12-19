# Security and compliance requirements
Local demo has no production authorization. Only synthetic fixtures; local API and dev server bound to loopback. Do not deploy this build to any shared or public environment.
| Control | Production acceptance |
|---|---|
| Identity | Approved Entra app registration, validate issuer/audience/signature/expiry/tenant; no anonymous or fallback development access. |
| Authorization | Explicit manager/CSA/steward/admin roles and account scope on every endpoint, including export and resource links. Deny by default; validate claims server-side and enforce database scoping. |
| Data classification | Internal business data only in approved tenant; no PHI, credentials, raw customer telemetry or unnecessary personal fields; data owners approve fields and purpose. |
| Data access | Approved read-only service identities, authorized reports/exports, least privilege; no scraping, token reuse, broad tenant access or cross-account access. |
| Storage | Approved services, encryption, private connectivity as required, managed identity and secret vault. No actual business files in Git. |
| Audit | Actor, account, action, timestamp, snapshot/version, decision reason, correlation ID; protect from alteration; restrict access; redact payloads. |
| App security | Schema limits, strict CSV allowlist, spreadsheet formula injection mitigation on export, parameterized SQL, XSS/CSRF defenses as applicable, CSP, TLS, no wildcard CORS, rate limits. |
| SDLC | Enterprise private repository and approved Copilot plan/data policies; dependency/SBOM/static scanning, secret scanning, branch protections, reviewed PRs, lockfiles, remediation. |
| Governance | Verify SharePoint permissions at destination; no broad sharing; privacy and retention schedule, deletion/hold and backup recovery approved by owner. |
| Operations | Incident route, audit review, data steward approvals, explicit launch gate, rollback, least privilege support. |
For pilots use synthetic data until corporate-approved storage, security review and authorized source access exist. Engagement notes should contain operational summaries only, not clinical or sensitive personal data. Even with real feeds later, never transmit confidential data to unapproved LLMs or tools. No embedded report links or identifiers in this ZIP.
