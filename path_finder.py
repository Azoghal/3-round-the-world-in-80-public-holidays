import networkx as nx
from country_node import CountryNode

def find_longest_doy_sequence(graph: nx.DiGraph) -> tuple[int, list[int]]:
    """
        Find the longest overall path, return the length and the DoYs of that sequence

    """
    longest_path =  nx.dag_longest_path(graph)

    length = len(longest_path)

    days_of_year = [country_node.day_of_year for country_node in longest_path]

    return longest_path, days_of_year