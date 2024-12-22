import networkx as nx

# graph must be a dag
def find_longest_overall(graph: nx.DiGraph):
    longest_path =  nx.dag_longest_path(graph)

    print(longest_path)

    return longest_path