#!/bin/bash
echo "============================================"
echo "  Product Growth Dashboard - Startup"
echo "============================================"

if ! command -v python3 &>/dev/null; then
    echo "[ERROR] Python3 not found. Please install Python 3.8 or higher."
    exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
APP_FILE="$SCRIPT_DIR/ad_paradox_app.py"

if [ ! -f "$APP_FILE" ]; then
    echo "[ERROR] ad_paradox_app.py not found in the same folder."
    exit 1
fi

echo "[1/3] Installing required packages..."
pip3 install streamlit plotly pandas openpyxl --quiet

echo "[2/3] Launching app..."
echo "[3/3] Open your browser at http://localhost:8501"
echo ""
echo "  Press Ctrl+C to stop the app."
echo "============================================"

streamlit run "$APP_FILE" --server.port 8501 --browser.gatherUsageStats false
