# HLS Modernization Intelligence Hub — development starter kit
Version 0.1.0 | 2026-12-18 | Synthetic-only development baseline

## Live synthetic demo
https://nagversion3-tech.github.io/

The public GitHub Pages build uses synthetic fallback fixtures and does not expose the local FastAPI database or any real customer data.

A local-first reference implementation for a proposed internal HLS CSA hub. The first release reconciles monthly SQL Software Assurance (SA) reclass potential and realized reclass at TPID level. The second workstream tracks account execution and organizes enablement guidance. This is not an official Microsoft finance system or a production deployment.

The prototype is aligned with the proposed SQL Modernization Initiative and Madhu-led program context. Initiative ownership and thresholds remain unapproved until the owners confirm them.

## Start in VS Code
1. Extract this ZIP to an approved work development location. Open the extracted folder in VS Code.
2. Read `docs/PRD.md`, `docs/reconciliation.md`, and `.github/copilot-instructions.md`.
3. Use GitHub Copilot Agent mode with `docs/implementation-prompts.md` one phase at a time. Review changes before running tools. Never copy internal work materials to a personal repository.
4. Run the local reference backend and frontend in separate terminals.

Backend (Python 3.11+):
```powershell
cd backend
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m unittest discover -s tests -v
.venv\Scripts\python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```
On macOS/Linux substitute `.venv/bin/python`. API docs: http://127.0.0.1:8000/docs

Frontend (Node 22+ recommended):
```powershell
cd frontend
npm ci
npm run dev
```
Open http://127.0.0.1:5173. Run `npm run build` after package installation. The UI uses a Vite local API proxy. No login is implemented in this local synthetic-only prototype. Never expose it externally. No Azure resources are created.

## Included
- PRD, evidence/decision register, architecture, security, data contract, database schema, API contract and acceptance plan.
- Python/SQLite reconciliation reference implementation, API and unit/integration tests.
- React/TypeScript/Fluent UI dashboard, account list and engagement tracker.
- Synthetic CSV fixtures, edge cases and sample resource catalog.
- Independent ArcBox customization design (no deployment scripts or credentials).

## Order of delivery
1. Validate the rule mapping and fiscal month against approved report exports; get Madhu's signoff.
2. Demonstrate the monthly baseline and exception handling using synthetic data.
3. Add persistent execution workflow and curate SharePoint links.
4. Obtain data-owner approval; implement authenticated connectors and compliant hosting.
5. Keep ArcBox customization as an independent engineering workstream.

No official rates, real account names, TPIDs, customer resource IDs, internal report URLs, exported source files, tokens or confidential records are included. Actual reports and FAQs stay inside authorized systems. All currency values here are fabricated test fixtures, never finance estimates.
