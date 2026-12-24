import pandas as pd
from sqlalchemy import String, Integer, Float
import numpy as np

def clean_data(df):
    df=df.copy()

    df=df.dropna(how="all")
    
    df.columns=df.columns.str.strip().str.lower()
    #remove spaces from trainee id
    df["transaction_id"]=df["transaction_id"].str.strip().str.upper()
    df["customer_id"]=df["customer_id"].str.strip().str.upper()
    df["customer_name"]=df["customer_name"].str.strip().str.title()
    df["branch_name"]=df["branch_name"].str.strip().str.lower()
    df["account_type"]=df["account_type"].str.strip().str.lower()
    df["transaction_type"]=df["transaction_type"].str.strip().str.lower()
    df["transaction_amount"]=pd.to_numeric(
        df["transaction_amount"].astype(str).str.replace(",","",regex=False),
        errors="coerce"
    )
    df["transaction_date"]=pd.to_datetime(df["transaction_date"],format="mixed",errors="coerce")
    df["transaction_channel"]=df["transaction_channel"].str.strip().str.lower()
    df["transaction_status"]=df["transaction_status"].str.strip().str.lower()
    df["account_number"]=(df["account_number"].astype(str).str.strip().replace(['nan', 'None', ''],pd.NA))
    

    duplicate_count=df.duplicated().sum()
    df=df.drop_duplicates()


    df.replace(
        ["N/A","NA","n/a","na","Null","null","missing","none","None",""],
        np.nan,
        inplace=True
    )

    invalid_amount=df[
        pd.to_numeric(df["transaction_amount"],errors="coerce").isna()
        |(pd.to_numeric(df["transaction_amount"],errors="coerce")<=0)]

    invalid_account=df[
        pd.to_numeric(df["account_number"],errors="coerce").isna()
        |(df["account_number"].astype(str).str.strip().str.len!=12)
    ]

    print(invalid_amount)
    #print(invalid_account)

    df=df.reset_index(drop=True)

    return df




