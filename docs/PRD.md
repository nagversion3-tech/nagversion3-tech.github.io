# Product requirements — HLS Modernization Intelligence Hub
## 1. Objective
Reduce monthly manual report reconciliation and give CSAs a common place to track customer engagement, blockers and enablement materials. Customer value comes first: help DBAs understand inventory, SA benefits, assessment, resilience and modernization options; do not pressure customers to alter licensing or adopt unnecessary services.

## 2. Evidence and status
C = explicitly described in December 2026 meetings; not formal product approval. P = proposed design. U = needs validation with owner.
| ID | Status | Requirement / evidence |
|---|---|---|
| C01 | C | Automate TPID-level monthly reconciliation of potential and realized SQL reclass; Madhu currently combines reports manually. |
| C02 | C | Combine Arc-based SQL reclass and Azure SQL AHB reclass; align fiscal month; validate discrepancies against underlying ACR report. |
| C03 | C | Start with directionally useful baseline and investigate outliers; monthly gain measurement. |
| C04 | C | Segment accounts Connect, Grow, Protect; PAYG accounts require protection although reclass is not the relevant metric. |
| C05 | C | Track account, assigned CSA, specialist discussion, customer decision/blocker, opportunity/milestone and status in one place. |
| C06 | C | Central location for slides, recordings, quickstarts, playbooks; team Teams channel exists; SharePoint was discussed. |
| C07 | C | Coordinate Infra/Data CSA and CAF, clarify milestone ownership, capture escalations and support boundaries. |
| C08 | C | Learn Arc deployment/troubleshooting in own demonstration environment; customize lab for Windows Server 2016 and SQL Server 2016, with guidance for networking and access. |
| C09 | C | Track separate ESU and reclass impacts; use Arc discovery to open migration/modernization conversations. |
| C10 | C | Explain existing SA benefits, validate SQL extension and appropriate license type with customer; no revenue-only justification. |
| P01 | P | React/Fluent UI dashboard and FastAPI service with auditable rule engine. |
| P02 | P | Versioned snapshots, exception queue, data completeness and provenance. |
| P03 | P | Workshop/technical resources catalog linking to authorized SharePoint. |
| P04 | P | Entra identity, per-territory authorization, managed database, scheduled approved feeds. |
| P05 | P | Read-only scenario sensitivity, customer engagement pipeline, export controls and attribution evidence. |
| U01 | U | Approved semantic model or feed access, export data definitions, source owner, refresh and service identity. |
| U02 | U | Exact full SL taxonomy, amendments, fiscal calendar, currencies, source completeness and deduplication IDs. |
| U03 | U | Official finance rules/rates, capacity caps, renewal treatment, multi-TPID changes, accounting restatements. |
| U04 | U | Categorization thresholds for minimal capture; ownership and compliance approval; hosting and retention. |
| U05 | U | ArcBox upstream revision, supported guest media and corporate resource limits; ESU terms. |

## 3. Users and jobs
- Madhu / program lead: confirm methodology and review exceptions; provide enablement materials.
- CSA: view assigned accounts, reconcile, record customer value and next step.
- Manager: aggregate territory only where authorized; see month-over-month movement and blockers.
- Specialist / CAF: collaborate with CSA and confirm milestones, with separately approved access.
- Data steward / finance owner: certify reports, mapping and completeness; review variance.
- Admin: manage configuration and permissions, no implied finance approval.

## 4. Scope, delivery and non-goals
**MVP (first monthly pass):** source-normalized synthetic inputs, monthly TPID summary, Arc and Azure AHB breakdown, coverage, signed gap, exception queue, Connect/Grow/Protect proposal, CSV-ready schema. Accept only a closed period once finance owner confirms.
**Next:** engagement log, account action plan, milestone references, curated knowledge links, month-over-month signed changes; launch pilot with one territory. 
**Later (approval gated):** scheduled governed semantic model access, Entra/role scope, true source snapshots, approved SharePoint or Teams app, optional read-only assistant, modernize assessment and ESU trends.
**Non-goals:** official accounting or seller credit calculator, automatic licensing conversion, automatic opportunity creation, customer tenant data extraction, guaranteed savings, predictive ACR based on invented rates, moving confidential files to this prototype. No direct PHI/PII or customer credentials.
## 5. Workflows
1. Steward receives approved exports for same fiscal period, records hash, source version and coverage. Normalizes TPID and exact meter path; dry-run shows schema and duplicates. Reject ambiguous inputs.
2. Reconciliation groups by TPID + fiscal month; displays potential, Arc, AHB, captured, signed gap and statuses. Show reason when blocked, never silently substitute 0. Steward resolves exceptions and publishes a versioned snapshot.
3. CSA reviews account; contacts specialist and DBA/infra stakeholders; identifies value and obstacles. Record next action and owner; link milestone (manual only). Track Connect/Grow/Protect; separate PAYG.
4. Program lead reviews monthly change, checks source revisions, and reports initiative association only with documented evidence. Capture customer outcomes alongside finance movement.
5. CSA accesses curated guides; deploys isolated approved lab separately; show inventory, assessments, supported SA benefits and migration pathways; validate costs and eligibility first.
## 6. UX
Overview: period selector, complete-account totals, coverage count, potential/capture/gap, ranked table with separate revenue routes; exceptions shown in row. Account view: evidence, segment, ownership, history, renewal only if approved field, next action. Engagement log: append events with UTC date and consistent statuses. Resources: title, purpose, audience, owner, last review, authorized link. No external analytics.
## 7. Success measures
Proposed: monthly processing effort measured versus manual baseline; % accounts reconciled with coverage; variance explained; % priority accounts with next action and owner; customer value engagements completed; separate realized changes for SQL reclass, ESU, PAYG. No numeric targets without program approval.
## 8. Release gates
G0 rule/mapping review + approved source dictionary; G1 synthetic unit tests and UI demo; G2 manual closed-month comparison on authorized environment; G3 security/identity/retention review, approved data access; G4 pilot adoption, support and audit review. No production launch until G3/G4.
