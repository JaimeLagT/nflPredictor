# Pre-Departure Checklist ✅

Use this checklist before leaving your Windows machine to ensure smooth transition to Mac.

## Git & Repository ✅
- [x] All code committed to git
- [x] All changes pushed to remote repository
- [x] Working tree is clean (no uncommitted changes)
- [x] Branch is up to date with origin/main

**Status**: ✅ COMPLETE
- Latest commits:
  - Add project notes and Mac transition guide
  - Add .gitattributes for cross-platform line ending handling
  - Initial commit: NFL Predictor project setup

## Data Files ✅
- [x] Data folder saved separately (Google Drive or external storage)
- [x] Data files are NOT in git (as intended - they're in .gitignore)

**Note**: Data files in `data/raw/`, `data/processed/`, and `data/features/` need to be copied separately since they're excluded from git.

## Documentation ✅
- [x] README.md - Project overview
- [x] SETUP.md - Mac setup instructions
- [x] PROJECT_NOTES.md - Context and recent work
- [x] CONTINUE_ON_MAC.md - How to continue conversation
- [x] PRE_DEPARTURE_CHECKLIST.md - This file

## Project Files ✅
- [x] All notebooks (01-05) committed
- [x] All source code in `src/` committed
- [x] requirements.txt committed
- [x] .gitignore configured
- [x] .gitattributes configured for cross-platform

## Remote Repository ✅
- [x] Repository pushed to remote (GitHub/GitLab/etc.)
- [x] Remote URL accessible from Mac

## On Mac, You'll Need To:

1. **Clone/Pull the repository**
   ```bash
   git clone <your-repo-url>
   # OR if using Google Drive folder:
   cd /path/to/nflPredictor
   git pull origin main
   ```

2. **Copy data files** from your backup location to:
   - `data/raw/`
   - `data/processed/`
   - `data/features/`

3. **Set up Python environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

4. **Register Jupyter kernel** (if needed)
   ```bash
   python -m ipykernel install --user --name nflpredictor --display-name "Python (nflPredictor)"
   ```

5. **Start fresh conversation in Cursor**
   - Open project in Cursor
   - Reference PROJECT_NOTES.md and CONTINUE_ON_MAC.md
   - Ask AI to help continue from where you left off

## Final Verification

Run this on Windows to double-check:
```bash
cd "d:\Weekly Projects\nflPredictor"
git status          # Should show "working tree clean"
git log --oneline   # Should show your commits
```

## Quick Reference for Mac

**Repository URL**: _________________ (fill in if needed)

**Data backup location**: _________________ (Google Drive path, USB, etc.)

**Current branch**: main

**Last commit**: 648e084 - Add project notes and Mac transition guide

---

## ✅ You're All Set!

Everything is committed, pushed, and documented. You can safely leave your Windows machine and continue seamlessly on Mac!
