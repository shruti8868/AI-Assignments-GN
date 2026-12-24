import pandas as pd
import numpy as np

def validate_data(df):
    df=df.copy()
    df["rejection_reason"]=""

    def reject(condition,reason):
        df.loc[condition,"rejection_reason"]+= reason + ";"
        
    reject(df["transaction_id"].isna()|
               (df["transaction_id"].astype(str).str.strip().eq("")) |

               df["transaction_id"].duplicated(keep=False),
               "invalid or duplicate transaction id"
               )


    reject(
            df["customer_name"].isna() |
            df["customer_name"].astype(str).str.strip().eq(""),
            "missing customer name")


    reject(df["customer_id"].isna() |
               df["customer_id"].astype(str).str.strip().eq(""),
               "missing customer id")

    
    reject(
        ~df["account_number"].astype("str").str.fullmatch(r"[0-9]{12}").fillna(False),
        "invalid account number"
    )


    reject(
        df["branch_name"].isna() | 
        df["branch_name"].astype(str).str.strip().eq(""),
        "missing branch name"
    )


    reject(
        ~df["account_type"].isin(["savings","current"]),
        "invalid account type"
    )

    reject(
        ~df["transaction_type"].isin(["credit","debit"]),
        "invalid transaction type"
    ) 


    amount=pd.to_numeric(df["transaction_amount"],errors="coerce")

    reject(
        amount.isna()|(amount<=0),
        "invalid transaction amount"
    )

    dates=pd.to_datetime(
        df["transaction_date"],errors="coerce"
    )

    reject(
        dates.isna(),
        "invalid transaction date"
    )

    reject(
        ~df["transaction_channel"].isin(
            ["atm","upi","online","branch"]
        ),"invalid transaction channel"
    )

    reject(
    ~df["transaction_status"].isin(
        ["success","failed","pending"]
    ),"invalid transaction status"
    )

    valid_df = df[df["rejection_reason"]==""].copy()
    rejected_df = df[df["rejection_reason"]!=""].copy()

    return valid_df, rejected_df




    
       