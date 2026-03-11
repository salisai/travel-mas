from google.adk.agents import SequentialAgent, ParallelAgent, LoopAgent
from src.agents import flight_agent, hotel_agent, explorer_agent, trip_planner

# Parallel: get the flight and hotel options at the same time
booking_phase = ParallelAgent(
    name="BookingPhase",
    agents=[flight_agent, hotel_agent],
    description="Finds flights and hotels concurrently to save time.",
)

# Sequential: after booking, we plan some fun stuff
planning_phase = SequentialAgent(
    name="PlanningPhase",
    agents=[booking_phase, explorer_agent, trip_planner],
    description="The full flow: Booking -> Plan Fun Sights -> Trip Planner Review.",
)


# the critique loop: if the trip planner finds budget issues, we loop back to booking
def budget_check_condition(session):
    state = getattr(session, "state", None)
    if state is None:
        return True

    spend = getattr(state, "spend_so_far", None)
    total = getattr(state, "total_budget", None)

    if spend is None or total is None:
        return True

    return not (spend > total)


final_orchestrator = LoopAgent(
    name="FinalOrchestrator",
    sub_agent=planning_phase,
    max_iterations=3,
)