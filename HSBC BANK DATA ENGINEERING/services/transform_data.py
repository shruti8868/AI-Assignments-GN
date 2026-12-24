import pandas as pd

def transform_data(valid_df):

    df=valid_df.copy()

    df["transaction_amount"]=pd.to_numeric(
        df["transaction_amount"]
    )

    df["transaction_date"]=pd.to_datetime(
        df["transaction_date"].dt.date
    )

    df["account_number"]=(
        df["account_number"].astype("string")
    )

    df["transaction_month"] = df["transaction_date"].dt.month

    def category(amount):

        if amount < 5000:
            return "Low"

        elif amount <= 10000:
            return "Medium"

        else:
            return "High"

    df["transaction_category"]=(df["transaction_amount"].apply(category))

    return df