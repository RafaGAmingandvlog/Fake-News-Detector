# Modules
import pandas as pd

def load_data(path):
    """
    Load The Dataset from the CSV file
    """
    df = pd.read_csv(path)
    return df

def validate_data(df):
    """
    Validate the Dataset Structure
    """
    required_columns = ["text", "label"]

    for col in required_columns:
        if col not in df.columns:
            raise ValueError(f"kolom {col} tidak ditemukan.")
        
    # Check the missing Value
    if df.isnull().sum().sum() > 0:
        print("Warning: Missing Value Detected")

    return True