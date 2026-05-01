@echo off
chcp 65001 >nul 2>nul
"C:\Users\gotmo\.conda\envs\mempalace\python.exe" "%~dp0mempalace_manager.py"
if errorlevel 1 (
    echo.
    echo Error: Failed to start MemPalace Manager.
)
echo.
pause
