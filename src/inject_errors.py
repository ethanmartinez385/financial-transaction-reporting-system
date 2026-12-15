# This program should introduce various errors into the .csv file with a 5% error rate.
# Examples of errors include duplicate transaction IDs, missing department names, missing dates,
# negative amounts and invalid transaction statuses.

import pandas as pd
import random
from pandas.core.dtypes.missing import isna

random.seed(42) # Same rows selected against same input data

df = pd.read_csv('output.csv')

def random_number():
    """generates 30 random numbers from 500"""
    return random.sample(range(len(df)), 30)

def missing_department_names(index):
    """replaces 5 random department names with None"""
    df.loc[index[:5], "department"] = None

def missing_dates(index):
    """replaces 5 random dates with None"""
    df.loc[index[5:10], "date"] = None

def duplicate_transaction_ids(index):
    """duplicates 5 randomly selected transaction IDs"""
    for target, source in zip (index[10:15], index[15:20]):
            df.loc[target, "transaction_id"] = df.loc[source, "transaction_id"]

def negative_amounts(index):
    """replaces 5 random amounts with negatives"""
    df.loc[index[20:25], "amount"] = -abs(df.loc[index[20:25], "amount"]) # Takes the absolute value and converts to a negative

def invalid_transaction_status(index):
    """replaces 5 random transaction status with invalid"""
    df.loc[index[25:30], "status"] = "invalid"

indexes = random_number()
missing_department_names(indexes)
missing_dates(indexes)
invalid_transaction_status(indexes)
negative_amounts(indexes)
duplicate_transaction_ids(indexes)

df.to_csv('raw_transactions.csv', index=False)

