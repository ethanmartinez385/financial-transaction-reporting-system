from validate_data import load_data, get_validation_rules

def separate_transactions(df):
    _, _, invalid_mask = get_validation_rules(df)

    clean_df = df[~invalid_mask].copy()
    rejected_df = df[invalid_mask].copy()

    return clean_df, rejected_df
def reconcile_transactions(df, clean_df, rejected_df):
    clean_indexes = set(clean_df.index)
    rejected_indexes = set(rejected_df.index)
    combined_indexes = clean_df.index.append(rejected_df.index)

    overlap = clean_indexes & rejected_indexes
    integrity = combined_indexes.sort_values().equals(df.index.sort_values())
    transaction_count = len(df)

    return (
        integrity
        and len(overlap) == 0
        and transaction_count == len(clean_df) + len(rejected_df)
    )

def export_transactions(clean_df, rejected_df):

    rejected_df.to_csv("rejected_transactions.csv", index=True, index_label="row_index")
    clean_df.to_csv("clean_transactions.csv", index=True, index_label="row_index")

def main():
    df = load_data("raw_transactions.csv")

    clean_df, rejected_df = separate_transactions(df)

    print(f"Original transactions: {len(df)}")
    print(f"Clean transactions: {len(clean_df)}")
    print(f"Rejected transactions: {len(rejected_df)}")

    if reconcile_transactions(df, clean_df, rejected_df):
        print("Reconciliation successful")
        export_transactions(clean_df, rejected_df)
    else:
        print("Reconciliation failed")

if __name__ == "__main__":
    main()