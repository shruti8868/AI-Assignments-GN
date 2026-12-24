import pandas as pd
def extract_data(file_path):
    df = pd.read_csv(file_path, dtype={"account_number": "string"})
    return df

