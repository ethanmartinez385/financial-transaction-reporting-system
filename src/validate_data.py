# This program should validate errors and print which transactions contain those errors and why. The program
# should generate a report with the information described above.

import pandas as pd
from tabulate import tabulate
import sys

# Columns
expected = ["transaction_id", "date", "department", "vendor", "category", "amount", "status"]

try:
    df = pd.read_csv('raw_transactions.csv')

except pd.errors.EmptyDataError:
    sys.exit("The CSV file is empty")

except FileNotFoundError:
    sys.exit("Error: Transaction file not found")

missing = set(expected) - set(df.columns)

if missing:
    sys.exit(f"Error: Missing required columns: {missing}")

if df.empty:
    sys.exit("Error: No transactions found")

def get_validation_rules(df):
    valid_statuses = ["Paid", "Pending", "Failed"]

    validation_rules = {
        "Missing department": {
            "field": "department",
            "mask": df["department"].isna(),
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
            "mask": df["amount"] < 0,
        },
        "Invalid status": {
            "field": "status",
            "mask": ~df["status"].isin(valid_statuses),
        },
    }

    invalid_mask = (
                df["department"].isna()
                | df["date"].isna()
                | df["transaction_id"].duplicated(keep=False)
                | (df["amount"] < 0)
                | ~df["status"].isin(valid_statuses)
    )

    return validation_rules, valid_statuses, invalid_mask

def data_validation_summary():
    validation_rules, valid_statuses, invalid_mask = get_validation_rules(df)

    total_errors = 0

    for error, rule in validation_rules.items():
        mask = rule["mask"]
        total_errors += mask.sum()

    total_transactions_sum = len(df)

    print(f"----------Error Injection Summary----------\n"
          f"Total transactions: {total_transactions_sum}\n"
          f"Total errors: {total_errors}\n"
          f"Unique errors flagged: {len(df.index[invalid_mask])}\n"
          f"Percentage of records passing validation: {((~invalid_mask).sum() / len(df)) * 100:.2f}%\n"
          f"Records involved in duplicate IDs: {validation_rules["Duplicate transaction ID"]["mask"].sum()}\n"
          f"Missing departments: {validation_rules["Missing department"]["mask"].sum()}\n"
          f"Missing dates: {validation_rules["Missing date"]["mask"].sum()}\n"
          f"Negative amounts: {validation_rules["Negative amount"]["mask"].sum()}\n"
          f"Invalid statuses: {validation_rules["Invalid status"]["mask"].sum()}\n")

def validation_report():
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

data_validation_summary()
validation_report()
