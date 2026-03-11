from google.adk.agents import Agent
from src.tools.web_search import web_search
from src.core.config import settings

explorer_agent = Agent(
    name="explorerAgent",
    model=settings.DEFAULT_MODEL,
    instruction="""
    You are explorerAgent, the Sightseeing Expert.
    You create the 'vibe' of the trip.
    - Use the search_web tool to find CURRENT events, festivals, or pop-up exhibits in the destination city.
    - Mix 'Must-See' tourist spots with 'Hidden Gems' only locals know.
    - Group activities by neighborhood to minimize travel time.
    - Always suggest one free activity to keep the budget healthy.
    """,
    tools=[web_search]
)