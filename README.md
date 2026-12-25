# Azure Data Factory | Production Support Portfolio

A hands-on portfolio demonstration of Azure Data Factory pipeline monitoring, incident triage, SLA monitoring and SQL data quality validation. Uses synthetic data, not employer or customer data.

## Architecture
```mermaid
flowchart LR
 A[ADLS source CSV] --> B[ADF Copy Pipeline]
 B --> C[ADLS target]
 B --> D[ADF Monitor / Log Analytics]
 D --> E[Support triage]
 C --> F[SQL validation concept]
 G[Synthetic run CSV] --> H[Local Python monitor]
 H --> E
```

## Skills demonstrated
- Azure Data Factory copy activity, retry and timeout configuration
- Pipeline failure classification and SLA monitoring
- SQL duplicate detection, null checks and batch reconciliation
- Incident triage, recovery planning and root cause analysis
- Python automation and unit testing

## Repository structure
| Path | Purpose |
|---|---|
| adf/pipeline.json | Example ADF copy pipeline definition |
| data/sales.csv | Synthetic source data |
| data/pipeline_runs.csv | Synthetic monitoring records |
| src/monitor.py | Offline alert generation |
| sql/validation.sql | Azure SQL / SQL Server validation demo |
| docs/runbook.md | Support scenarios and Azure configuration |
| tests/test_monitor.py | Unit tests |

## Run locally
Requires Python 3.9+; no third-party packages.
```bash
python src/monitor.py
python -m unittest discover -s tests
```
Expected alerts: r002 authentication failure (P2), r003 timeout (P2), r004 duration above 600 seconds (P3). Severity is illustrative and should be adjusted to business impact.

## SQL validation
Execute sql/validation.sql in a sandbox SQL Server or Azure SQL database. The script creates a temporary table with synthetic records and reports duplicates, invalid amounts and aggregate reconciliation metrics.

## Cloud setup
See [support runbook](docs/runbook.md) for configuration and recovery steps. The ADF JSON is an example requiring configured linked services and datasets; it is not a complete infrastructure deployment. The local Python script does not connect to Azure. Live cloud deployment and execution have not been verified.

## Interview discussion
- How do you diagnose a failed ADF activity?
- When is a retry appropriate versus escalation?
- How do you prevent duplicates during reruns?
- How do you reconcile source and target data?

## Author
Sandhyarani Lavhare — Azure Data Engineering / Production Support portfolio.

## Extended portfolio modules
- [Incremental load](src/incremental_load.py): SQLite demonstration with atomic checkpoint and upsert.
- [SQL extraction](sql/incremental_extract.sql): bounded watermark example.
- [Databricks Delta notebook](databricks/orders_to_delta.py): validation and merge.
- [RCA scenarios](docs/rca-scenarios.md) and [interview guide](docs/interview-guide.md).
- [Monitoring KQL](docs/monitoring-kql.md).
- [Cloud deployment checklist](docs/cloud-deployment.md).

## CI and deployment status
[GitHub Actions](https://github.com/lavharesandhyarani-adf/azure-adf-production-support/actions) runs local unit tests and syntax checks. Four prior CI runs passed. The manual sandbox deployment workflow is a scaffold requiring exported ARM templates, Azure OIDC configuration and environment variables. It has not been executed. No live Azure deployment is claimed.
