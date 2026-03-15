from datetime import datetime


def valid_date(value):
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return True
    except:
        return False


def valid_time(value):
    try:
        datetime.strptime(value, "%H:%M")
        return True
    except:
        return False


def now():
    return datetime.now().isoformat(timespec="seconds")
