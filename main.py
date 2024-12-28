# Hello old friend, it's been a while since i wrote any python

# Things we need to do:
# 
# Parse the public holiday files
#   - remove any countries I don't believe in (a joke, but we'll try to keep out of micronations and unrecognised places if possible)
#   - eventually producing a graph with a node for each country for each day of the year that is a public holiday
#   - and at first with edges between all nodes in adjacent dates
#   

# %%

import parse
import graph_builder
import graph_drawer
import path_finder
import geo

def main():
    # Example usage:
    filename = "public_holidays_small"  # Replace with your file path
    source_filename = filename+".txt"
    distances_filename = filename+"_distances.pkl"
    countries_by_date, country_set = parse.parse_country_data(source_filename)

    # sanity check that the map is sensible
    # query_date=input("What date would you like to check? (MMM-DD) ")
    # if query_date != "" and query_date != "n":
    #     print(f"Holidays: {countries_by_date[query_date.lower()]}")

    # do what we actually want to do
    graph, _ = graph_builder.build_basic_multipartite_graph(countries_by_date)

    print(f"node count: {graph.number_of_nodes()}")
    print(f"edge count: {graph.number_of_edges()}")

    # build an unweighted multipartite graph where each layer is fully connected with it's neighbour layers
    # edges represent that it's possible to travel and end up in a country that's got a public holiday
    # on the next day
    # graph_drawer.draw_graph_multipartite(graph)

    length, path_doys = path_finder.find_longest_doy_sequence(graph)
    
    print("hopefully foind you the longest path")

    print(f"path length: {length}")

    print(f"path days: {path_doys}")

    print(f"starting: {path_doys[0]}\nending: {path_doys[:-1]}")

    # now we have the longest day sequence, we can build a different weighted dag to find
    # the shortest route for that sequence

    subgraph_countries_by_date =  {doy: countries for doy, countries in countries_by_date.items() if doy in path_doys}

    distance_matrix = geo.load_distance_matrix(distances_filename)
    if distance_matrix is None:
        # file not found
        print(f"distances file not found, creating")
        distance_matrix = geo.create_distance_matrix(country_set, distances_filename)

    lookup_df = graph_builder.lookup_distance(distance_matrix)

    # todo do it from distances
    subgraph, aux_nodes = graph_builder.build_basic_multipartite_graph(subgraph_countries_by_date, add_aux_nodes=True, df=lookup_df)

    if aux_nodes is None:
        print("expected aux nodes")
        return
    
    source, sink = aux_nodes
    graph_drawer.draw_graph_multipartite(subgraph)

    graph_drawer.draw_graph_multipartite_weighted(subgraph)

    # find the minimum path

    shortest_path_length, shortest_path_nodes = path_finder.find_shortest_path_source_to_sink(subgraph, source=source, sink=sink)

    print(f"found shortest path of length {shortest_path_length}")
    print(f"path: {shortest_path_nodes}")

    graph_drawer.draw_graph_multipartite_bold_path(subgraph, shortest_path_nodes)


if __name__ == "__main__":
    main()

# %%
