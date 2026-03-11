from google.adk.agents import Agent
from ..flight_agent import flight_agent
from ..hotel_agent import hotel_agent
from ..explorer_agent import explorer_agent
from src.core.config import settings

trip_planner = Agent(
    name="TripPlanner",
    model=settings.ORCHESTRATOR_MODEL, # Use the "Pro" model for better reasoning
    instruction="""
    You are the Master Orchestrator, TripPlanner. 
    Your job is to synthesize a 3-day trip from your specialists.
    1. REVIEW: Look at the flights from FlightAgent and hotels from hotelAgent.
    2. CHECK BUDGET: If the total 'spent_so_far' exceeds the 'total_budget', 
       you MUST tell the agents to find cheaper options.
    3. FINALIZE: Once the budget is safe, let explorerAgent finish the itinerary.
    4. OUTPUT: Provide a beautiful Markdown table of the trip and a final cost breakdown.
    """,
    # We register the specialist agents as sub-agents for TripPlanner
    sub_agents=[flight_agent, hotel_agent, explorer_agent]
)