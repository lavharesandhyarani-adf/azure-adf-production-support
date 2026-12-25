# Azure Monitor queries

Enable ADF diagnostic settings with resource-specific tables in Log Analytics. Validate table names and permissions in your workspace.

```kusto
ADFPipelineRun
| where TimeGenerated > ago(24h)
| where Status == "Failed"
| project TimeGenerated, PipelineName, RunId, Status
| order by TimeGenerated desc
```

Create a scheduled query alert when failed run count exceeds zero; route to an authorized action group. Review business impact, activity error and run ID before retry. Never log secrets. These queries are examples and have not been executed against a live workspace.
