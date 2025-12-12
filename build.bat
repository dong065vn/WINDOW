@echo off
cd /d "%~dp0"
title Build Windows Optimizer Pro - EXE
color 0A

echo ========================================
echo   Build Windows Optimizer Pro
echo   Creating EXE file...
echo ========================================
echo.

:: Check Python
python --version >nul 2>&1
if %errorLevel% neq 0 (
    echo [ERROR] Python not found!
    echo Please install Python first.
    pause
    exit /b 1
)

echo [OK] Python found
echo.

:: Install PyInstaller
echo Installing/Updating PyInstaller...
python -m pip install pyinstaller --upgrade

if %errorLevel% neq 0 (
    echo [ERROR] Failed to install PyInstaller
    pause
    exit /b 1
)

echo.
echo [OK] PyInstaller ready
echo.

:: Build EXE
echo Building EXE file...
echo This may take 2-5 minutes...
echo.

python -m PyInstaller --onefile --windowed --name=WindowsOptimizer --add-data="src;src" --clean --noconfirm main.py

if %errorLevel% equ 0 (
    echo.
    echo ========================================
    echo   BUILD SUCCESSFUL!
    echo ========================================
    echo.
    echo EXE file location:
    echo   dist\WindowsOptimizer.exe
    echo.
    echo To run English version:
    echo   dist\WindowsOptimizer.exe
    echo.
    echo To run Vietnamese version:
    echo   dist\WindowsOptimizer.exe --vi
    echo.
) else (
    echo.
    echo [ERROR] Build failed!
)

pause
