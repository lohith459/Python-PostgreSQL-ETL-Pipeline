# Automated ETL Pipeline Using Python & PostgreSQL

## Project Overview
This project demonstrates a beginner-level automated ETL pipeline using Python, pandas, PostgreSQL, and SQLAlchemy.

The pipeline:
- Extracts data from CSV files
- Cleans and transforms the data
- Joins multiple datasets
- Loads processed data into PostgreSQL

---

## Technologies Used
- Python
- pandas
- PostgreSQL
- SQLAlchemy
- pgAdmin

---

## ETL Workflow

CSV Files
↓
Python ETL Script
↓
Data Cleaning & Transformation
↓
PostgreSQL Database

---

## Features
- Automated CSV ingestion
- Duplicate removal
- Null value handling
- Datatype conversion
- Dataset joins
- PostgreSQL automated loading

---

## Files
- customer_details.csv
- basket_details.csv
- etl_pipeline.py

---

## How to Run

Install libraries:

```bash
pip install -r requirements.txt
```

Run ETL pipeline:

```bash
python etl_pipeline.py
```

---

## Output
Final processed table loaded into PostgreSQL:

customer_basket_data