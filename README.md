# SaaS Product Analytics Dashboard | AWS Data Engineering Extension

An end-to-end SaaS analytics project combining **Python, SQL Server, Power BI and AWS** to analyze user behaviour, product engagement, feature adoption, revenue and customer churn.

The project demonstrates both business analytics and cloud-based data processing using Amazon S3, AWS CloudShell and Amazon Athena.

---

## Project Overview

SaaS businesses generate large amounts of user activity and subscription data. Understanding this data helps businesses improve customer engagement, increase feature adoption, monitor recurring revenue and reduce churn.

This project uses four datasets to build an analytics workflow and extend it to AWS cloud infrastructure.

### Business Objectives

- Analyze user behaviour and engagement.
- Identify popular and underutilized product features.
- Monitor subscription performance and Monthly Recurring Revenue (MRR).
- Understand customer churn and retention.
- Build a cloud-based data processing and SQL analytics workflow.

---

## Technology Stack

| Category | Tools |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy, Matplotlib, Seaborn |
| Database | Microsoft SQL Server |
| Visualization | Power BI |
| Cloud Storage | Amazon S3 |
| Cloud Processing | AWS CloudShell |
| Cloud Analytics | Amazon Athena |
| Data Format | CSV, Parquet |
| Version Control | Git, GitHub |

---


## Project Architecture

The following diagram shows the end-to-end analytics workflow and AWS extension.

```mermaid
flowchart TD
    A["Four SaaS CSV Datasets"] --> B["Python Data Analysis"]
    A --> C["SQL Server"]
    B --> D["EDA and Data Insights"]
    C --> E["SQL Analytics"]
    E --> F["Power BI Dashboard"]
    D --> F

    A --> G["Amazon S3 - Raw Data"]
    G --> H["AWS CloudShell"]
    H --> I["Python Data Processing"]
    I --> J["Parquet Files"]
    J --> K["Amazon S3 - Processed Data"]
    K --> L["Amazon Athena"]
    L --> M["SQL Analytics and KPIs"]
```


## 1. Dataset Description

The project uses four datasets:

| Dataset | Raw Records | Cleaned Records |
|---|---:|---:|
| Users | 5,000 | 5,000 |
| Sessions | 20,000 | 6,566 |
| Feature Usage | 15,000 | 14,995 |
| Subscriptions | 5,000 | 5,000 |
| **Total** | **45,000** | **31,561** |

The datasets cover users, sessions, product feature usage and subscription information.

---

## 2. Python Data Analysis

Python and Pandas were used to inspect, clean and analyze the datasets.

Key activities:
- Data inspection and quality checks.
- Handling missing and duplicate records.
- Data transformation and preprocessing.
- Exploratory Data Analysis (EDA).
- Analysis of engagement, feature usage and subscription trends.

**Main file:** `Python/saas_analytics_eda.py`

---

## 3. SQL Server Analytics

Microsoft SQL Server was used for structured data cleaning and business analysis.

Key SQL concepts:
- SELECT, WHERE and GROUP BY
- JOIN operations
- Common Table Expressions (CTEs)
- CASE statements
- Aggregate functions
- Window functions

**Main file:** `SQL/saas_analytics_complete.sql`

---

## 4. Power BI Dashboard

The Power BI dashboard presents the key business metrics across four pages.

### Dashboard Pages

**Page 1 – Executive Overview**

![Executive Overview](screenshots/page1_executive_overview.png)

**Page 2 – User Behaviour & Engagement**

![User Behaviour](screenshots/page2_user_behaviour.png)

**Page 3 – Feature Adoption & Usage Analytics**

![Feature Adoption](screenshots/page3_feature_adoption.png)

**Page 4 – Churn & Retention Analytics**

![Churn and Retention](screenshots/page4_churn_retention.png)

---

## 5. AWS Cloud Implementation

The project was extended using AWS to demonstrate cloud storage, data processing and serverless SQL analytics.

### Amazon S3 – Data Storage

- Created an S3 bucket for the SaaS analytics project.
- Uploaded all four original CSV datasets.
- Enabled S3 Block Public Access.
- Used server-side encryption (SSE-S3).
- Organized raw and processed data into separate folders.

### S3 Folder Structure

```text
S3 Bucket
│
├── raw/
│   ├── users.csv
│   ├── sessions.csv
│   ├── feature_usage.csv
│   └── subscriptions.csv
│
├── processed/
│   ├── users/users.parquet
│   ├── sessions/sessions.parquet
│   ├── feature_usage/feature_usage.parquet
│   └── subscriptions/subscriptions.parquet
│
└── athena-results/
```

### AWS CloudShell – Python Processing

A Python script was executed through AWS CloudShell to process the raw datasets.

The pipeline:
1. Reads the original CSV files from S3.
2. Applies the established data-cleaning rules.
3. Converts cleaned datasets into Parquet format.
4. Uploads processed files back to S3.

**Main file:** `AWS/s3_data_pipeline.py`

### Processing Results

| Dataset | Processed Records |
|---|---:|
| Users | 5,000 |
| Sessions | 6,566 |
| Feature Usage | 14,995 |
| Subscriptions | 5,000 |

### Amazon Athena – Serverless SQL Analytics

Created the Athena database:

`saas_analytics`

Created four external tables:
- users
- sessions
- feature_usage
- subscriptions

Athena was used to query the processed Parquet datasets.

Three business analysis areas were covered:

1. User plan distribution.
2. Monthly Recurring Revenue (MRR) from active subscriptions.
3. Subscription churn rate.

**SQL file:** `AWS/athena_queries.sql`

---

## 6. Repository Structure

```text
SaaS-Product-Analytics-AWS/
│
├── AWS/
│   ├── s3_data_pipeline.py
│   ├── athena_queries.sql
│   └── architecture.md
│
├── Python/
│   └── saas_analytics_eda.py
│
├── SQL/
│   └── saas_analytics_complete.sql
│
├── data/
│   ├── users.csv
│   ├── sessions.csv
│   ├── feature_usage.csv
│   └── subscriptions.csv
│
├── screenshots/
│   ├── page1_executive_overview.png
│   ├── page2_user_behaviour.png
│   ├── page3_feature_adoption.png
│   └── page4_churn_retention.png
│
├── README.md
└── README_backup.md
```

---

## 7. Key Learnings

- Performed end-to-end data cleaning and exploratory analysis using Python.
- Used SQL Server for structured business analytics.
- Developed a multi-page Power BI dashboard.
- Implemented cloud-based data storage using Amazon S3.
- Processed CSV datasets and converted them into Parquet format using Python.
- Queried processed cloud data using Amazon Athena.
- Understood how traditional analytics workflows can be extended using AWS services.

---

## 8. Future Enhancements

- Automate the data pipeline using AWS Lambda.
- Schedule recurring data processing.
- Implement automated data quality checks.
- Explore direct Athena-to-Power BI connectivity.
- Build a fully integrated cloud analytics dashboard.

---

## Author

**Saurabh Kumar Singh**

GitHub: [Adventuresghdbdn](https://github.com/Adventuresghdbdn)

**Project:** SaaS Product Analytics Dashboard with AWS Integration
