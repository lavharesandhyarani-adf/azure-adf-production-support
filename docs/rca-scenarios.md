# Production support RCA practice
All incidents below are hypothetical exercises, not actual employer incidents.

| Incident | Evidence to collect | Recovery | Prevention |
|---|---|---|---|
| ADF authentication failure | Run ID, activity error, identity permissions | Restore approved access and rerun affected batch | Least privilege and access review |
| Copy timeout | Duration, source load, IR metrics | Resolve bottleneck, retry bounded batch | Tune partitioning and monitor SLA |
| Duplicate records | Business key counts, batch IDs | Quarantine duplicates and reconcile | Idempotent merge and unique keys |
| Schema drift | Source schema and mapping | Approve schema change and replay | Contract checks |
| Watermark advanced early | Control table and target counts | Restore approved checkpoint and replay | Commit checkpoint only after validation |

## RCA template
Incident ID; impact; detection; timeline (UTC); evidence; confirmed root cause; contributing factors; recovery; reconciliation; preventive actions; owner; due date.
Do not declare root cause until evidence supports it. Obtain authorization before production changes.
