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

def data_validation_summary():
    valid_statuses = ["Paid", "Pending", "Failed"]
    invalid_mask = (
            df["department"].isna()
            | df["date"].isna()
            | df["transaction_id"].duplicated(keep=False)
            | (df["amount"] < 0)
            | ~df["status"].isin(valid_statuses)
    )

    total_transactions_sum = len(df)
    missing_department_names_sum = df["department"].isna().sum()
    missing_dates_sum = df["date"].isna().sum()
    duplicate_transaction_ids_sum = df["transaction_id"].duplicated(keep=False).sum()
    negative_amounts_sum = (df["amount"] < 0).sum()
    invalid_transaction_status_sum = (~df["status"].isin(valid_statuses)).sum()


    both_duplicate_error_findings_sum = ((
            (df["department"].isna().sum()) +
            (df["date"].isna().sum()) +
            (df["transaction_id"].duplicated(keep=False).sum())) +
            ((df["amount"] < 0).sum()) +
            (~df["status"].isin(valid_statuses)).sum())

    current_report_entries_sum = ((
            (df["department"].isna().sum()) +
            (df["date"].isna().sum()) +
            (df["transaction_id"].duplicated().sum())) +
            ((df["amount"] < 0).sum()) +
            (~df["status"].isin(valid_statuses)).sum())

    percentage_passing = (
        (~invalid_mask).sum() / len(df)
    ) * 100

    print(f"----------Error Injection Summary----------\n"
          f"Total transactions: {total_transactions_sum}\n"
          f"Unique row errors flagged: {len(df.index[invalid_mask])}\n"
          f"Error findings when flagging both duplicates: {both_duplicate_error_findings_sum}\n"
          f"Current report entries (unique): {current_report_entries_sum}\n"
          f"Percentage of records passing validation: {percentage_passing:.2f}%\n"
          f"Records involved in duplicate IDs: {duplicate_transaction_ids_sum}\n"
          f"Missing departments: {missing_department_names_sum}\n"
          f"Missing dates: {missing_dates_sum}\n"
          f"Negative amounts: {negative_amounts_sum}\n"
          f"Invalid statuses: {invalid_transaction_status_sum}\n")

def validation_report():
    valid_statuses = ["Paid", "Pending", "Failed"]
    id_list = []

    # Checking for missing values in department column
    if len(df.index[df["department"].isna()]) == 0:
        print("No department errors found")
    else:
        department_errors_list = df.index[df["department"].isna()]
        for x in department_errors_list:
            id_list.append([x,df.loc[
                x,
                "transaction_id"],
                "department",
                df.loc[x, "department"],
                "Missing department"])

    # Checking for missing dates in date column
    if len(df.index[df["date"].isna()]) == 0:
        print("No date errors found")
    else:
        date_errors_list = df.index[df["date"].isna()]
        for x in date_errors_list:
            id_list.append([x,df.loc[
                x,
                "transaction_id"],
                "date",
                df.loc[x, "date"],
                "Missing date"])

    # Checking for negative amounts in amount column
    if (len(df.index[df["amount"] < 0])) == 0:
        print("No amount errors found")
    else:
        amount_errors_list = df.index[df["amount"] < 0]
        for x in amount_errors_list:
            id_list.append([x,df.loc[
                x,
                "transaction_id"],
                "amount",
                df.loc[x, "amount"],
                "Negative amount"])

    # Checking for invalid status in status column
    if len(df[~df["status"].isin(valid_statuses)].index) == 0:
        print("No status errors found")
    else:
        status_errors_list = df[~df["status"].isin(valid_statuses)].index
        for x in status_errors_list:
            id_list.append([x,df.loc[
                x,
                "transaction_id"],
                "status",
                df.loc[x, "status"],
                "Invalid status"])

    # Checking for duplicate IDs
    if len(df.index[df["transaction_id"].duplicated()]) == 0:
        print("No duplicate transactions found")
    else:
        duplicate_errors_list = df.index[df["transaction_id"].duplicated(keep=False)]
        for x in duplicate_errors_list:
            id_list.append([
                x,
                df.loc[x, "transaction_id"],
                "transaction_id",
                df.loc[x, "transaction_id"],
                f"Duplicate transaction"])

    print(tabulate(id_list, headers=["Row index","Transaction ID", "Field", "Value", "Error"]), "\n")

    if not len(df.index[df["transaction_id"].duplicated()]) == 0:
        duplicate_transactions = df[df.duplicated(["transaction_id"], keep=False)
        ].sort_values(by="transaction_id" , kind="stable")

    duplicate_transactions.to_csv(
        "duplicate_transactions.csv",
        index=True,
        index_label="row_index"
    )

    report_df = pd.DataFrame(
        id_list,
        columns=["Row index", "Transaction ID", "Field", "Value", "Error"]
    )



    report_df.to_csv('validation_report.csv', index=False)

data_validation_summary()
validation_report()

