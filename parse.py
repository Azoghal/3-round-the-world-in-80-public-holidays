from typing import Dict
import dates

def parse_country_data(filepath: str) -> tuple[Dict[int, list[str]], set]:
    """
    Parses a file with date-country data and returns a dictionary and a set.

    Expected format of file:
    MMM-DD, <Countries>

    For example:
    Jun-03, Thailand, Uganda
    
    Args:
        filepath: The path to the input file.

    Returns:
        A tuple containing:
        - countries_by_day_of_year: A dictionary where keys days of the year as integers,
            values are lists of countries 
        - all_countries: A set of all unique countries as strings
        Returns None, None if there is an error reading the file.
    """

    countries_by_day_of_year = {}
    all_countries = set()

    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            for line in file:
                line_parts = line.split(",")
                if len(line_parts) < 2:
                    print(f"Error: bad number of parts: {len(line)}") 
                    return None, None

                date = line_parts[0].strip()
                day_of_year = dates.date_to_day_of_year(date)

                countries = line_parts[1:]
                countries_stripped = [country.strip() for country in countries if country.strip() != ""]

                countries_by_day_of_year[int(day_of_year)] = countries_stripped
                all_countries.update(countries_stripped)
            
            print(f"Number of days read: {len(countries_by_day_of_year)}")
    except FileNotFoundError:
        print(f"Error: File not found: {filepath}")
        return None, None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None, None

    return countries_by_day_of_year, all_countries