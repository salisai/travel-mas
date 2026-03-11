# Celestial Travel Suite

A multi-agent travel planning system built with the Google Agent Development Kit (ADK). This system utilizes a hierarchical structure where a lead orchestrator manages specialist agents for flights, hotels, and sightseeing to create a cohesive 3-day itinerary.

---

## Project Architecture

The system is organized into specialized components to ensure scalability and separation of concerns:

* **TripPlanner (Orchestrator):** The root agent that coordinates the workflow, reviews specialist outputs, and enforces budget constraints.
* **FlightAgent (Flight Agent):** Specialized in finding travel routes and managing flight logistics.
* **hotelAgent (Hotel Agent):** Focuses on accommodation based on travel schedules.
* **explorerAgent (Sightseeing Agent):** Uses web search to find current events and local attractions.

---

## Prerequisites

* Python 3.10 or higher
* `uv` (fast Python package manager)
* Google AI Studio API Key (Gemini)
* Tavily API Key (for web search capabilities)

---

## Environment Setup

1. **Clone the directory and enter the project root:**
```bash
cd travel-agent-system

```


2. **Create and sync the environment using uv:**
```bash
uv sync

```


3. **Configure Environment Variables:**
Create a `.env` file in the root directory and add your credentials:
```text
GOOGLE_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
GOOGLE_GENAI_USE_VERTEXAI=FALSE

```



---

## Data Integration

### Mock Providers

By default, this project uses simulated data providers located in `src/tools/travel_apis.py`. These functions return randomized flight and hotel data to allow for logic testing and agent reasoning without incurring costs from commercial travel APIs.

### Connecting Real APIs

To transition to a production environment, replace the logic inside `src/tools/travel_apis.py` with HTTP requests to live services:

* **Flights:** Integration with Amadeus, Skyscanner, or Duffel APIs.
* **Hotels:** Integration with Booking.com or Expedia APIs.

---

## Running the Project

### Terminal Execution

To run a standard trip planning request through the command line:

```bash
uv run python src/main.py

```

### Visual Agent Trace (ADK Web UI)

To inspect the internal reasoning, tool calls, and communication between agents in a browser-based interface:

```bash
uv run adk web src/agents

```

Navigate to `http://localhost:8000` to interact with the agents individually or as a system.

---

## Project Structure

* `src/core/`: Contains the engine initialization, shared state schemas, and configuration.
* `src/agents/`: Individual directories for each agent containing their specific instructions and logic.
* `src/tools/`: Python functions that provide agents with external capabilities (Search, Math, API calls).
* `src/memory/`: Reserved for future implementation of persistent user preference storage.

---

