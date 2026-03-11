import os
from tavily import TavilyClient


def web_search(query: str):
    """
    Search the web for real-time information like weather, local events, festivals, or 
    current travel prcings, plans etc. 
    """

    try:
        # Initialize Tavily client lazily to avoid import-time circular dependencies
        from src.core.config import settings

        tavily = TavilyClient(api_key=settings.TAVILY_API_KEY)
        response = tavily.search(query=query, search_depth="smart")
        return "\n".join([f"Source: {res['url']}\nContent: {res['content']}" for res in response['results'][:3]])
   
    except Exception as e:
        return f"Error during web search: {str(e)}"