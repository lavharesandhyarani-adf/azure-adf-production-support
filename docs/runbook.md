# Production support runbook

| Scenario | Investigation | Recovery |
|---|---|---|
| Authentication failure | Check identity, RBAC, secret expiry | Restore approved permissions; rerun after validation |
| Timeout | Check source health, integration runtime and volume | Retry transient failures with bounded retries |
| Duplicate rows | Compare batch IDs and business keys | Quarantine duplicates; use idempotent merge |
| SLA breach | Compare duration with baseline | Escalate and investigate bottleneck |

## Incident workflow
1. Record pipeline/run ID, UTC timestamp, impact and error code.
2. Inspect ADF Monitor and failed activity output. Avoid copying secrets.
3. Identify affected batch and downstream dependencies.
4. Obtain approval for recovery; verify idempotency before rerun.
5. Reconcile source and target counts, validate keys and notify stakeholders.
6. Document root cause and preventive action.

## Azure setup
Create an ADF instance and ADLS Gen2 account in a sandbox subscription. Configure a managed-identity linked service and grant least-privilege storage access. Create DelimitedText datasets named SalesSource and SalesSink pointing to separate input/output paths. Adapt the pipeline definition for deployment. Enable diagnostic settings to Log Analytics. No credentials are included. Cloud deployment is not tested.

## Sample KQL
```kusto
ADFPipelineRun
| where TimeGenerated > ago(24h)
| where Status == "Failed"
| project TimeGenerated, PipelineName, RunId, Status
```
Requires resource-specific diagnostic tables.
