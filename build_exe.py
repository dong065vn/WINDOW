# -*- coding: utf-8 -*-
"""
Build Script for Windows Optimizer Pro
Creates standalone EXE file using PyInstaller
"""

import subprocess
import sys
import os

def install_pyinstaller():
    """Install PyInstaller if not present"""
    print("📦 Installing PyInstaller...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
    print("✅ PyInstaller installed!")

def build_exe():
    """Build the EXE file"""
    print("\n" + "="*50)
    print("🔨 Building Windows Optimizer Pro EXE")
    print("="*50 + "\n")
    
    # PyInstaller command
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--onefile",
        "--windowed",
        "--name=WindowsOptimizer",
        "--add-data=src;src",
        "--clean",
        "--noconfirm",
    ]
    
    # Add icon if exists
    if os.path.exists("icon.ico"):
        cmd.append("--icon=icon.ico")
    
    # Main script
    cmd.append("main.py")
    
    print("Running:", " ".join(cmd))
    print("\nThis may take 2-5 minutes...\n")
    
    # Run PyInstaller
    result = subprocess.run(cmd)
    
    if result.returncode == 0:
        print("\n" + "="*50)
        print("✅ BUILD SUCCESSFUL!")
        print("="*50)
        print("\n📁 EXE file location:")
        print("   dist/WindowsOptimizer.exe")
        print("\n🚀 You can now run the EXE file!")
        print("\nTo run with Vietnamese:")
        print("   WindowsOptimizer.exe --vi")
    else:
        print("\n❌ Build failed!")
        print("Try running manually:")
        print(f"   {sys.executable} -m PyInstaller --onefile --windowed main.py")

def main():
    print("="*50)
    print("Windows Optimizer Pro - EXE Builder")
    print("="*50 + "\n")
    
    # Check if PyInstaller is installed
    try:
        import PyInstaller
        print("✅ PyInstaller is already installed")
    except ImportError:
        install_pyinstaller()
    
    # Build
    build_exe()

if __name__ == "__main__":
    main()
