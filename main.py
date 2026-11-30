import os 
import certifi

import requests

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain_community.tools.tavily_search import TavilySearchResults


from langchain.agents import (
    create_react_agent,
    AgentExecutor
)
from langchain import hub   

#===================================================
# LOAD ENV VARIABLES
#===================================================


os.environ["SSL_CERT_FILE"] = certifi.where()
load_dotenv()

OPEN_API_KEY = os.getenv("EURI_API_KEY")
EURI_API_KEY = os.getenv("EURI_BASE_URL")
EURI_MODEL = os.getenv("EURI_MODEL")

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")


#===================================================
#
#===================================================


#===================================================
#
#===================================================

#===================================================
#
#===================================================

#===================================================
#
#===================================================