# Build the graph

# the nodes are each:
# - a country on a date
# - e.g. 20-Dec-Spain

# the edges are:
# - between all nodes for adjacent dates
# - i.e. 20-Dec-<CountryA> -> 21-Dec<CountryB> for all available CountryA and CountryB

# the graph is:
# - directed - time moves forwards
# - acyclic - (until we allow moving countries in the same day)

# we have a smaller example to test with that runs from Jan-09 to Jan-17

import networkx as nx
from typing import Dict

class CountryNode:
    """
    A graph node representing the fact that a particular country has a public holiday on the particular date
    """
    
    def __init__(self, country: str, date: str, is_start: bool = False, is_end: bool = False):
        """
        Initializes a Node object.

        Args:
            country (str): The name of the country.
            is_start (bool, optional): Whether this node is the starting node. Defaults to False.
        """
        self.full_name = CountryNode.full_name(date, country)
        self.country = country
        self.date = date
        self.date_index = date_to_day_of_year(date)
        self.is_start = is_start
        self.is_end = is_end

        if self.is_start:
            self.date_index = 0
        if self.is_end:
            self.date_index = 366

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
    
    def full_name(date: str, country: str):
        return  f"{date}-{country}"
    


# STR-00: [START]
# Jan-09: [Bénin, Panama]
# Jan-10: [Bahamas, Bénin]
# Jan-11: [Morocco, Nepal, Oman]
# Jan-12: [Algeria, Oman, Tanzania]
# Jan-13: [Cape Verde, Japan, Sri Lanka]
# Jan-14: [Iran, Mali, Morocco, Nepal, Sri Lanka, Vanuatu]
# Jan-15: [Belize, Malawi]
# Jan-16: [Congo (DRC)]
# Jan-17: [Congo (DRC)]
# END-99: [END]


def build_graph(countries_by_date: Dict[str, list[str]]) -> nx.Graph:
    G = nx.DiGraph()

    nodes_as_added = {}

    # TODO! can we avoid this by adding our own hashing function for the nodes? 
    # Create nodes for each country on each date
    for date, countries in countries_by_date.items():
        for country in countries:
            node = CountryNode(country, date)
            print(f"adding country: {node}")
            G.add_node(node)
            nodes_as_added[node.full_name] = node

    # Create edges between countries on consecutive dates
    # todo fix this this is horrible
    days_of_year = sorted([date_to_day_of_year(key) for key in countries_by_date.keys()])
    print(days_of_year)

    for i in range(len(days_of_year)-1):
        current_day = days_of_year[i]
        current_date = day_of_year_to_date(current_day)
        next_day = days_of_year[i+1]
        next_date = day_of_year_to_date(next_day)
        for current_country in countries_by_date[current_date]:
            for next_country in countries_by_date[next_date]:
                current_node = nodes_as_added[CountryNode.full_name(current_date, current_country)]
                next_node = nodes_as_added[CountryNode.full_name(next_date, next_country)]
                G.add_edge(current_node, next_node)

    # Add start and end nodes
    start_node = CountryNode("START", "STR-00", is_start=True)
    end_node = CountryNode("END", "END-99", is_end=True)
    G.add_node(start_node)
    G.add_node(end_node)

    # Connect start node to all countries on the first date
    first_date = day_of_year_to_date(days_of_year[0])
    for country in countries_by_date[first_date]:
        country_node = nodes_as_added[CountryNode.full_name(first_date, country)]
        G.add_edge(start_node, country_node)

    # Connect all countries on the last date to the end node
    last_date = day_of_year_to_date(days_of_year[-1])
    for country in countries_by_date[last_date]:
        country_node = nodes_as_added[CountryNode.full_name(last_date, country)]
        G.add_edge(country_node, end_node)

    return G


# Think the easy approach is to:
# - give each node the name MMM-DD-<CountryName>
# - add all those 


# date helper

from datetime import datetime, timedelta

def date_to_day_of_year(date_str):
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
def day_of_year_to_date(day_of_year):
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