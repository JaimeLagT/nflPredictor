"""
Evaluation Module

This module provides functions for evaluating model performance and making predictions.

Key Concepts:
- Classification metrics: Accuracy, Precision, Recall, F1-score, ROC-AUC, Confusion Matrix
- Regression metrics: MAE, RMSE, R² score
- Model interpretation: Understanding what features drive predictions
- Feature importance: Identifying which features matter most

Learning Tasks:
1. Calculate classification metrics
2. Calculate regression metrics
3. Visualize results (confusion matrices, prediction plots)
4. Analyze feature importance
5. Make predictions for 2026 playoff games
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score, 
    roc_auc_score, confusion_matrix, classification_report,
    mean_absolute_error, mean_squared_error, r2_score
)
from pathlib import Path

# Set up paths
RESULTS_DIR = Path("results")
RESULTS_DIR.mkdir(parents=True, exist_ok=True)


def evaluate_classification(y_true: np.ndarray, y_pred: np.ndarray, 
                            y_proba: np.ndarray = None) -> dict:
    """
    Evaluate classification model performance.
    
    Args:
        y_true: True labels
        y_pred: Predicted labels
        y_proba: Predicted probabilities (optional, for ROC-AUC)
        
    Returns:
        Dictionary of metrics
    """
    # TODO: Calculate classification metrics
    # Metrics to calculate:
    # - Accuracy
    # - Precision
    # - Recall
    # - F1-score
    # - ROC-AUC (if y_proba provided)
    # 
    # Hint: Use sklearn.metrics functions
    pass


def evaluate_regression(y_true: np.ndarray, y_pred: np.ndarray) -> dict:
    """
    Evaluate regression model performance.
    
    Args:
        y_true: True values
        y_pred: Predicted values
        
    Returns:
        Dictionary of metrics (MAE, RMSE, R²)
    """
    # TODO: Calculate regression metrics
    # Metrics to calculate:
    # - MAE (Mean Absolute Error)
    # - RMSE (Root Mean Squared Error) - use np.sqrt(mean_squared_error())
    # - R² score
    pass


def plot_confusion_matrix(y_true: np.ndarray, y_pred: np.ndarray, 
                          save_path: str = None) -> None:
    """
    Plot and optionally save a confusion matrix.
    
    Args:
        y_true: True labels
        y_pred: Predicted labels
        save_path: Path to save the plot (optional)
    """
    # TODO: Create confusion matrix visualization
    # Hint: Use confusion_matrix() and sns.heatmap()
    pass


def plot_predictions(y_true: np.ndarray, y_pred: np.ndarray, 
                     save_path: str = None) -> None:
    """
    Plot predicted vs actual values for regression.
    
    Args:
        y_true: True values
        y_pred: Predicted values
        save_path: Path to save the plot (optional)
    """
    # TODO: Create prediction plot
    # Hint: Use plt.scatter() for predicted vs actual, add diagonal line
    pass


def plot_feature_importance(model: object, feature_names: list, 
                            top_n: int = 20, save_path: str = None) -> None:
    """
    Plot feature importance from a trained model.
    
    Args:
        model: Trained model (Random Forest, Gradient Boosting, etc.)
        feature_names: List of feature names
        top_n: Number of top features to display
        save_path: Path to save the plot (optional)
    """
    # TODO: Create feature importance plot
    # Hint: Use model.feature_importances_ and create a bar plot
    # with sns.barplot() or plt.barh()
    pass


def generate_predictions(model: object, X: pd.DataFrame, 
                        team_names: list = None) -> pd.DataFrame:
    """
    Generate predictions and create a results DataFrame.
    
    Args:
        model: Trained model
        X: Features for prediction
        team_names: Optional list of team names for results
        
    Returns:
        DataFrame with predictions
    """
    # TODO: Generate predictions
    # Create a DataFrame with:
    # - Team names (if provided)
    # - Predictions
    # - Probabilities (for classification)
    pass


def create_playoff_bracket_predictions(predictions_df: pd.DataFrame, 
                                      bracket_structure: dict) -> pd.DataFrame:
    """
    Create predictions for a complete playoff bracket.
    
    Args:
        predictions_df: DataFrame with game predictions
        bracket_structure: Dictionary defining bracket structure
        
    Returns:
        DataFrame with full bracket predictions
    """
    # TODO: Create playoff bracket predictions
    # This function should:
    # 1. Take predictions for each round
    # 2. Advance winners based on predictions
    # 3. Generate predictions for subsequent rounds
    # 4. Create a final bracket with all predictions
    pass


def save_results(results: dict, filename: str) -> None:
    """
    Save evaluation results to a file.
    
    Args:
        results: Dictionary of results/metrics
        filename: Name of the file
    """
    # TODO: Save results
    # Hint: Use pd.DataFrame(results).to_csv() or json.dump()
    pass


if __name__ == "__main__":
    print("Evaluation module loaded.")
    print("Implement the functions above to evaluate your models and make predictions!")
