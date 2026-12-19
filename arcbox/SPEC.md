# Independent ArcBox customization specification
Status: C = requested in meetings; P = proposed implementation; U = requires validation. This is a specification, not an executed deployment. Separate repo/branch in approved organization; no dependency on Hub runtime.

## Objective and requirements
- C: CSA hands-on environment demonstrating Arc agent onboarding, SQL extension, configuration, inventory, monitoring, troubleshooting, and customer-facing ESU education.
- C: Replace one Linux guest with Windows Server 2016, add SQL Server 2016 either on that machine or a separate guest. Preserve existing demo environment usefulness.
- C: Document prerequisites, network allowlisting, connection/access, Key Vault/Bastion issues; Infra colleagues review networking.
- P: Keep total guest count unchanged when possible, make legacy configuration opt-in, retain upstream default profile. One guest can host both Windows and SQL 2016 for minimum resource cost; separate guest only if justified. Do not assume exact upstream VM names or count (meeting lab had five).
- U: Verify current Arc support, approved legacy ISO/VHD availability, SQL licensing/media, host size/nested virtualization, region capacity, corporate restrictions, extension compatibility, ESU enrollment/cost and safety.
## Reference
Official ArcBox for IT Pros: https://jumpstart.azure.com/azure_jumpstart_arcbox/ITPro
Official landing page: https://jumpstart.azure.com/azure_jumpstart_arcbox
Authoritative upstream repository link should be obtained from current official page and pinned to reviewed commit. Jumpstart is in maintenance mode according to its landing page; no assumption of current legacy guest support.
## Architecture proposal
```mermaid
flowchart LR
 U[CSA via approved access] --> B[Bastion or approved private access]
 B --> H[Nested virtualization host]
 H --> W[Existing Windows guests]
 H --> L[Remaining Linux guest]
 H --> X[Legacy Windows 2016 guest]
 X --> S[SQL 2016 optional]
 W --> A[Azure Arc control plane]
 L --> A
 X --> A
 A --> I[Inventory / extension status]
 S --> I
```
Use isolated lab subscription and dedicated RG, no customer VPN/data, no public RDP/SQL, no plaintext secrets, least privilege registration. Use approved media only, isolated legacy guest, minimal outbound endpoints documented by current official prerequisites. Validate actual nested network/NAT/DNS/HTTPS and extension download paths; private link and Arc gateway are optional separately scoped experiments, not default.
## Step-by-step engineering plan
1. Acquire corporate lab approval, cost owner, approved subscription/region and quota. Clone/fork approved upstream; record commit SHA, license, layout and baseline deployment instructions.
2. Inventory IaC, cloud host SKU, guest image provisioning, Hyper-V VM generation/boot, virtual network switch/NAT, guest bootstrap/credential retrieval and Arc onboarding. Locate Linux guest definition to replace; do not guess file paths.
3. Add optional profile parameters: legacyWindowsEnabled (default false), legacySqlEnabled (default false; requires legacy Windows), legacyGuestName, approvedMediaReference, guest memory/CPU/disk, registration region, tags, expiration date. Never expose credentials in parameters or outputs.
4. Add legacy Windows guest from approved media with supported boot method, guest drivers, patch baseline, unique hostname and local admin handling via approved secret mechanism. Verify unattended install and idempotent guest boot. Keep all default guests unchanged when feature disabled.
5. Optionally install SQL Server 2016 using approved nonproduction licensing and media, supported service pack/updates and synthetic demo DB. No customer data, no default SQL auth or public listener, no unlicensed production edition. Check actual compatibility and supported license designation before onboarding.
6. Generate Arc onboarding using approved method; register guest, verify agent and connectivity. Install SQL extension only if opted in and supported. Validate discovery, inventory, health and appropriate actual license setting. Do not mark an unentitled demo Paid/L+SA and do not attempt to generate real reclass.
7. Produce walkthrough: Windows ESU eligibility screen, SQL ESU options, SQL inventory, license type considerations, extension disconnected/failure diagnostics, assessment features only if available, Fabric Database Hub as separately validated optional demo. Never activate paid ESU/Defender or other consumption services without explicit approval. Explain costs/feature prerequisites.
8. Test redeploy, stop/deallocate or clean up, document recovery, cost controls and teardown. Deallocate alone may leave storage/network charges; check resources and budgets.
## Preflight
- Confirm account/subscription/tenant/RG, allowed location, VM SKU capability and quota, approved host/guest images, nested virtualization support, storage size, expected cost envelope, expiration tag.
- Validate DNS, outbound HTTPS/TLS, proxy/allowlisting using current Arc docs, allowed resource providers and identities; no changes to corporate security to force deployment.
- Confirm role assignments minimal to onboard and read; store secrets in approved vault, ephemeral credentials; secret retrieval auditable. No passwords in prompt, repo, logs.
## Demo test matrix
| ID | Case | Expected |
|---|---|---|
| L01 | Feature off | Existing baseline unchanged |
| L02 | Feature on | Approved 2016 guest boots; guest count as agreed |
| L03 | SQL enabled | SQL version identified and demo query works using approved credentials |
| L04 | Arc onboarding | Agent connected and resource visible in lab |
| L05 | SQL extension | SQL instance discovered; license reflects actual entitlement |
| L06 | Connectivity failure | Diagnose agent/extension/network without weakening security |
| L07 | ESU walkthrough | Eligibility/options demonstrated; no paid enrollment |
| L08 | Repeat deployment | No duplicate guest or unintended license changes |
| L09 | Teardown | Approved lab resources removed, no secret leaks, budget checked |
## Copilot engineering prompt
Inspect upstream at the pinned commit and return exact file locations and dependency graph first. Propose minimal backward-compatible change to introduce an opt-in Windows Server 2016 guest and optional SQL Server 2016 guest setup, preserving baseline and total guest count where feasible. Explain image provenance, license assumptions, networking, secure secret handling, quota and estimated-cost validation procedure. Generate patch only after review; produce dry-run plan and tests, do not deploy or activate paid services. Report blockers rather than substituting unapproved media. 
## Deliverables and gates
Design review (Infra + Data CSA) -> media and quota approval -> patch PR -> dry run -> approved lab deployment -> validation evidence -> quickstart -> approved internal distribution. Include source commit, parameters, prerequisites, expected resource list, troubleshooting, cleanup and known limitations. No live deployment in this starter kit.
