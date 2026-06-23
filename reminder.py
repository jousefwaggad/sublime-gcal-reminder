import sys
import datetime
import webbrowser
import urllib.parse

TIMEZONE = "Europe/Berlin"

def add_reminder(text, time_str="09:00", days_ahead=1):
    hour, minute = map(int, time_str.split(":"))
    target = datetime.date.today() + datetime.timedelta(days=days_ahead)
    start_dt = datetime.datetime(target.year, target.month, target.day, hour, minute)
    end_dt   = start_dt + datetime.timedelta(minutes=30)
    start = start_dt.strftime("%Y%m%dT%H%M00")
    end   = end_dt.strftime("%Y%m%dT%H%M00")
    params = urllib.parse.urlencode({
        "action": "TEMPLATE",
        "text":   f"[TASK] {text}",
        "dates":  f"{start}/{end}",
        "ctz":    TIMEZONE,
    })
    webbrowser.open(f"https://calendar.google.com/calendar/render?{params}")
    print(f"Browser opened — click Save to confirm.")

if __name__ == "__main__":
    text     = sys.argv[1] if len(sys.argv) > 1 else "New Task"
    time_str = sys.argv[2] if len(sys.argv) > 2 else "09:00"
    add_reminder(text, time_str)
