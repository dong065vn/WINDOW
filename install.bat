@echo off
cd /d "%~dp0"
title Installing Dependencies
color 0A

echo ========================================
echo Installing psutil...
echo ========================================
echo.

pip install psutil

if %errorLevel% equ 0 (
    echo.
    echo [OK] Installation successful!
    echo.
    echo You can now run: quick_start.bat
) else (
    echo.
    echo [ERROR] Installation failed!
    echo.
    echo Try manually:
    echo   pip install psutil
)

echo.
pause
