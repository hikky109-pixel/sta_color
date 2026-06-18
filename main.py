import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))

from libs.rokuyou import get_rokuyou
from libs.discord_sender import send_discord
from color_logic import get_today_color


def main():
    emoji, color_name = get_today_color()
    rokuyou = get_rokuyou()

    message = f"{emoji}今日({rokuyou})駅色は{color_name}です{emoji}"

    send_discord(
    message,
    "WEBHOOK_STA_COLOR"
)
if __name__ == "__main__":
    main()
