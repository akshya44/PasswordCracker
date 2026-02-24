@echo off
echo =======================================================
echo Starting Hybrid Password Risk Assessment - FULL STACK
echo =======================================================
echo.
echo Starting FastAPI Backend on Port 8000...
start cmd /k ".\venv\Scripts\activate & uvicorn api.app:app --reload --host 127.0.0.1 --port 8000"

echo Starting React Frontend...
start cmd /k "cd webapp & npm run dev -- --open"

echo.
echo Servers are booting up in separate command windows.
echo The React Dashboard will automatically open in your default browser.
echo You can also manually access it at: http://localhost:5173
echo.
pause
