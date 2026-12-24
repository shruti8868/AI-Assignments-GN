import pandas as pd
from sqlalchemy import Float
def explore_data(df):

    print("\n first five records")
    print(df.head())

    print("\n last five records")
    print(df.tail())

    print("\n Data rows and columns")
    print(df.shape)

    print("\nColumn name")
    print(df.columns)

    print("\n data types")
    print(df.dtypes)

    print("\nMissing Value")
    print(df.isna().sum())
    
    print("\n dataset information")
    df.info()
    
    print("\n Statistical Summary")
    print(df.describe())

    print("\n Duplicate records")
    print(df.duplicated().sum())

    print("\n Unique value")
    print(df["transaction_id"].nunique())


