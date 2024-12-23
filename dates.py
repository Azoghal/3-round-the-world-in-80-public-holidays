
# date helper

from datetime import datetime, timedelta

def date_to_day_of_year(date_str) -> int:
  """
  Converts a date string in the format 'MMM-DD' to its day of the year (1-365).

  Args:
    date_str: The date string in 'MMM-DD' format.

  Returns:
    The day of the year as an integer (1-365).
  """
  try:
    date_obj = datetime.strptime(date_str, '%b-%d')
    return date_obj.timetuple().tm_yday
  except ValueError:
    print(f"Invalid date format: {date_str}")
    return None


# in the year 2025
def day_of_year_to_date(day_of_year) -> str:
  """
  Converts a day of the year (1-365) to a date string in the format 'MMM-DD'.

  Args:
    day_of_year: The day of the year as an integer (1-365).

  Returns:
    The date string in 'MMM-DD' format.
  """
  try:
    date_obj = datetime(2025, 1, 1) + timedelta(days=day_of_year - 1)
    return date_obj.strftime('%b-%d').lower()
  except ValueError:
    print(f"Invalid day of year: {day_of_year}")
    return None