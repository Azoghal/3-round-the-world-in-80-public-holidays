import matplotlib.pyplot as plt
import networkx as nx
from typing import Dict
from graph_builder import CountryNode

def test_draw():
    G = nx.petersen_graph()
    subax1 = plt.subplot(121)
    nx.draw(G, with_labels=True, font_weight='bold')
    subax2 = plt.subplot(122)
    nx.draw_shell(G, nlist=[range(5, 10), range(5)], with_labels=True, font_weight='bold')

def draw_graph_simple(graph: nx.Graph):
    subax1 = plt.subplot()
    nx.draw(graph, with_labels=True, font_weight='bold')

def draw_graph_multipartite(graph):
    """
    Draws the graph using networkx's multipartite layout.

    Args:
        graph (nx.Graph): The graph to be drawn.
    """

    # Assign layer (date) to each node
    for node in graph.nodes:
        assert(isinstance(node, CountryNode))
        graph.nodes[node]['layer'] = node.date_index

    # Use multipartite layout
    pos = nx.multipartite_layout(graph, subset_key='layer') 

    # Draw the graph
    plt.figure(figsize=(12, 8))
    nx.draw(graph, pos=pos, with_labels=True, font_weight='bold', node_size=500)
    # TODO add the dates below each row
    plt.show()

def draw_years_holidays(graph: nx.Graph):
    # this needs to draw all Jan-01 countries in a vertical line
    # and then all Jan-02 countries in the next vertical line
    return None