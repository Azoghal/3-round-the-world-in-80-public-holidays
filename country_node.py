
import dates

START_INDEX=0
START_DATE="STR-00"
END_INDEX=366
END_DATE="END-99"

class CountryNode:
    """
    A graph node representing the fact that a particular country has a public holiday on the particular date
    """
    
    def __init__(self, country: str, day_of_year: int, is_start: bool = False, is_end: bool = False):
        """
        Initializes a Node object.

        Args:
            country (str): The name of the country.
            is_start (bool, optional): Whether this node is the starting node. Defaults to False.
        """
        if is_start:
            self.date = START_DATE
        elif is_end:
            self.date = END_DATE
        else:
            self.date = dates.day_of_year_to_date(day_of_year)
        self.full_name = f"{self.date}-{country}"
        self.country = country
        self.day_of_year = day_of_year
        self.is_start = is_start
        self.is_end = is_end


    # def __key(self):
    #     return (self.date, self.country)

    # def __hash__(self):
    #     return hash(self.__key())

    def __str__(self):
        """Returns a string representation of the node."""
        # TODO atm we're not showing the date here
        return f"{self.country}"

    def __repr__(self):
        """Returns a string representation of the node for debugging."""
        return f"{self.full_name}"
    

