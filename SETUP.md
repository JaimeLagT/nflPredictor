# Setup Guide - Cross-Platform Development

This guide helps you set up the NFL Predictor project on your Mac and sync between machines.

## Initial Setup on Mac

### Prerequisites
- Python 3.8+ installed
- Git installed
- Terminal access

### Step 1: Clone or Setup Repository

**If you've pushed to a remote repository (GitHub/GitLab):**
```bash
git clone <your-repository-url>
cd nflPredictor
```

**If you're transferring from Windows (via USB/external drive):**
```bash
# Copy the project folder to your Mac
cd /path/to/nflPredictor
git init  # If not already initialized
```

### Step 2: Set Up Python Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install all dependencies
pip install -r requirements.txt
```

### Step 3: Verify Installation

```bash
# Test imports
python -c "import pandas, numpy, matplotlib, seaborn, sklearn; print('✓ All packages installed')"

# Start Jupyter
jupyter notebook
```

### Step 4: Configure Jupyter Kernel

If Jupyter doesn't recognize your virtual environment:

```bash
# Install ipykernel in your venv
pip install ipykernel

# Register the kernel
python -m ipykernel install --user --name nflpredictor --display-name "Python (nflPredictor)"
```

Then in Jupyter: Kernel → Change Kernel → Python (nflPredictor)

## Syncing Between Windows and Mac

### Workflow Best Practices

1. **Before switching machines:**
   ```bash
   # Commit all changes
   git add .
   git commit -m "Your descriptive commit message"
   
   # Push to remote (if using one)
   git push origin main
   ```

2. **On the new machine:**
   ```bash
   # Pull latest changes
   git pull origin main  # or just git pull if already set up
   
   # Recreate virtual environment (if needed)
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

### Using a Remote Repository (Recommended)

**Option 1: GitHub (Free)**
1. Create a new repository on GitHub
2. On Windows (before leaving):
   ```bash
   git remote add origin https://github.com/yourusername/nflPredictor.git
   git branch -M main
   git push -u origin main
   ```
3. On Mac:
   ```bash
   git clone https://github.com/yourusername/nflPredictor.git
   cd nflPredictor
   # Follow setup steps above
   ```

**Option 2: GitLab / Bitbucket**
Similar process, just use your GitLab/Bitbucket repository URL.

**Option 3: USB/External Drive**
- Copy the entire project folder (including `.git` directory)
- On Mac, navigate to the folder and continue working
- Commit changes locally
- Sync back when returning to Windows

## Platform-Specific Notes

### Mac-Specific
- Use `python3` instead of `python` (if both are installed)
- Path separators are `/` not `\`
- Virtual environment activation: `source venv/bin/activate`

### Windows-Specific
- Use `python` (or `py`)
- Path separators are `\`
- Virtual environment activation: `venv\Scripts\activate`

### Data Files
- Data files in `data/raw/`, `data/processed/`, and `data/features/` are **not** tracked by git
- You'll need to re-download or copy data files separately
- Consider using a cloud storage service (Dropbox, Google Drive) for data files

## Troubleshooting

### Jupyter Kernel Issues
```bash
# List available kernels
jupyter kernelspec list

# Remove old kernel
jupyter kernelspec uninstall nflpredictor

# Reinstall kernel
python -m ipykernel install --user --name nflpredictor --display-name "Python (nflPredictor)"
```

### Import Errors
- Make sure virtual environment is activated
- Verify packages: `pip list`
- Reinstall: `pip install -r requirements.txt --force-reinstall`

### Git Issues
- Check git status: `git status`
- View recent commits: `git log --oneline`
- If conflicts occur: `git pull --rebase` or resolve manually

## Quick Reference Commands

```bash
# Activate virtual environment (Mac)
source venv/bin/activate

# Activate virtual environment (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start Jupyter
jupyter notebook

# Git workflow
git status
git add .
git commit -m "message"
git push
git pull
```

## Next Steps

1. ✅ Set up repository on Mac
2. ✅ Install dependencies
3. ✅ Test Jupyter notebooks
4. ✅ Continue from where you left off on Windows
5. ✅ Commit and push regularly

Good luck with your project! 🏈
