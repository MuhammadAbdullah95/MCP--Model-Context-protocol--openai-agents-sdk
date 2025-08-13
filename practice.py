from datetime import datetime

def get_current_date():
    """
    Returns the current date in YYYY-MM-DD format.
    """
    current_date = datetime.now().strftime("%Y-%m-%d")
    return {"current_date": current_date}


if __name__ == "__main__":
    date_info = get_current_date()
    print(f"Current Date: {date_info['current_date']}")