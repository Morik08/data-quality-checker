# Data Quality Checker (Python / pandas)

Short Python script for running basic data quality checks on a dataset using pandas.
The script loads a CSV file, inspects the data for common issues, duplicates and such then creates a JSON file report that can be used before the data is used in analytics or reporting workflows.

## What it checks
Row count: Total number of rows in the dataset
Missing values: Looks for missing values for each column
Duplicate rows: Detects duplicate records in the dataset

## Output
The script prints a summary report in the terminal and also saves the results as a JSON file.

## Summary
This project demonstrates a simple data validation step that is commonly used in analytics pipelines before data is used for dashboards, reporting, or further processing.

python src/data_quality_check.py