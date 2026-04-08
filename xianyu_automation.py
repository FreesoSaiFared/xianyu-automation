import subprocess
import time
import json
import os

class XianyuAutomation:
    def __init__(self, serial=None):
        self.serial = serial
        self.adb_path = "adb"
        if serial:
            self.adb_base = [self.adb_path, "-s", serial, "shell"]
        else:
            self.adb_base = [self.adb_path, "shell"]

    def run_adb_shell(self, cmd):
        full_cmd = self.adb_base + cmd
        result = subprocess.run(full_cmd, capture_output=True, text=True)
        return result.stdout.strip()

    def input_chinese(self, text):
        """Sends Chinese text via ADBKeyBoard broadcast."""
        # Ensure ADBKeyBoard is active
        self.run_adb_shell(["ime", "set", "com.android.adbkeyboard/.AdbIME"])
        # Send text via broadcast
        cmd = ["am", "broadcast", "-a", "ADB_INPUT_TEXT", "--es", "msg", f"'{text}'"]
        return self.run_adb_shell(cmd)

    def open_xianyu_coin_page(self):
        """Opens the Xianyu Coins page via URL scheme."""
        # The URL scheme for Xianyu Coin page is roughly:
        # idlefish://page/fish_coin_task
        cmd = ["am", "start", "-a", "android.intent.action.VIEW", "-d", "idlefish://page/fish_coin_task"]
        return self.run_adb_shell(cmd)

    def tap(self, x, y):
        return self.run_adb_shell(["input", "tap", str(x), str(y)])

    def swipe(self, x1, y1, x2, y2, duration=300):
        return self.run_adb_shell(["input", "swipe", str(x1), str(y1), str(x2), str(y2), str(duration)])

    def take_screenshot(self, filename="screen.png"):
        subprocess.run(["adb", "exec-out", "screencap", "-p"], stdout=open(filename, 'wb'))
        return filename

    def check_in_workflow(self):
        """Example workflow for daily check-in."""
        print("Opening Xianyu coin page...")
        self.open_xianyu_coin_page()
        time.sleep(5) # Wait for Flutter UI to load
        
        # NOTE: Coordinate-based tapping since Flutter elements are hard to find via standard ID
        # These coordinates vary by device resolution.
        # Typically 'Check-in' is near the top.
        print("Performing check-in...")
        # self.tap(500, 400) # Example coordinate
        
    def buy_tokens_workflow(self, item_name="tokens"):
        """Workflow to buy tokens/coins."""
        print(f"Searching for {item_name}...")
        self.open_xianyu_coin_page()
        time.sleep(3)
        # Search and buy logic goes here
        # self.input_chinese(item_name)
        pass

if __name__ == "__main__":
    bot = XianyuAutomation()
    # Test Chinese input
    # bot.input_chinese("你好闲鱼")
    # bot.check_in_workflow()
    print("Xianyu Automation Bot Initialized.")
