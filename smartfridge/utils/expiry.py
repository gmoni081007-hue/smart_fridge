from datetime import date, timedelta


def get_default_expiry_date(item_name: str):
    """Return an expiry date for a detected food item."""
    default_days = {
        "apple": 7,
        "banana": 3,
        "orange": 7,
        "carrot": 5,
        "broccoli": 3,
        "sandwich": 2,
        "pizza": 2,
        "donut": 2,
        "cake": 4,
        "hot dog": 2,
        "bowl": 30,
        "cup": 30,
        "bottle": 30,
    }
    days = default_days.get(item_name.lower(), 5)
    return (date.today() + timedelta(days=days)).isoformat()


def remaining_days(expiry_date: str | None):
    if not expiry_date:
        return None
    try:
        expiry = date.fromisoformat(expiry_date)
    except ValueError:
        return None
    return (expiry - date.today()).days


def expiry_warning(item):
    days_left = remaining_days(item.get("expiry_date"))
    if days_left is None:
        return "No expiry set"
    if days_left < 0:
        return "Expired"
    if days_left < 3:
        return f"Expires in {days_left} day(s)"
    return f"Expires in {days_left} day(s)"
