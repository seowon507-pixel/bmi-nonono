import os
import subprocess
from urllib.parse import urlencode

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_PATH = os.path.join(BASE_DIR, "bmi_calculator.html")
ENV_PATH = os.path.join(BASE_DIR, ".env")
CHROME_PATH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

WIDTH = 460
HEIGHT = 760


def load_api_key():
    if not os.path.exists(ENV_PATH):
        return ""
    with open(ENV_PATH, encoding="utf-8") as f:
        for line in f:
            if "=" not in line:
                continue
            key, _, value = line.partition("=")
            if key.strip() == "w_apikey":
                return value.strip()
    return ""


def main():
    if not os.path.exists(HTML_PATH):
        raise FileNotFoundError(f"찾을 수 없습니다: {HTML_PATH}")

    if not os.path.exists(CHROME_PATH):
        raise FileNotFoundError("Google Chrome을 찾을 수 없습니다. /Applications/Google Chrome.app 경로를 확인해주세요.")

    api_key = load_api_key()
    query = urlencode({"apikey": api_key}) if api_key else ""
    url = f"file://{HTML_PATH}" + (f"?{query}" if query else "")

    subprocess.Popen([
        CHROME_PATH,
        f"--app={url}",
        f"--window-size={WIDTH},{HEIGHT}",
        "--window-position=200,120",
    ])


if __name__ == "__main__":
    main()
