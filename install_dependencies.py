#!/usr/bin/env python3
"""
Install script for bot dependencies
"""

import subprocess
import sys

def install_package(package):
    """Install a package using pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        return True
    except subprocess.CalledProcessError:
        return False

def main():
    print("Installing Bot Dependencies")
    print("=" * 40)
    
    packages = [
        "python-binance==1.0.19",
        "numpy==1.24.3",
        "requests==2.31.0"
    ]
    
    for package in packages:
        print(f"Installing {package}...")
        if install_package(package):
            print(f"[OK] {package} installed successfully")
        else:
            print(f"[ERROR] Failed to install {package}")
    
    print("\n" + "=" * 40)
    print("Installation complete!")
    print("\nTo test the bot:")
    print("python test_bot.py")

if __name__ == "__main__":
    main()