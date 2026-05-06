import os
from tavily import TavilyClient
from dotenv import load_dotenv

# load env
load_dotenv()

def calculator_tool(expression: str):
    try:
        return str(eval(expression))
    except:
        return "Error"

api_key = os.getenv("TAVILY_API_KEY")

tavily = None
if api_key:
    try:
        tavily = TavilyClient(api_key=api_key)
    except:
        tavily = None


def web_search_tool(query: str):
    if not tavily:
        return None

    try:
        response = tavily.search(query=query, max_results=2)

        if response and "results" in response:
            content = response["results"][0].get("content", "")
            if content and len(content) > 40:
                return content

        # retry
        response = tavily.search(query=f"who is {query}", max_results=2)
        if response and "results" in response:
            return response["results"][0].get("content", "")

        return None

    except:
        return None