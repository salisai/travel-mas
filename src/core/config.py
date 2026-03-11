import os 
from pathlib import Path 
from dotenv import load_dotenv

load_dotenv()

class Settings: 
    PROJECT_NAME: str = "Travel Planner"
    BASE_DIR: Path = Path(__file__).resolve().parent.parent.parent

    GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY")
    TAVILY_API_KEY: str = os.getenv("TAVILY_API_KEY")

    DEFAULT_MODEL: str = "gemini-1.5-flash"
    ORCHESTRATOR_MODEL: str = "gemini-1.5-pro"#for planning

    #validation 
    @property
    def is_configured(self) -> bool: 
        return bool(self.GOOGLE_API_KEY)


settings = Settings()