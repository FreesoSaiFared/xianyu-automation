# Xianyu (闲鱼) Automation & Chinese Input

This project provides a workflow for automating the Xianyu app on Android, specifically focusing on **inserting Chinese characters** and automating **Xianyu Coins (闲鱼币)** tasks.

## Setup Instructions

### 1. Prerequisites
- **ADB Tools:** Ensure `adb` is installed and in your PATH.
- **Android Device:** Enable Developer Options, USB Debugging, and Wireless Debugging.

### 2. Install ADBKeyBoard
To input Chinese characters, this project uses **ADBKeyBoard**.
1. Run `bash setup.sh` to download the APK.
2. Install it: `adb install ADBKeyboard.apk`
3. Enable the keyboard: `adb shell ime enable com.android.adbkeyboard/.AdbIME`
4. Set it as default: `adb shell ime set com.android.adbkeyboard/.AdbIME`

### 3. Usage (Python)
The `xianyu_automation.py` script provides the core functionality:
- `input_chinese(text)`: Programmatically sends Chinese text to the focused field.
- `open_xianyu_coin_page()`: Jumps directly to the Xianyu Coins task page.
- `take_screenshot()`: For visual debugging of the Flutter UI.

### 4. MCP Server Configuration (Optional)
If you want to use this with an AI agent (like Claude Desktop), add this to your config:

```json
{
  "mcpServers": {
    "xianyu-control": {
      "command": "npx",
      "args": ["-y", "@mobilenext/mobile-mcp@latest"]
    }
  }
}
```

Then you can ask the AI:
- "Input '你好闲鱼' into the phone."
- "Take a screenshot and find the 'Check-in' button."

## Automating Tokens/Coins
The provided `check_in_workflow()` in the Python script is a template. Because Xianyu is a Flutter app, standard resource IDs are unreliable. We recommend:
1. Using **Vision-based automation** (taking screenshots and finding coordinates).
2. Using **Accessibility labels** if available via `mobile-mcp`.

## Repository
[https://github.com/FreesoSaiFared/xianyu-automation](https://github.com/FreesoSaiFared/xianyu-automation)
