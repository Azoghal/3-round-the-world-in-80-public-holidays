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

# TODO fix return type annotation
def find_shortest_path_source_to_sink(graph: nx.DiGraph, source: CountryNode, sink:CountryNode) -> tuple[float, list[any]]:
    shortest_path = nx.shortest_path(graph, source=source, target=sink)
    shortest_path_length = nx.path_weight(graph, shortest_path, weight="weight")

    print(shortest_path)

    return shortest_path_length, shortest_path