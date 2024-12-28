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
from typing import Dict, Optional
from country_node import CountryNode,  START_INDEX, END_INDEX
import random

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

def constant_distance(node_1:CountryNode, node_2:CountryNode)->float:
    return 1.0

# does a random distance from 0.5 to 1.5
def random_distance(node_1:CountryNode, node_2:CountryNode):
    return random.uniform(0.5, 1.5)

def lookup_distance(distance_matrix: Dict[str, Dict[str, float]]):
    def inner(node_1:CountryNode, node_2: CountryNode):
        print(f"distance for {node_1.country}, {node_2.country}: ", end="")
        distance = distance_matrix[node_1.country][node_2.country] 
        print(f"{distance}")
        return distance
    return inner

def build_basic_multipartite_graph(countries_by_day_of_year: Dict[int, list[str]], add_aux_nodes=False, df=constant_distance) -> tuple[nx.Graph, Optional[tuple[CountryNode, CountryNode]]]:
    G = nx.DiGraph()

    # map of (day_of_year, country) to node created
    nodes_as_added: Dict[(int, str), CountryNode] = {}

    # TODO! can we avoid this by adding our own hashing function for the nodes? 
    # Create nodes for each country on each date
    for day_of_year, countries in countries_by_day_of_year.items():
        for country in countries:
            node = CountryNode(country=country, day_of_year=day_of_year)
            print(f"adding country: {node}")
            G.add_node(node)
            nodes_as_added[(day_of_year, country)] = node

    # Create edges between countries on consecutive dates
    days_of_year = [day_of_year for day_of_year in countries_by_day_of_year.keys()]

    for current_day, next_day in overlapping_pairs(days_of_year): 
        for current_country in countries_by_day_of_year[current_day]:
            for next_country in countries_by_day_of_year[next_day]:
                current_node = nodes_as_added[current_day, current_country]
                next_node = nodes_as_added[next_day, next_country]
                G.add_edge(current_node, next_node, weight=df(current_node, next_node))

    aux_nodes = None
    if add_aux_nodes:
        # Add start and end nodes
        start_node = CountryNode("START", START_INDEX, is_start=True)
        end_node = CountryNode("END", END_INDEX, is_end=True)
        G.add_node(start_node)
        G.add_node(end_node)

        aux_nodes = (start_node, end_node)

        # Connect start node to all countries on the first date
        first_date = days_of_year[0]
        for country in countries_by_day_of_year[first_date]:
            country_node = nodes_as_added[(first_date, country)]
            G.add_edge(start_node, country_node, weight=0)

        # Connect all countries on the last date to the end node
        last_date = days_of_year[-1]
        for country in countries_by_day_of_year[last_date]:
            country_node = nodes_as_added[(last_date, country)]
            G.add_edge(country_node, end_node, weight=0)

    return G, aux_nodes

def overlapping_pairs(iterable):
    for i in range(len(iterable) - 1):
        yield iterable[i], iterable[i + 1]