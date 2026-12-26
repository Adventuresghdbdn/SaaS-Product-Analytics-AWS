

\# AWS Architecture – SaaS Product Analytics



\## Architecture Overview



```mermaid

flowchart TD

&#x20;   A\[Raw CSV Datasets] --> B\[Amazon S3 - Raw Folder]

&#x20;   B --> C\[AWS CloudShell]

&#x20;   C --> D\[Python Data Processing]

&#x20;   D --> E\[Parquet Files]

&#x20;   E --> F\[Amazon S3 - Processed Folder]

&#x20;   F --> G\[Amazon Athena]

&#x20;   G --> H\[SQL Analytics Queries]

&#x20;   H --> I\[Business Insights]



&#x20;   J\[Microsoft SQL Server] --> K\[Power BI Dashboard]





\## Implementation Workflow



1\. Uploaded four raw CSV datasets to Amazon S3.

2\. Used Python in AWS CloudShell to clean and transform the datasets.

3\. Converted the cleaned datasets into Parquet format.

4\. Stored processed Parquet files in Amazon S3.

5\. Created an Athena database and four external tables.

6\. Executed SQL queries in Athena to derive business KPIs.



\## AWS Services Used



\- Amazon S3 – Data storage

\- AWS CloudShell – Python execution environment

\- Amazon Athena – Serverless SQL analytics



\## Execution



The data processing pipeline was executed manually using AWS CloudShell.



\## Power BI



The existing Power BI dashboard was developed using the SQL Server project. Direct Athena-to-Power BI connectivity remains a future enhancement.



