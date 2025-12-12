@echo off
title Create System Restore Point
color 0B

:: Change to script directory
cd /d "%~dp0"

echo ========================================
echo Create System Restore Point
echo ========================================
echo.

:: Check for admin rights
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo [ERROR] Administrator privileges required!
    echo Please right-click and select "Run as Administrator"
    pause
    exit /b 1
)

echo Creating System Restore Point...
echo This may take a few minutes...
echo.

:: Enable System Restore if disabled
powershell -Command "Enable-ComputerRestore -Drive 'C:\'"

:: Create restore point
wmic.exe /Namespace:\\root\default Path SystemRestore Call CreateRestorePoint "Before Performance Optimization", 100, 7

if %errorLevel% equ 0 (
    echo.
    echo [SUCCESS] System Restore Point created successfully!
    echo.
    echo You can now safely run the optimizer.
    echo If anything goes wrong, restore from this point.
) else (
    echo.
    echo [ERROR] Failed to create restore point
    echo Please create it manually from System Properties
)

echo.
pause
