import pandas as pd
import json
import os

def load_data(path):
    df = pd.read_csv(path)
    return df

def check_missing_values(df):
    missing = df.isnull().sum()
    return missing

def check_duplicates(df):
    duplicates = df.duplicated().sum()
    return duplicates

def generate_report(df):
    report = {
        "row_count": int(len(df)),
        "missing_values": check_missing_values(df).to_dict(),
        "duplicate_rows": int(check_duplicates(df))
    }
    return report

def main():

    df = load_data("data/sales_data.csv")
    report = generate_report(df)
    
    print("Data Quality Report")
    print("-------------------")

    for key, value in report.items():
        print(f"{key}: {value}")

    os.makedirs("output", exist_ok=True)
    with open("output/data_quality_report.json", "w") as f:
        json.dump(report, f, indent=4)

if __name__ == "__main__":
    main()