# Project Notes & Context

This file captures important context, decisions, and notes for continuing work across machines.

## Recent Work & Context

### Repository Setup (Latest Session)
- ✅ Git repository initialized
- ✅ Initial commit created with all project files
- ✅ Cross-platform setup configured (.gitattributes, SETUP.md)
- ✅ README updated with Mac-specific instructions

### Project Status
- **Location**: Google Drive (for easy access on Mac)
- **Git**: Initialized and ready for remote repository setup
- **Environment**: Python 3.13.3 on Windows, will need setup on Mac

### Recent Issues Resolved
1. **Matplotlib import error**: Fixed by installing matplotlib and seaborn
   - Solution: `pip install matplotlib seaborn`
   
2. **X_train.shape error**: Issue with train_test_split returning lists instead of DataFrames
   - Location: `notebooks/02_data_exploration.ipynb` (cell 12)
   - Solution needed: Ensure X_train and X_test are DataFrames before using .shape
   - Status: Identified but not yet fixed in code

### Key Files
- **Notebooks**: 5 notebooks in sequence (01-05)
- **Source code**: Python modules in `src/` directory
- **Data**: Raw data files in `data/raw/` (not tracked by git)
- **Requirements**: All dependencies listed in `requirements.txt`

## Setup on Mac

### Quick Start
1. Open the project folder from Google Drive in Cursor
2. Create virtual environment: `python3 -m venv venv`
3. Activate: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Start Jupyter: `jupyter notebook`

### Important Notes
- Data files need to be copied separately (they're in .gitignore)
- Jupyter kernel may need to be registered on Mac
- Git repository is ready - can push to remote when convenient

## Next Steps
- [ ] Set up project on Mac
- [ ] Fix X_train.shape issue in notebook 02
- [ ] Continue with feature engineering (notebook 03)
- [ ] Consider setting up GitHub remote for easier syncing

## Conversation Context
This project is for predicting NFL playoff outcomes using machine learning. The workflow follows a standard ML pipeline:
1. Data collection
2. Data exploration & preprocessing
3. Feature engineering
4. Model training
5. Evaluation

The user is working across Windows and Mac, using Google Drive for file transfer and Git for version control.
