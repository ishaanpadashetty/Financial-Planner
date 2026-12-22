@echo off
cd /d "%~dp0FinPlan"
python gui.py
if errorlevel 1 pause
