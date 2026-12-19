---
description: "Phase 1: harden deterministic reconciliation"
---

Implement test-first ingestion validation with strict schemas, batch manifest, stable source IDs, integer cents/Decimal and explicit coverage. Version canonical mapping, never infer raw classifications. Handle missing, duplicate, conflict, unmapped, overcapture and signed corrections. Add lineage and immutable replay semantics with synthetic data. Add tests for mismatched months, unknown currency, annual grain, account-only rows and negative adjustments. Preserve blocked rows and diagnostic observed values. No guessed rates. Update API and data contracts.
