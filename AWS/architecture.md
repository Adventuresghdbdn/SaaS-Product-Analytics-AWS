
# AWS Architecture – SaaS Product Analytics

## Architecture Overview

The following diagram illustrates the AWS data processing workflow.

```mermaid
flowchart TD
    A["Raw CSV Datasets"] --> B["Amazon S3 - Raw Folder"]
    B --> C["AWS CloudShell"]
    C --> D["Python Data Processing"]
    D --> E["Parquet Files"]
    E --> F["Amazon S3 - Processed Folder"]
    F --> G["Amazon Athena"]
    G --> H["SQL Analytics Queries"]
    H --> I["Business Insights"]
```

## Implementation Workflow

1. Uploaded four raw CSV datasets to Amazon S3.
2. Used Python in AWS CloudShell to clean and transform the datasets.
3. Converted the cleaned datasets into Parquet format.
4. Stored processed Parquet files in Amazon S3.
5. Created an Athena database and four external tables.
6. Executed SQL queries in Athena to derive business KPIs.

## AWS Services Used

- **Amazon S3:** Cloud data storage.
- **AWS CloudShell:** Python execution environment.
- **Amazon Athena:** Serverless SQL analytics.

## Execution

The data processing pipeline was executed manually using AWS CloudShell.

## Power BI

The existing Power BI dashboard was developed using the SQL Server project. Direct Athena-to-Power BI connectivity remains a future enhancement.
