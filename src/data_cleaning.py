# data_cleaning.py
# This script loads the messy sales CSV, cleans it, and saves a cleaned version.
# Cleaning steps:
# - Standardize column names
# - Strip whitespace from product names and categories
# - Convert numeric columns to numbers and handle invalid entries
# - Remove negative prices or quantities
# - Save cleaned CSV to data/processed/

import pandas as pd

# Function 1: Load CSV file
def load_data(file_path: str):
    """
    Load CSV from the given path and return a pandas DataFrame
    """
    df = pd.read_csv(file_path)
    return df

# Function 2: Clean column names
def clean_column_names(df):
    """
    Standardize column names: lowercase, strip spaces, replace spaces with underscores
    """
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")   
    return df

# Function 3: Clean product and category text
def clean_text_columns(df):
    """
    Strip leading/trailing whitespace from product names and categories,
    and convert them to title case for consistency
    """
    df['prodname'] = df['prodname'].str.strip().str.title()
    df['category'] = df['category'].str.strip().str.title()
    return df

# Function 4: Convert numeric columns and handle missing values
def handle_numeric_values(df):
    """
    Convert price and qty to numeric, coercing errors to NaN,
    then drop rows where price or qty is missing
    """
    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    df['qty'] = pd.to_numeric(df['qty'], errors='coerce')
    df = df.dropna(subset=['price', 'qty'])
    return df

# Function 5: Remove invalid rows
def remove_invalid_rows(df):
    """
    Remove rows where price or quantity are negative
    """
    df = df[(df['price'] >= 0) & (df['qty'] >= 0)]
    return df

# Main script to run the full cleaning pipeline
if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    # Load the raw data
    df_raw = load_data(raw_path)

    # Standardize column names
    df_clean = clean_column_names(df_raw)

    # Clean text columns
    df_clean = clean_text_columns(df_clean)

    # Convert numeric columns and drop invalid/missing
    df_clean = handle_numeric_values(df_clean)

    # Remove negative values
    df_clean = remove_invalid_rows(df_clean)

    # Save cleaned CSV
    df_clean.to_csv(cleaned_path, index=False)

    # Print first few rows as a preview
    print("Cleaning complete. First few rows:")
    print(df_clean.head())
