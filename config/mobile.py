from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

APPIUM_SERVER = "http://127.0.0.1:4723"
DEVICE_NAME = "emulator-5554"

APIDEMOS_APK = PROJECT_ROOT / "apps" / "ApiDemos-debug.apk"
APIDEMOS_PACKAGE = "io.appium.android.apis"
APIDEMOS_ACTIVITY = ".ApiDemos"