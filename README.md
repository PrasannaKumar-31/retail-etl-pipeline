# Retail ETL Pipeline Project

## Project Overview

Built an end-to-end ETL (Extract, Transform, Load) pipeline using Python, MySQL, and Linux. The pipeline extracts raw retail sales data from CSV files, performs data validation and cleaning, loads clean data into a relational database, and automatically executes using Linux cron scheduling.

---

## Tech Stack

* Python
* Pandas
* MySQL
* SQLAlchemy
* Linux (WSL Ubuntu)
* Cron Scheduler
* Git & GitHub

---

## ETL Workflow

### Extract

* Read customer, product, and sales CSV files.

### Transform

* Handle missing customer names.
* Remove invalid product prices.
* Remove duplicate sales records.
* Remove invalid customer references.
* Remove invalid dates.
* Remove negative sales amounts.

### Load

* Load cleaned data into MySQL tables.
* Maintain primary and foreign key relationships.

---

## Logging

Implemented logging to track:

* Extraction metrics
* Data cleaning metrics
* Load status
* Pipeline execution status

---

## Automation

Configured Linux cron jobs to automate ETL execution.

---

## SQL Analysis

Implemented business SQL queries:

1. Total revenue generated.
2. City with highest customer count.
3. Customer-product sales report.
4. Highest revenue generating product.
5. Highest spending customer.

---

## Project Structure

```text
mini_de_project/
├── config/
├── data/
│   ├── raw/
│   ├── processed/
│   └── rejected/
├── docs/
├── logs/
├── scripts/
│   └── etl_pipeline.py
├── sql/
│   └── analysis_queries.sql
├── requirements.txt
└── README.md
```
