# This program should introduce various errors into the .csv file with a 5% error rate.
# Examples of errors include duplicate transaction IDs, missing department names, missing dates,
# negative amounts and invalid transaction statuses.

import pandas as pd
import random
from pandas.core.dtypes.missing import isna

random.seed(42) # Same rows selected against same input data

df = pd.read_csv('output.csv')

def missing_department_names():
    """replaces 5 random department names with None"""
    indexes = random.sample(range(len(df)), 5)  # Selecting a random sample of 5 from 500
    df.loc[indexes, "department"] = None

def missing_dates():
    """replaces 5 random dates with None"""
    indexes = random.sample(range(len(df)), 5)
    df.loc[indexes, "date"] = None

def duplicate_transaction_ids():
    """duplicates 5 randomly selected transaction IDs"""
    selected_indexes = random.sample(range(len(df)), 10)
    indexes = selected_indexes[:5]
    indexes_second_set = selected_indexes[5:]

    for target, source in zip (indexes, indexes_second_set):
            df.loc[target, "transaction_id"] = df.loc[source, "transaction_id"]

def negative_amounts():
    """replaces 5 random amounts with negatives"""
    indexes = random.sample(range(len(df)), 5)
    df.loc[indexes, "amount"] = -abs(df.loc[indexes, "amount"]) # Takes the absolute value and converts to a negative

def invalid_transaction_status():
    """replaces 5 random transaction status with invalid"""
    indexes = random.sample(range(len(df)), 5)
    df.loc[indexes, "status"] = "invalid"

def error_injection_summary():
    total_transactions_sum = len(df)
    missing_department_names_sum = df["department"].isna().sum()
    missing_dates_sum = df["date"].isna().sum()
    duplicate_transaction_ids_sum = df["transaction_id"].duplicated().sum()
    negative_amounts_sum = (df["amount"] < 0).sum()
    invalid_transaction_status_sum = (df["transaction_status"] == "invalid").sum()

    print(f"----------Error Injection Summary----------\n"
          f"Total transactions: {total_transactions_sum}\n"
          f"Missing departments: {missing_department_names_sum}\n"
          f"Missing dates: {missing_dates_sum}\n"
          f"Duplicate IDs (excess): {duplicate_transaction_ids_sum}\n"
          f"Negative amounts: {negative_amounts_sum}\n"
          f"Invalid statuses: {invalid_transaction_status_sum}")

missing_department_names()
missing_dates()
invalid_transaction_status()
negative_amounts()
duplicate_transaction_ids()

df.to_csv('raw_transactions.csv', index=False)

