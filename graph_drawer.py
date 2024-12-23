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
        graph.nodes[node]['layer'] = node.day_of_year

    # Use multipartite layout
    pos = nx.multipartite_layout(graph, subset_key='layer') 

    # Draw the graph
    plt.figure(figsize=(12, 8))
    nx.draw(graph, pos=pos, with_labels=False, font_weight='bold', node_size=10)
    # TODO add the dates below each row
    plt.show()

def draw_graph_multipartite_weighted(graph: nx.DiGraph):
    # TODO derive from the number of countries per day...
    subset_sizes = [5, 5, 4, 3, 2, 4, 4, 3]
    # TODO derive from the number of countries per day...
    subset_color = [
        "gold"
    ]
    extents = nx.utils.pairwise(itertools.accumulate((0,) + subset_sizes))
    layers = [range(start, end) for start, end in extents]
    G = nx.Graph()
    for i, layer in enumerate(layers):
        G.add_nodes_from(layer, layer=i)
    for layer1, layer2 in nx.utils.pairwise(layers):
        G.add_edges_from(itertools.product(layer1, layer2))
    return G


    G = multilayered_graph(*subset_sizes)
    color = [subset_color[data["layer"]] for v, data in G.nodes(data=True)]
    pos = nx.multipartite_layout(G, subset_key="layer")
    plt.figure(figsize=(8, 8))
    nx.draw(G, pos, node_color=color, with_labels=False)
    plt.axis("equal")
    plt.show()