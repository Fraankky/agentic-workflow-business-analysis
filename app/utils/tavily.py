from dotenv import load_dotenv
from tavily.tavily import TavilyClient
import os


load_dotenv()

tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))