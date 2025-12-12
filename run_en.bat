@echo off
cd /d "%~dp0"
title Windows Performance Optimizer Pro (English)
color 0A

net session >nul 2>&1
if %errorLevel% neq 0 (
    echo [ERROR] Please run as Administrator!
    echo Right-click this file and select "Run as Administrator"
    pause
    exit /b 1
)

echo Starting Windows Performance Optimizer Pro (English)...
python main.py --en

if %errorLevel% neq 0 (
    echo [ERROR] Failed to start! Run install.bat first.
    pause
)
