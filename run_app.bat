@echo off
chcp 65001 >nul
echo ============================================
echo   Product Growth Dashboard - Startup
echo ============================================

python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python not found.
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

echo [1/3] Installing required packages...
pip install streamlit plotly pandas openpyxl --quiet
if %errorlevel% neq 0 (
    echo [ERROR] Package installation failed. Check your internet connection.
    pause
    exit /b 1
)

if not exist "%~dp0ad_paradox_app.py" (
    echo [ERROR] ad_paradox_app.py not found.
    echo Make sure both files are in the same folder.
    pause
    exit /b 1
)

echo [2/3] Launching app...
echo [3/3] Open your browser at http://localhost:8501
echo.
echo   Press Ctrl+C in this window to stop the app.
echo ============================================

streamlit run "%~dp0ad_paradox_app.py" --server.port 8501 --browser.gatherUsageStats false
pause
