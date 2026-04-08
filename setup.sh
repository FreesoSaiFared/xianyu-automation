#!/bin/bash
# setup.sh - Setup Xianyu Automation Environment

echo "Setting up Xianyu Automation Project..."

# Create project directory (if not already there)
mkdir -p ~/xianyu-automation
cd ~/xianyu-automation

# Download ADBKeyBoard.apk
echo "Downloading ADBKeyBoard.apk..."
curl -L -o ADBKeyboard.apk https://github.com/senzhk/ADBKeyBoard/raw/master/bin/ADBKeyboard.apk

# Check for ADB
if ! command -v adb &> /dev/null
then
    echo "ADB not found. Please install android-sdk-platform-tools."
    exit 1
fi

echo "Checking for connected devices..."
adb devices

echo "Installation complete."
echo "Please run: adb install ADBKeyboard.apk"
echo "Then enable it: adb shell ime enable com.android.adbkeyboard/.AdbIME"
echo "Then set it as default: adb shell ime set com.android.adbkeyboard/.AdbIME"
