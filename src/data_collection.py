"""
Data Collection Module

This module provides functions and templates for collecting NFL data from various sources.

Key Concepts:
- APIs: Application Programming Interfaces allow programs to request data from servers
- Data formats: CSV, JSON, Excel are common formats for storing data
- Data storage: Save raw data in data/raw/ directory for reproducibility

Learning Tasks:
1. Research NFL data sources (nflfastR, Kaggle, Pro Football Reference)
2. Write functions to download/load data
3. Save raw data in data/raw/ directory
4. Document data sources and collection dates
"""

import pandas as pd
import os
from pathlib import Path

# Set up paths
DATA_RAW_DIR = Path("data/raw")
DATA_RAW_DIR.mkdir(parents=True, exist_ok=True)


def load_data_from_csv(file_path: str) -> pd.DataFrame:
    """
    Load data from a CSV file.
    
    Args:
        file_path: Path to the CSV file
        
    Returns:
        DataFrame containing the data
    """
    # TODO: Implement CSV loading
    # Hint: Use pd.read_csv()
    pass


def load_data_from_json(file_path: str) -> pd.DataFrame:
    """
    Load data from a JSON file.
    
    Args:
        file_path: Path to the JSON file
        
    Returns:
        DataFrame containing the data
    """
    # TODO: Implement JSON loading
    # Hint: Use pd.read_json() or json.load() then pd.DataFrame()
    pass


def save_raw_data(df: pd.DataFrame, filename: str) -> None:
    """
    Save raw data to the data/raw/ directory.
    
    Args:
        df: DataFrame to save
        filename: Name of the file (include extension, e.g., 'playoffs_2023.csv')
    """
    # TODO: Implement saving data
    # Hint: Use df.to_csv() with DATA_RAW_DIR / filename
    pass


def download_nfl_data(source: str, years: list) -> None:
    """
    Download NFL data from a specified source.
    
    This is a template function - you'll need to implement based on your data source.
    
    Args:
        source: Data source name ('kaggle', 'nflfastr', 'pro_football_ref')
        years: List of years to download data for
    """
    # TODO: Implement data downloading based on your chosen source
    # 
    # Example approaches:
    # - Kaggle: Use kaggle API (pip install kaggle) or download manually
    # - nflfastR: Use Python wrapper or download R package data
    # - Pro Football Reference: Web scraping with requests + BeautifulSoup
    # - API: Use requests library to call NFL API endpoints
    pass


if __name__ == "__main__":
    # Example usage:
    # Download data for years 2010-2024
    # download_nfl_data(source='kaggle', years=list(range(2010, 2025)))
    
    print("Data collection module loaded.")
    print("Implement the functions above to collect your NFL data!")
