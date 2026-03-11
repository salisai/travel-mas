import random
from datetime import datetime


def get_flight_offers(destination: str, departure_date: str):
    """
    Simulates a flight search API. Returns a list of available flights 
    with airline names, times, and budget-friendly prices.
    """
    # Logic to create realistic mock data
    airlines = ["SkyBlue Air", "Global Connect", "BudgetFly"]
    offers = []
    for i in range(3):
        price = random.randint(300, 800)
        offers.append({
            "airline": random.choice(airlines),
            "destination": destination,
            "departure": f"{departure_date} 08:00 AM",
            "arrival": f"{departure_date} 04:00 PM",
            "price": price,
            "currency": "USD"
        })
    return f"Flight options for {destination}: {offers}"



def get_hotel_options(location: str, stars: int = 3):
    """
    Simulates a hotel booking API. Searches for hotels in a specific 
    location based on star rating.
    """
    hotels = [
        {"name": "The Grand Stay", "price_per_night": 150, "rating": 4},
        {"name": "Urban Pods", "price_per_night": 65, "rating": 3},
        {"name": "Business Elite", "price_per_night": 110, "rating": 4}
    ]
    # Filter based on "stars" input
    filtered = [h for h in hotels if h['rating'] >= stars]
    return f"Available hotels in {location}: {filtered}"