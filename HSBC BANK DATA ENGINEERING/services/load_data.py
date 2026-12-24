import os
from config.database import engine

def load_data(transformed_df,rejected_df):

    transformed_df.to_csv(
        "data/hsbc_cleaned_transactions.csv",
        index=False
    )

    rejected_df.to_csv(
        "data/hsbc_rejected_transactions.csv",
        index=False
    )

    with engine.begin() as connection:

        transformed_df.to_sql(
            name="cleaned_transactions",
            con=connection,
            if_exists="replace",
            index=False
        )

        rejected_df.to_sql(
            name="rejected_transactions",
            con=connection,
            if_exists="replace",
            index=False
        )

    print("data loaded successfully")