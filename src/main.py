import asyncio 
import logging 
from src.core.config import settings 
from src.core.engine import final_orchestrator
from google.adk.runners import InMemoryRunner

logging.basicConfig(
    level=logging.INFO, 
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)


async def start_trip_planner():
    runner = InMemoryRunner(agent=final_orchestrator)

    user_query = "Plan a 3-day business + leisure trip to Tokyo for 2 people. Budget friendly. "

    #create a unique session and run the agentic workflow 
    try: 
        print(f"User: {user_query}\n")
        print("🤖 System is thinking (this may take a moment)...")

        response = await runner.run_async(user_query)

        print("\n" + "="*50)
        print("🌟 YOUR CELESTIAL ITINERARY 🌟")
        print("="*50 + "\n")
        print(response.text)

    except Exception as e:
        logging.error(f"An error occurred: {e}")
        print("Sorry, something went wrong while planning your trip. Please try again later.")


if __name__ == "__main__":
    asyncio.run(start_trip_planner())