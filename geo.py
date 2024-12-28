# we need to produce an adjacency matrix

import parse
from geopy.geocoders import Nominatim
from geopy.distance import geodesic
import pickle

def create_distance_matrix(country_set, filename:str):

    geo = Nominatim(user_agent="azoghal/round-the-world")

    distances = {}
    locations = {}
    
    for country in country_set:
        try:
            print(f"requesting location for {country}")
            location = geo.geocode(f"{country}", timeout=None)
            locations[country] = location
            distances[country] = {}
        except Exception as e:
            print(f"An error occurred finding location for {country}: {e}")

    for start in country_set:
        for end in country_set:
            if start == end:
                distances[start][end] = 0
                distances[end][start] = 0
            if end in distances[start]:
                continue
            print(f"calculating distance {start}->{end}",end="")
            distance = distance_countries(locations[start], locations[end])
            print(f": {distance}")
            distances[start][end] = distance
            distances[end][start] = distance

    print("writing to file")
    write_distance_matrix(filename+".pkl", distances)
    print("complete")

    return distances

def distance_countries(loc1, loc2):
    return geodesic((loc1.latitude, loc1.longitude), (loc2.latitude, loc2.longitude)).kilometers

def write_distance_matrix(filepath: str, distances):
    if not filepath.endswith(".pkl"):
        print(f"destination filepath {filepath} does not have pkl extension")
        filepath = filepath + ".pkl"
    # Save the distance matrix to a file using pickle
    with open(filepath, "wb") as f:
        pickle.dump(distances, f)

def load_distance_matrix(filepath:str):
    if not filepath.endswith(".pkl"):
        print(f"source filepath {filepath} not .pkl when expected")
    try:
        with open(filepath, "rb") as f:
            distances = pickle.load(f)
        return distances
    except FileNotFoundError:
        print(f"File '{filepath}' not found")
        return None