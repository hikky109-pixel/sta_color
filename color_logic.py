from datetime import datetime, timezone, timedelta

JST = timezone(timedelta(hours=9))

def get_today_color():
    today = datetime.now(JST).date()

    # 2026/05/31 = 赤 を基準
    base = datetime(2026, 5, 31).date()

    diff = (today - base).days % 3

    if diff == 0:
        return "🟥", "赤"
    elif diff == 1:
        return "🟩", "緑"
    else:
        return "🟦", "青"
