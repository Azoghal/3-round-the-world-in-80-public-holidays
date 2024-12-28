# we need to produce an adjacency matrix

import parse
from geopy.geocoders import Nominatim
from geopy.distance import geodesic
import pickle

def main():
    filepath="public_holidays_small.txt"
    _, country_set = parse.parse_country_data(filepath)

    print(f"the countries {country_set}")

    geo = Nominatim(user_agent="azoghal/round-the-world")

    distances = {}
    
    for country in country_set:
        distances[country] = {}

    for start in country_set:
        for end in country_set:
            if start == end:
                distances[start][end] = 0
                distances[end][start] = 0
            if end in distances[start]:
                continue
            distance = distance_countries(geo, start, end)
            distances[start][end] = distance
            distances[end][start] = distance

    print(f"{distances}")

    print("writing to file")

    write_distance_matrix(distances)

    print("loading distances again")

    loaded_distances = load_distance_matrix()

    print("loaded distances")

    print(loaded_distances)

    
def distance_countries(geo, country_one, country_two):
    print(f"requesting distance {country_one}->{country_two}")
    try:
        loc1 = geo.geocode(f"{country_one}", timeout=None)
        loc2 = geo.geocode(f"{country_two}", timeout=None)

        if loc1 and loc2:
            return geodesic((loc1.latitude, loc1.longitude), (loc2.latitude, loc2.longitude)).kilometers
        else:
            print(f"Could not find locations for {country_one} or {country_two}")
            return None

    except Exception as e:
        print(f"An error occurred: {e}")
        return None
    


def write_distance_matrix(distances, filename="country_distances.pkl"):
    # Save the distance matrix to a file using pickle
    with open(filename, "wb") as f:
        pickle.dump(distances, f)

def load_distance_matrix(filename="country_distances.pkl"):
    try:
        with open(filename, "rb") as f:
            distances = pickle.load(f)
        return distances
    except FileNotFoundError:
        print(f"File '{filename}' not found")
        return None

main()