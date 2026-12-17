# This program should validate errors and print which transactions contain those errors and why. The program
# should generate a report with the information described above.

import pandas as pd
from tabulate import tabulate
import sys

def load_data(filepath):
    try:
        df = pd.read_csv(filepath)

    except pd.errors.EmptyDataError:
        sys.exit("The CSV file is empty")

    except FileNotFoundError:
        sys.exit("Error: Transaction file not found")

    # Columns
    expected = ["transaction_id", "date", "department", "vendor", "category", "amount", "status"]
    missing = set(expected) - set(df.columns)

    if missing:
        sys.exit(f"Error: Missing required columns: {missing}")

    if df.empty:
        sys.exit("Error: No transactions found")
    return df

def get_validation_rules(df):
    valid_statuses = ["Paid", "Pending", "Failed"]

    valid_departments = [
        "Information Technology",
        "Finance",
        "Human Resources",
        "Operations",
        "Procurement",
        "Administration",
    ]

    valid_categories = [
        "Software",
        "Hardware",
        "Office Supplies",
        "Travel",
        "Contract Services",
        "Maintenance",
        "Training",
    ]

    converted_dates = pd.to_datetime(
        df["date"],
        format="%Y-%m-%d",
        errors="coerce"
    )

    converted_amounts = pd.to_numeric(
        df["amount"],
        errors="coerce"
    )

    valid_format_mask = (df["transaction_id"].str.fullmatch(r"TX-[0-9]{4}", na=False))

    validation_rules = {
        "Missing department": {
            "field": "department",
            "mask": df["department"].isna(),
        },
        "Invalid department": {
            "field": "department",
            "mask": df["department"].notna() & ~df["department"].isin(valid_departments),
        },
        "Missing category": {
            "field": "category",
            "mask": df["category"].isna(),
        },
        "Invalid category": {
            "field": "category",
            "mask": df["category"].notna() & ~df["category"].isin(valid_categories),
        },
        "Missing date": {
            "field": "date",
            "mask": df["date"].isna(),
        },
        "Duplicate transaction ID": {
            "field": "transaction_id",
            "mask": df["transaction_id"].duplicated(keep=False),
        },
        "Negative amount": {
            "field": "amount",
            "mask": converted_amounts < 0,
        },
        "Invalid status": {
            "field": "status",
            "mask": ~df["status"].isin(valid_statuses),
        },
        "Malformed date": {
            "field": "date",
            "mask": df["date"].notna() & converted_dates.isna(),
        },
        "Nonnumeric amount": {
            "field": "amount",
            "mask": df["amount"].notna() & converted_amounts.isna(),
        },
        "Missing amount": {
            "field": "amount",
            "mask": df["amount"].isna(),
        },
        "Invalid transaction ID": {
            "field": "transaction_id",
            "mask": df["transaction_id"].notna() & ~valid_format_mask,
        },
        "Missing ID": {
            "field": "transaction_id",
            "mask": df["transaction_id"].isna(),
        },
    }

    invalid_mask = pd.Series(False, index=df.index)

    for error, rule in validation_rules.items():
        mask = rule["mask"]
        invalid_mask |= mask

    return validation_rules, valid_statuses, invalid_mask

def data_validation_summary(df):
    validation_rules, valid_statuses, invalid_mask = get_validation_rules(df)

    error_counts = {}

    total_errors = 0

    for error, rule in validation_rules.items():
        mask = rule["mask"]
        count = int(mask.sum())

        total_errors += count
        error_counts[error] = count


    total_transactions_sum = len(df)

    print(f"----------Validation Summary----------\n"
          f"\nTotal transactions: {total_transactions_sum}\n"
          f"Total errors: {total_errors}\n"
          f"Invalid transactions: {invalid_mask.sum()}\n"
          f"Valid transactions: {(~invalid_mask).sum()}\n"
          f"Percentage of records passing validation: {((~invalid_mask).sum() / len(df)) * 100:.2f}%\n"
          f"\n----------Error Breakdown----------\n")
    for error, count in error_counts.items():
        print(f"{error}: {count}")
    print("\n")

def validation_report(df):
    validation_rules, valid_statuses, invalid_mask = get_validation_rules(df)
    id_list = []

    for error, rule in validation_rules.items():
        field = rule["field"]
        mask = rule["mask"]

        for x in df.index[mask]:
            id_list.append([
                x,
                df.loc[x, "transaction_id"],
                field,
                df.loc[x, field],
                error]
            )

    if not id_list:
        print("No errors found")

    print(tabulate(id_list, headers=["Row index","Transaction ID", "Field", "Value", "Error"]), "\n")

    duplicate_mask = validation_rules["Duplicate transaction ID"]["mask"]
    df.loc[duplicate_mask].sort_values(by="transaction_id", kind="stable").to_csv('duplicate_transactions.csv',
                                                                                  index=True, index_label="row_index")

    pd.DataFrame(
        id_list,
        columns=["Row index", "Transaction ID", "Field", "Value", "Error"]
    ).to_csv('validation_report.csv', index=False)

def main():
    df = load_data('raw_transactions.csv')

    data_validation_summary(df)
    validation_report(df)

if __name__ == "__main__":
    main()