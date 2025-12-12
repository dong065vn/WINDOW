"""
Quick system check script
Kiểm tra xem hệ thống có đủ điều kiện chạy optimizer không
"""

import sys
import os

def check_python_version():
    """Check Python version"""
    version = sys.version_info
    print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("✗ Python 3.7+ required!")
        return False
    return True

def check_os():
    """Check operating system"""
    if os.name != 'nt':
        print("✗ This tool is for Windows only!")
        return False
    print("✓ Windows OS detected")
    return True

def check_admin():
    """Check admin privileges"""
    try:
        import ctypes
        is_admin = ctypes.windll.shell32.IsUserAnAdmin()
        if is_admin:
            print("✓ Running with Administrator privileges")
        else:
            print("⚠ Not running as Administrator")
            print("  Some features may not work properly")
        return True
    except:
        print("⚠ Could not check admin status")
        return True

def check_dependencies():
    """Check required packages"""
    try:
        import psutil
        print(f"✓ psutil {psutil.__version__} installed")
        return True
    except ImportError:
        print("✗ psutil not installed")
        print("  Run: pip install psutil")
        return False

def check_tkinter():
    """Check tkinter availability"""
    try:
        import tkinter
        print("✓ tkinter available")
        return True
    except ImportError:
        print("✗ tkinter not available")
        print("  Please reinstall Python with tkinter support")
        return False

def main():
    print("=" * 50)
    print("Windows Performance Optimizer Pro")
    print("System Requirements Check")
    print("=" * 50)
    print()
    
    checks = [
        check_python_version(),
        check_os(),
        check_admin(),
        check_tkinter(),
        check_dependencies()
    ]
    
    print()
    print("=" * 50)
    
    if all(checks):
        print("✓ All checks passed!")
        print("You can run the optimizer now.")
    else:
        print("✗ Some checks failed!")
        print("Please fix the issues above before running.")
    
    print("=" * 50)
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()
