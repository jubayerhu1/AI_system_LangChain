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

EURI_API_KEY = os.getenv("EURI_API_KEY")
EURI_BASE_URL = os.getenv("EURI_BASE_URL")
EURI_MODEL = os.getenv("EURI_MODEL")

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")


#===================================================
# SEARCH TOOL
#===================================================

search_tool = TavilySearchResults(max_results=2)

#===================================================
#
#===================================================

@tool
def get_weather_data(city: str)-> str:
    """
    Fetch current weather iformation for a city.
    """

    url = (
        f"https://api.eatherstack.com/current?"
        f"access_key={WEATHER_API_KEY}&query ={city}"
    )

    response = requests.get(url)
    data =response.json()

    if "current" not in data:
        return f"Could not fetch eather data for {city}"

    
    return (
        f"City: {city}\n"
        f"Temperature: {data['current']['temperature']}°C\n"
        f"Weather: {data['current']['weather_descriptions'][0]}\n"
        f"Humidity: {data['current']['humidity']}%"
    )
#===================================================
# LLM
#===================================================
llm =ChatOpenAI(
    #model = EURI_MODEL,
    model = "gpt-4.1",
    api_key = EURI_API_KEY,
    base_url = EURI_BASE_URL,
    temperature = 0,

)



#===================================================
#   PROMPT
#===================================================

prompt = hub.pull("hwchase17/react")


#===================================================
#   TOOLS
#===================================================
tools = [
    search_tool,
    get_weather_data
]


#===================================================
# CREAT AGENT
#===================================================
agent = create_react_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
 )



#===================================================
#   EXECUTOR
#===================================================
agent_Executor= AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True
)

#===================================================
#   RUN
#===================================================

response = agent_Executor.invoke({
    "input" : (
        "Find the capital of India"
        "and then find its current weather."
    )

})

print("\n=================================================")
print("FINAL OUTPUT")
print("\n =================================================")


print(response['output'])

#===================================================
#
#===================================================