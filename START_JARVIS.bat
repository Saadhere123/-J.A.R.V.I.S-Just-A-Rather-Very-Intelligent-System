@echo off
title J.A.R.V.I.S — Launcher
color 0B

echo.
echo  ╔══════════════════════════════════════════╗
echo  ║     J.A.R.V.I.S  LAUNCHER               ║
echo  ║     Just A Rather Very Intelligent System ║
echo  ╚══════════════════════════════════════════╝
echo.

:: Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo  [ERROR] Python not found. Please install Python 3.10+
    echo  Download from: https://python.org
    pause
    exit /b
)

:: Check/install dependencies
echo  Checking dependencies...
pip install -r requirements.txt --quiet

echo  Starting J.A.R.V.I.S...
echo.

:: Launch Jarvis
python jarvis.py

if errorlevel 1 (
    echo.
    echo  [ERROR] Jarvis crashed. Check the error above.
    pause
)
