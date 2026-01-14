# NFL Playoffs Prediction ML Project

An educational machine learning project to predict 2026 NFL playoff outcomes.

## Project Overview

This project guides you through building a complete ML pipeline to predict NFL playoff game outcomes. You'll learn:
- Data collection and preprocessing
- Feature engineering
- Model training and evaluation
- Making predictions for future games

## Project Structure

```
nflPredictor/
├── data/
│   ├── raw/              # Original downloaded data
│   ├── processed/        # Cleaned and preprocessed data
│   └── features/         # Engineered features
├── notebooks/            # Jupyter notebooks for each phase
├── src/                  # Python source code modules
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Setup Instructions

### First Time Setup (Mac)

1. **Clone the repository** (if using a remote):
   ```bash
   git clone <repository-url>
   cd nflPredictor
   ```

2. **Create a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. **Start Jupyter Notebook:**
   ```bash
   jupyter notebook
   ```

### First Time Setup (Windows)

1. **Create a virtual environment:**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

3. **Start Jupyter Notebook:**
   ```bash
   jupyter notebook
   ```

4. **Work through the notebooks in order:**
   - `01_data_collection.ipynb` - Collect NFL data
   - `02_data_exploration.ipynb` - Explore and understand your data
   - `03_feature_engineering.ipynb` - Create meaningful features
   - `04_model_training.ipynb` - Train ML models
   - `05_evaluation.ipynb` - Evaluate models and make predictions

## Learning Objectives

- Understand the complete ML workflow
- Learn classification (game outcomes) and regression (scores)
- Practice feature engineering for sports data
- Evaluate and compare different ML models
- Make predictions and interpret results

## Data Sources

Research these data sources for NFL data:
- **nflfastR**: Comprehensive play-by-play data
- **Kaggle**: Historical NFL datasets (NFL Big Data Bowl)
- **Pro Football Reference**: Team and player statistics
- **NFL.com / ESPN**: Current season data

## Notes

This is an educational project - write the code yourself to learn! The notebooks provide structure and guidance, but you'll implement the actual code.

## Timeline Suggestion

- Week 1: Setup + Data Collection
- Week 2: Data Exploration + Preprocessing
- Week 3: Feature Engineering
- Week 4: Model Training
- Week 5: Evaluation + Predictions + Documentation

## Git Workflow

This project uses Git for version control. See `SETUP.md` for detailed instructions on:
- Setting up the repository on a new machine
- Syncing between Windows and Mac
- Best practices for commits

## Contributing

This is a personal learning project. If you're working across multiple machines:
1. Always commit your work before switching machines
2. Pull latest changes before starting work
3. Keep data files local (they're in .gitignore)

Happy learning! 🏈
