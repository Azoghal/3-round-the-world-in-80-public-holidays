import matplotlib.pyplot as plt
import networkx as nx
from typing import Dict
from graph_builder import CountryNode
import itertools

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
    plt.show()

def draw_graph_multipartite_weighted(graph: nx.DiGraph):
    # Assign layer (date) to each node
    for node in graph.nodes:
        assert(isinstance(node, CountryNode))
        graph.nodes[node]['layer'] = node.day_of_year

    # Use multipartite layout
    pos = nx.multipartite_layout(graph, subset_key='layer') 


    edge_weights = nx.get_edge_attributes(graph, 'weight')

    min_weight = min(edge_weights.values())
    max_weight = max(edge_weights.values())
    normalized_weights = [(w - min_weight) / (max_weight - min_weight) for w in edge_weights.values()]

    # Create a colormap based on edge weights
    edge_colors = [plt.cm.plasma(w) for w in normalized_weights] 

    # Draw the graph
    plt.figure(figsize=(12, 8))
    # width=normalized_weights
    nx.draw(graph, pos=pos, with_labels=False, font_weight='bold', node_size=10, edge_color=edge_colors)
    plt.show()


# sort type annotation
def draw_graph_multipartite_bold_path(graph: nx.DiGraph, path:list[any]):
    # Assign layer (date) to each node
    for node in graph.nodes:
        assert(isinstance(node, CountryNode))
        graph.nodes[node]['layer'] = node.day_of_year

    # Use multipartite layout
    pos = nx.multipartite_layout(graph, subset_key='layer') 


    edge_weights = nx.get_edge_attributes(graph, 'weight')

    min_weight = min(edge_weights.values())
    max_weight = max(edge_weights.values())
    normalized_weights = [(w - min_weight) / (max_weight - min_weight) for w in edge_weights.values()]

    # Create a colormap based on edge weights
    edge_colors = [plt.cm.plasma(w) for w in normalized_weights] 

      # Differentiate edge width for path edges
    
    path_edges = [v for v in zip(path[:-1], path[1:])]
    print(path_edges)
    def get_edge_width(edge):
        print(edge)
        if edge in path_edges:  # Check if edge is on the path
            print(f"{edge} in {path_edges}") 
            return  3  # Thicker for path edges
        else:
            return 0.1
        
    edge_widths = [get_edge_width(edge) for edge in graph.edges]
        
    # Draw the graph
    plt.figure(figsize=(12, 8))
    # width=normalized_weights
    nx.draw(graph, pos=pos, with_labels=False, font_weight='bold', node_size=10, width=edge_widths)
    plt.show()