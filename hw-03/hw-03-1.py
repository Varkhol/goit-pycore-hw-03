from datetime import datetime

def get_days_from_today(date):
    today = datetime.today().date()
    try:
        formatted_date = datetime.strptime(date, "%Y-%m-%d").date()
        date_diff = today - formatted_date
        return date_diff.days
    except ValueError:
        return(f"Invalid date format: {date}. Expected YYYY-MM-DD")

print(get_days_from_today("20-10-2025"))