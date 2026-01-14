"""
Feature Engineering Module

This module provides functions for creating meaningful features from NFL data.

Key Concepts:
- Feature engineering: Creating new features from existing data to improve model performance
- Domain knowledge: Using NFL expertise to create relevant features
- Feature selection: Identifying the most important features
- Multicollinearity: Avoiding highly correlated features

Learning Tasks:
1. Create team statistics features (points, yards, turnovers)
2. Calculate recent performance metrics (last N games)
3. Compute head-to-head records
4. Create home/away performance features
5. Calculate rest days before games
6. Create playoff experience features
7. Calculate strength of schedule metrics
"""

import pandas as pd
import numpy as np
from pathlib import Path

# Set up paths
DATA_FEATURES_DIR = Path("data/features")
DATA_FEATURES_DIR.mkdir(parents=True, exist_ok=True)


def calculate_team_stats(df: pd.DataFrame, team_col: str) -> pd.DataFrame:
    """
    Calculate team statistics (points scored, points allowed, yards, turnovers, etc.).
    
    Args:
        df: DataFrame with game data
        team_col: Column name containing team names
        
    Returns:
        DataFrame with team statistics added
    """
    # TODO: Calculate team statistics
    # Examples:
    # - Points scored per game average
    # - Points allowed per game average
    # - Total yards per game
    # - Turnover differential
    # - Win percentage
    pass


def calculate_recent_performance(df: pd.DataFrame, team_col: str, games: int = 5) -> pd.DataFrame:
    """
    Calculate team performance in recent N games.
    
    Args:
        df: DataFrame with game data
        team_col: Column name containing team names
        games: Number of recent games to consider
        
    Returns:
        DataFrame with recent performance metrics added
    """
    # TODO: Calculate recent performance
    # Examples:
    # - Win percentage in last N games
    # - Average points scored in last N games
    # - Average points allowed in last N games
    # Hint: Use rolling windows or groupby with tail()
    pass


def calculate_head_to_head(df: pd.DataFrame, team1_col: str, team2_col: str) -> pd.DataFrame:
    """
    Calculate head-to-head record between teams.
    
    Args:
        df: DataFrame with game data
        team1_col: Column name for first team
        team2_col: Column name for second team
        
    Returns:
        DataFrame with head-to-head features added
    """
    # TODO: Calculate head-to-head records
    # Examples:
    # - Win percentage against opponent
    # - Average point differential against opponent
    # Hint: Filter data for games between the two teams
    pass


def calculate_home_away_performance(df: pd.DataFrame, team_col: str, home_col: str) -> pd.DataFrame:
    """
    Calculate team performance at home vs away.
    
    Args:
        df: DataFrame with game data
        team_col: Column name containing team names
        home_col: Column indicating if team is home (boolean or string)
        
    Returns:
        DataFrame with home/away performance features added
    """
    # TODO: Calculate home/away performance
    # Examples:
    # - Home win percentage
    # - Away win percentage
    # - Home points per game
    # - Away points per game
    pass


def calculate_rest_days(df: pd.DataFrame, date_col: str, team_col: str) -> pd.DataFrame:
    """
    Calculate rest days before each game.
    
    Args:
        df: DataFrame with game data
        date_col: Column name with game dates
        team_col: Column name containing team names
        
    Returns:
        DataFrame with rest days feature added
    """
    # TODO: Calculate rest days
    # Hint: Use pd.to_datetime() to convert dates, then calculate difference
    # between consecutive games for each team
    pass


def calculate_playoff_experience(df: pd.DataFrame, team_col: str, year_col: str) -> pd.DataFrame:
    """
    Calculate team's historical playoff experience.
    
    Args:
        df: DataFrame with playoff game data
        team_col: Column name containing team names
        year_col: Column name with season year
        
    Returns:
        DataFrame with playoff experience features added
    """
    # TODO: Calculate playoff experience
    # Examples:
    # - Number of playoff games played in last 5 years
    # - Number of Super Bowl appearances
    # - Playoff win percentage
    pass


def calculate_strength_of_schedule(df: pd.DataFrame, team_col: str, opponent_col: str) -> pd.DataFrame:
    """
    Calculate strength of schedule metrics.
    
    Args:
        df: DataFrame with game data
        team_col: Column name containing team names
        opponent_col: Column name containing opponent names
        
    Returns:
        DataFrame with strength of schedule features added
    """
    # TODO: Calculate strength of schedule
    # Examples:
    # - Average opponent win percentage
    # - Average opponent points scored
    # Hint: Calculate opponent statistics, then average for each team
    pass


def select_features(df: pd.DataFrame, target_col: str, method: str = 'correlation') -> list:
    """
    Select the most important features.
    
    Args:
        df: DataFrame with all features
        target_col: Name of the target column
        method: Feature selection method ('correlation', 'importance')
        
    Returns:
        List of selected feature names
    """
    # TODO: Implement feature selection
    # Methods:
    # - Correlation: Select features highly correlated with target
    # - Importance: Use model feature importance (Random Forest)
    # Hint: Use df.corr() for correlation, or train a model for importance
    pass


def save_features(df: pd.DataFrame, filename: str) -> None:
    """
    Save engineered features to the data/features/ directory.
    
    Args:
        df: DataFrame with features
        filename: Name of the file
    """
    # TODO: Implement saving features
    # Hint: Use df.to_csv() with DATA_FEATURES_DIR / filename
    pass


if __name__ == "__main__":
    print("Feature engineering module loaded.")
    print("Implement the functions above to create meaningful features!")
