from geopy.distance import geodesic

def is_within_distance(lat1, lon1, lat2, lon2, max_km):
    return geodesic((lat1, lon1), (lat2, lon2)).km <= max_km
