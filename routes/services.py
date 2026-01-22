import requests
from django.conf import settings
import pandas as pd
import os

def get_route(start, end):
    url = "https://api.openrouteservice.org/v2/directions/driving-car"
    
    headers = {
        "Authorization": settings.ORS_API_KEY
    }
    
    params = {
        "start": start,
        "end": end
    }

    response = requests.get(url, headers=headers, params=params)

    if response.status_code != 200:
        return {"error": "Failed to fetch route from OpenRouteService"}

    return response.json()


def load_fuel_prices():
    file_path = os.path.join(os.path.dirname(__file__), "fuel_prices.csv")
    df = pd.read_csv(file_path)
    return df

def calculate_fuel_cost(route_data):
    # Get distance in meters
    distance_meters = route_data["features"][0]["properties"]["segments"][0]["distance"]

    # Convert meters to miles
    distance_miles = distance_meters * 0.000621371

    # Fuel calculation
    miles_per_gallon = 10
    fuel_needed = distance_miles / miles_per_gallon

    df = load_fuel_prices()

    # Use average fuel price for now
    avg_price = df["Retail Price"].mean()

    total_cost = fuel_needed * avg_price

    return {
    "distance_miles": round(float(distance_miles), 2),
    "fuel_needed_gallons": round(float(fuel_needed), 2),
    "average_price_per_gallon": round(float(avg_price), 2),
    "total_fuel_cost": round(float(total_cost), 2)
}



import math

def get_optimal_fuel_stops(route_data):
    distance_meters = route_data["features"][0]["properties"]["segments"][0]["distance"]
    distance_miles = distance_meters * 0.000621371

    max_range = 500  # miles
    num_stops = math.floor(distance_miles / max_range)

    df = load_fuel_prices()
    cheapest_stations = df.sort_values("Retail Price").head(max(1, num_stops))

    stops = []
    for _, row in cheapest_stations.iterrows():
        stops.append({
            "station_name": row["Truckstop Name"],
            "price": float(row["Retail Price"])
        })

    return stops

