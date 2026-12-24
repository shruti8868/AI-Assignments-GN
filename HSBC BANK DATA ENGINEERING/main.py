from services.extract_data import extract_data
from services.explore_data import explore_data
from services.clean_data import clean_data
from services.validate_data import validate_data
from services.transform_data import transform_data
from services.load_data import load_data

df=extract_data("data/hsbc_raw_transactions.csv")
explore_data(df)
cleaned_data=clean_data(df)
print(cleaned_data)
valid_df,rejected_df=validate_data(cleaned_data)
print("valid records:")
print(valid_df)
print("rejected_records:")
print(rejected_df)
transformed_df=transform_data(valid_df)
print(transformed_df)
load_data(transformed_df,rejected_df)