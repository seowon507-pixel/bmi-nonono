import os
import subprocess

HTML_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bmi_calculator.html")
CHROME_PATH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

WIDTH = 460
HEIGHT = 760


def main():
    if not os.path.exists(HTML_PATH):
        raise FileNotFoundError(f"찾을 수 없습니다: {HTML_PATH}")

    if not os.path.exists(CHROME_PATH):
        raise FileNotFoundError("Google Chrome을 찾을 수 없습니다. /Applications/Google Chrome.app 경로를 확인해주세요.")

    url = f"file://{HTML_PATH}"

    subprocess.Popen([
        CHROME_PATH,
        f"--app={url}",
        f"--window-size={WIDTH},{HEIGHT}",
        "--window-position=200,120",
    ])


if __name__ == "__main__":
    main()
