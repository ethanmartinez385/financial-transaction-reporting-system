# This program should validate errors and print which transactions contain those errors and why. The program
# should generate a report with the information described above.
#Read raw_transactions.csv independently
#[ ] Identify transactions with missing departments
#[ ] Identify transactions with missing dates
#[ ] Identify all records with duplicate transaction IDs
#[ ] Identify negative transaction amounts
#[ ] Validate statuses against approved values
#[ ] Detect incorrectly formatted dates
#[ ] Detect non-numeric transaction amounts
#[ ] Identify unique transactions with one or more errors
#[ ] Export a detailed validation report

import pandas as pd
from pandas.core.dtypes.missing import isna

df = pd.read_csv('raw_transactions.csv')

def error_injection_summary():
    total_transactions_sum = len(df)
    missing_department_names_sum = df["department"].isna().sum()
    missing_dates_sum = df["date"].isna().sum()
    duplicate_transaction_ids_sum = df["transaction_id"].duplicated().sum()
    negative_amounts_sum = (df["amount"] < 0).sum()
    invalid_transaction_status_sum = (df["status"] == "invalid").sum()

    print(f"----------Error Injection Summary----------\n"
          f"Total transactions: {total_transactions_sum}\n"
          f"Missing departments: {missing_department_names_sum}\n"
          f"Missing dates: {missing_dates_sum}\n"
          f"Duplicate IDs (excess): {duplicate_transaction_ids_sum}\n"
          f"Negative amounts: {negative_amounts_sum}\n"
          f"Invalid statuses: {invalid_transaction_status_sum}")

error_injection_summary()