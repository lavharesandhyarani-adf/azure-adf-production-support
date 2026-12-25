# Interview preparation
This is a personal synthetic portfolio; distinguish local tests from cloud execution.

1. **Explain architecture.** ADF orchestrates ingestion, ADLS stores raw batches, Databricks validates and merges into Delta, monitoring detects failures.
2. **What is a watermark?** A checkpoint marking processed source changes. Capture an upper bound before extraction and advance only after successful reconciliation.
3. **How do you handle late data?** Inclusive boundaries handle equal timestamps; older arrivals require a lookback window or CDC and idempotent upsert.
4. **How do you avoid duplicates?** Use stable business keys, validate batch uniqueness, and merge rather than append blindly.
5. **How do you troubleshoot ADF?** Inspect pipeline and activity run IDs, error codes, linked service, IR and source/target metrics.
6. **When do you retry?** For transient faults with bounded retry; fix deterministic errors first.
7. **How do you reconcile?** Compare source, accepted and rejected counts plus business totals.
8. **What is CI/CD?** CI runs tests on changes; CD deploys reviewed artifacts using environment-specific configuration and approvals. This repository currently implements CI, not cloud CD.
9. **What is RCA?** Evidence-based analysis of root cause, impact, recovery and preventive actions.
10. **How do you protect secrets?** Managed identities and Key Vault; never commit credentials.
11. **What is Delta MERGE?** Conditional insert/update by key; reject ambiguous duplicate source keys first.
12. **How do you handle SLA breach?** Assess impact, notify stakeholders, restore service, reconcile and document.
