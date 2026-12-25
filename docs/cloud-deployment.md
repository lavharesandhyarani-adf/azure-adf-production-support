# Azure sandbox deployment checklist
Cloud execution is not yet verified. Use an authorized subscription and budget.
1. Create a resource group, Azure SQL database, ADLS Gen2 account, Data Factory and Databricks workspace.
2. Enable managed identities and grant scoped storage and SQL permissions. Configure networking and Key Vault as required.
3. Create source and sink linked services and datasets matching adf/pipeline.json. Import the pipeline after reviewing references.
4. Upload synthetic data/demo_orders.csv to a dedicated raw location. Configure Databricks notebook widgets with distinct authorized paths.
5. Run a sandbox batch, inspect accepted/rejected counts, rerun and reconcile. The sample has one negative amount intended for rejection.
6. Enable ADF diagnostics and configure the KQL alert in docs/monitoring-kql.md.
7. For CD, export a validated ADF ARM template, configure GitHub environment approval and Azure federated identity, and deploy to a dedicated sandbox using the workflow below.
8. Record actual run IDs and screenshots only after execution. Delete unused resources to avoid costs.
