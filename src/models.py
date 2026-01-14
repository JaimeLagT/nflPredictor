"""
Models Module

This module provides functions for training and managing ML models.

Key Concepts:
- Classification: Predicting categories (win/loss)
- Regression: Predicting continuous values (scores)
- Cross-validation: Evaluating model performance on different data splits
- Hyperparameter tuning: Finding optimal model parameters
- Ensemble methods: Combining multiple models for better performance

Learning Tasks:
1. Train classification models (Logistic Regression, Random Forest, Gradient Boosting)
2. Train regression models (Linear Regression, Random Forest, Gradient Boosting)
3. Use cross-validation for model evaluation
4. Tune hyperparameters using GridSearchCV or RandomSearchCV
5. Compare model performance
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import cross_val_score, GridSearchCV, RandomizedSearchCV
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor, GradientBoostingClassifier, GradientBoostingRegressor
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, mean_absolute_error, mean_squared_error, r2_score
import pickle
from pathlib import Path

# Set up paths
MODELS_DIR = Path("models")
MODELS_DIR.mkdir(parents=True, exist_ok=True)


def train_classification_model(X_train: pd.DataFrame, y_train: pd.Series, 
                                model_type: str = 'logistic') -> object:
    """
    Train a classification model for win/loss prediction.
    
    Args:
        X_train: Training features
        y_train: Training targets (0=loss, 1=win)
        model_type: Type of model ('logistic', 'random_forest', 'gradient_boosting')
        
    Returns:
        Trained model
    """
    # TODO: Implement model training
    # 
    # Examples:
    # if model_type == 'logistic':
    #     model = LogisticRegression()
    # elif model_type == 'random_forest':
    #     model = RandomForestClassifier()
    # elif model_type == 'gradient_boosting':
    #     model = GradientBoostingClassifier()
    # 
    # model.fit(X_train, y_train)
    # return model
    pass


def train_regression_model(X_train: pd.DataFrame, y_train: pd.Series,
                           model_type: str = 'linear') -> object:
    """
    Train a regression model for score prediction.
    
    Args:
        X_train: Training features
        y_train: Training targets (scores)
        model_type: Type of model ('linear', 'random_forest', 'gradient_boosting')
        
    Returns:
        Trained model
    """
    # TODO: Implement regression model training
    # Similar structure to classification but using regressors
    pass


def cross_validate_model(model: object, X: pd.DataFrame, y: pd.Series, 
                         cv: int = 5, scoring: str = 'accuracy') -> np.ndarray:
    """
    Perform cross-validation on a model.
    
    Args:
        model: Model to evaluate
        X: Features
        y: Targets
        cv: Number of cross-validation folds
        scoring: Scoring metric ('accuracy', 'f1', 'roc_auc', 'neg_mean_squared_error')
        
    Returns:
        Array of cross-validation scores
    """
    # TODO: Implement cross-validation
    # Hint: Use cross_val_score() from sklearn
    pass


def tune_hyperparameters(model: object, param_grid: dict, X_train: pd.DataFrame, 
                         y_train: pd.Series, cv: int = 5, method: str = 'grid') -> object:
    """
    Tune hyperparameters using GridSearchCV or RandomizedSearchCV.
    
    Args:
        model: Model to tune
        param_grid: Dictionary of hyperparameters to search
        X_train: Training features
        y_train: Training targets
        cv: Number of cross-validation folds
        method: Search method ('grid' or 'random')
        
    Returns:
        Best model with tuned hyperparameters
    """
    # TODO: Implement hyperparameter tuning
    # 
    # Example param_grid for Random Forest:
    # param_grid = {
    #     'n_estimators': [100, 200, 300],
    #     'max_depth': [10, 20, None],
    #     'min_samples_split': [2, 5, 10]
    # }
    # 
    # Use GridSearchCV or RandomizedSearchCV
    pass


def predict_classification(model: object, X: pd.DataFrame) -> np.ndarray:
    """
    Make predictions using a classification model.
    
    Args:
        model: Trained classification model
        X: Features to predict on
        
    Returns:
        Array of predictions (0 or 1)
    """
    # TODO: Implement prediction
    # Hint: Use model.predict() for classes, model.predict_proba() for probabilities
    pass


def predict_regression(model: object, X: pd.DataFrame) -> np.ndarray:
    """
    Make predictions using a regression model.
    
    Args:
        model: Trained regression model
        X: Features to predict on
        
    Returns:
        Array of predicted scores
    """
    # TODO: Implement prediction
    # Hint: Use model.predict()
    pass


def save_model(model: object, filename: str) -> None:
    """
    Save a trained model to disk.
    
    Args:
        model: Trained model to save
        filename: Name of the file (e.g., 'random_forest_classifier.pkl')
    """
    # TODO: Implement model saving
    # Hint: Use pickle.dump()
    pass


def load_model(filename: str) -> object:
    """
    Load a saved model from disk.
    
    Args:
        filename: Name of the model file
        
    Returns:
        Loaded model
    """
    # TODO: Implement model loading
    # Hint: Use pickle.load()
    pass


if __name__ == "__main__":
    print("Models module loaded.")
    print("Implement the functions above to train your ML models!")
