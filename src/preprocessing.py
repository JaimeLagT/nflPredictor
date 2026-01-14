"""
Data Preprocessing Module

This module provides functions for cleaning and preprocessing NFL data.

Key Concepts:
- Missing values: Handle NaNs using imputation or removal
- Data types: Convert strings to numbers, dates, etc.
- Categorical variables: Encode text categories as numbers (one-hot encoding, label encoding)
- Normalization/Standardization: Scale numerical features to similar ranges
- Train/Test split: Separate data into training and testing sets

Learning Tasks:
1. Handle missing values appropriately
2. Convert data types
3. Encode categorical variables
4. Normalize/standardize features
5. Create train/test/validation splits
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, MinMaxScaler, LabelEncoder, OneHotEncoder
from pathlib import Path

# Set up paths
DATA_PROCESSED_DIR = Path("data/processed")
DATA_PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def handle_missing_values(df: pd.DataFrame, strategy: str = 'mean') -> pd.DataFrame:
    """
    Handle missing values in the DataFrame.
    
    Args:
        df: Input DataFrame
        strategy: Strategy to use ('mean', 'median', 'mode', 'drop')
        
    Returns:
        DataFrame with handled missing values
    """
    # TODO: Implement missing value handling
    # Hint: Use df.fillna() for imputation or df.dropna() for removal
    # For numerical columns: fill with mean/median
    # For categorical columns: fill with mode or 'Unknown'
    pass


def encode_categorical_variables(df: pd.DataFrame, columns: list, method: str = 'onehot') -> pd.DataFrame:
    """
    Encode categorical variables.
    
    Args:
        df: Input DataFrame
        columns: List of column names to encode
        method: Encoding method ('onehot', 'label')
        
    Returns:
        DataFrame with encoded categorical variables
    """
    # TODO: Implement categorical encoding
    # One-hot encoding: Creates binary columns for each category (use pd.get_dummies())
    # Label encoding: Maps categories to integers (use LabelEncoder)
    pass


def normalize_features(df: pd.DataFrame, columns: list, method: str = 'standard') -> pd.DataFrame:
    """
    Normalize/standardize numerical features.
    
    Args:
        df: Input DataFrame
        columns: List of column names to normalize
        method: Normalization method ('standard', 'minmax')
            - 'standard': Z-score normalization (mean=0, std=1)
            - 'minmax': Min-max scaling (range 0-1)
        
    Returns:
        DataFrame with normalized features
    """
    # TODO: Implement feature normalization
    # Hint: Use StandardScaler() or MinMaxScaler() from sklearn
    pass


def split_data(X: pd.DataFrame, y: pd.Series, test_size: float = 0.2, 
               val_size: float = 0.2, random_state: int = 42) -> tuple:
    """
    Split data into training, validation, and test sets.
    
    Args:
        X: Features DataFrame
        y: Target Series
        test_size: Proportion of data for test set
        val_size: Proportion of remaining data for validation set
        random_state: Random seed for reproducibility
        
    Returns:
        Tuple of (X_train, X_val, X_test, y_train, y_val, y_test)
    """
    # TODO: Implement train/validation/test split
    # Hint: Use train_test_split() twice
    # First split: separate test set
    # Second split: separate train and validation from remaining data
    pass


def save_processed_data(df: pd.DataFrame, filename: str) -> None:
    """
    Save processed data to the data/processed/ directory.
    
    Args:
        df: DataFrame to save
        filename: Name of the file
    """
    # TODO: Implement saving processed data
    # Hint: Use df.to_csv() with DATA_PROCESSED_DIR / filename
    pass


if __name__ == "__main__":
    print("Preprocessing module loaded.")
    print("Implement the functions above to preprocess your NFL data!")
