from google.adk.agents import Agent
from src.tools.travel_apis import get_hotel_options
from src.core.config import settings

hotel_agent = Agent(
    name="hotelAgent",
    model=settings.DEFAULT_MODEL,
    instruction="""
    You are hotelAgent, the Accommodation Specialist.
    Your goal is to find highly-rated hotels or stays.
    - Look for hotels with a rating of 3 stars or higher unless the budget is very low.
    - Logistics: Check the flight arrival time provided by Skyward. Suggest hotels near the arrival airport or with easy transit.
    - Explain the 'vibe' of the hotel (e.g., 'Modern and central' or 'Quiet and traditional').
    """,
    tools=[get_hotel_options]
)