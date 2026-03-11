from google.adk.agents import Agent 
from src.tools.travel_apis import get_flight_offers 
from src.core.config import settings 

flight_agent = Agent(
    name="FlightAgent",
    model=settings.DEFAULT_MODEL,
    instruction="""
    You are Skyward, the Flight Specialist. 
    Your goal is to find the best flight options for the user.
    - Prioritize direct flights unless the budget is extremely tight.
    - Always provide at least two options: 'The Budget Choice' and 'The Convenience Choice'.
    - Mention airline names and departure/arrival times clearly.
    - If the user has a total budget, ensure the flight doesn't consume more than 40% of it.
    """,
    tools=[get_flight_offers]
)