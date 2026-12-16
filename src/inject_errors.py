# This program should introduce various errors into the .csv file with a 5% error rate.
# Examples of errors include duplicate transaction IDs, missing department names, missing dates,
# negative amounts and invalid transaction statuses.

import pandas as pd
import random


def random_number(dataframe):
    """generates 30 random numbers from 500"""
    return random.sample(range(len(dataframe)), 30)

def missing_department_names(index,df):
    """replaces 5 random department names with None"""
    df.loc[index[:5], "department"] = None

def missing_dates(index,df):
    """replaces 5 random dates with None"""
    df.loc[index[5:10], "date"] = None

def duplicate_transaction_ids(index,df):
    """duplicates 5 randomly selected transaction IDs"""
    for target, source in zip (index[10:15], index[15:20]):
            df.loc[target, "transaction_id"] = df.loc[source, "transaction_id"]

def negative_amounts(index,df):
    """replaces 5 random amounts with negatives"""
    df.loc[index[20:25], "amount"] = -abs(df.loc[index[20:25], "amount"]) # Takes the absolute value and converts to a negative

def invalid_transaction_status(index,df):
    """replaces 5 random transaction status with invalid"""
    df.loc[index[25:30], "status"] = "invalid"

def main(seed=None):
    df = pd.read_csv('output.csv')

    if seed is not None:
        random.seed(seed)

    indexes = random_number(df)
    missing_department_names(indexes,df)
    missing_dates(indexes,df)
    invalid_transaction_status(indexes,df)
    negative_amounts(indexes,df)
    duplicate_transaction_ids(indexes,df)

    df.to_csv('raw_transactions.csv', index=False)

# Testing mode (same indexes):
if __name__ == "__main__":
    main(seed=42)

# Randomized mode:
# if __name__ == "__main__":
#     main()

