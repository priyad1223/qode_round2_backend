@echo off
set PROJECT_DIR=%~dp0
set PYTHON=C:\Users\raj computers\AppData\Local\Programs\Python\Python310\python.exe

echo ============================
echo Installing dependencies...
echo ============================
"%PYTHON%" -m pip install -r "%PROJECT_DIR%requirements.txt"

echo ============================
echo Running scraper...
echo ============================
"%PYTHON%" "%PROJECT_DIR%src\scraper.py"

echo ============================
echo Running feature extractor...
echo ============================
"%PYTHON%" "%PROJECT_DIR%src\features.py"

echo ============================
echo Running signal generator...
echo ============================
"%PYTHON%" "%PROJECT_DIR%src\signals.py"

echo ============================
echo ✅ Pipeline Finished!
echo Output files are inside: %PROJECT_DIR%data
echo ============================

pause

