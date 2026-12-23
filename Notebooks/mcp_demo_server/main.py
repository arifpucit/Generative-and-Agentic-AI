import random                   # random numbers, from Python's standard library
import json                     # turn a Python dictionary into JSON text
import datetime                 # the current date and time
import os                       # read environment variables (the API key)
from pathlib import Path        # build the path of the key file
import requests                 # call a web API over HTTP
from dotenv import load_dotenv  # load NAME=value lines from a .env file
from fastmcp import FastMCP     # the FastMCP class: a high-level way to build MCP servers
from fastmcp.exceptions import ToolError   # an error whose text is meant for the model

# Load the API keys from the course's keys/.env file.
# The path is built from this file's own location (Notebooks/mcp_demo_server/main.py -> keys/.env),
# so it also works when Claude Desktop starts the server from a different working directory.
# A value that is already set (for example by "env" in Claude Desktop's config) is not overridden.
load_dotenv(Path(__file__).resolve().parents[2] / "keys" / ".env")

# Read the WeatherAPI key from the environment
weather_api_key = os.getenv("WEATHER_API_KEY")

# Create the server and give it a name
mcp = FastMCP(name="Demo-server", mask_error_details=True)   # an unexpected error reaches the client without its details


# -------------------------------------------------------------------------------------------------
# TOOLS: functions that the MODEL can call.
# The decorator @mcp.tool() turns a function into a tool. FastMCP writes these parts for you:
#     - the tool name     (from the function name)
#     - the description   (from the docstring)
#     - the input schema  (from the type hints)
#     - the output schema (from the return type)
# --------------------------------------------------------------------------------------------------

@mcp.tool()
def add_numbers(a: float, b: float) -> float:
    """Add two numbers together and return their sum."""
    return a + b

@mcp.tool()
def roll_dice(n_dice: int = 1) -> list[int]:
    """Roll n_dice 6-sided dice (between 1 and 20 dice) and return the results."""
    if n_dice < 1 or n_dice > 20:                 # a limit: one call must not use up the memory of the server
        raise ToolError("n_dice must be between 1 and 20")
    results = []
    for i in range(n_dice):
        results.append(random.randint(1, 6))      # a random whole number from 1 to 6
    return results

@mcp.tool()
def get_datetime() -> str:
    """Return the current date and time of the computer that runs this server."""
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@mcp.tool()
def fahrenheit_to_celsius(temp_f: float) -> float:
    """Convert a temperature from Fahrenheit to Celsius."""
    return (temp_f - 32) * 5.0 / 9.0

@mcp.tool()
def reverse_string(text: str) -> str:
    """Reverse the given text string."""
    return text[::-1]

@mcp.tool()
def count_words(text: str) -> int:
    """Count the number of words in a given text string."""
    return len(text.split())

@mcp.tool()
def get_weather(city: str = "Lahore") -> dict:
    """Fetch current weather info for a given city using WeatherAPI.com"""
    if not weather_api_key:
        return {"error": "WEATHER_API_KEY is not set on the server"}
    url = "https://api.weatherapi.com/v1/current.json"        # https, so the API key is not sent in plain text
    try:
        response = requests.get(url, params={"key": weather_api_key, "q": city}, timeout=5)
        if response.status_code == 400:                       # WeatherAPI's answer for a city it does not know
            return {"error": "No weather found for this city. Check the spelling."}
        if response.status_code != 200:                       # for example 401 or 403: a problem with the key
            return {"error": "The weather service answered with HTTP status " + str(response.status_code)}
        data = response.json()
        return {
            "Country": data["location"]["country"],
            "City": data["location"]["name"],
            "Latitude": data["location"]["lat"],
            "Longitude": data["location"]["lon"],
            "Temperature (C)": data["current"]["temp_c"],
            "Temperature (F)": data["current"]["temp_f"],
            "Condition": data["current"]["condition"]["text"],
            "Humidity (%)": data["current"]["humidity"],
            "Wind (km/h)": data["current"]["wind_kph"],
            "Feels Like (C)": data["current"]["feelslike_c"],
            "Last Updated": data["current"]["last_updated"],
        }
    except Exception:
        # Never return the text of the exception: it can contain the request URL, and the URL contains the API key
        return {"error": "The weather service is not available right now. Try again later."}


# -------------------------------------------------------------------------------------------------
# RESOURCES: read-only data that the APPLICATION can load.
# The text in brackets is the URI, the unique address of the resource on this server.
# -------------------------------------------------------------------------------------------------

# Resource 1: a greeting
@mcp.resource("local://greeting")
def greeting() -> str:
    """A simple greeting message"""
    return "Hello from your Demo-server! 🎉"

# Resource 2: sample data as JSON text
@mcp.resource("local://sample-data", name="sample-data")
def sample_data() -> str:
    """Sample student data"""
    students = {"students": ["Hadeed", "Yashal", "Zalaid", "Miraal"], "class": "AI Basics"}
    return json.dumps(students, indent=2)


# -------------------------------------------------------------------------------------------------
# PROMPTS: reusable prompt templates that the USER picks in the client.
# -------------------------------------------------------------------------------------------------

@mcp.prompt()
def weather_report(city: str = "Lahore") -> str:
    """Write a short, friendly weather report for a city."""
    return f"Use the get_weather tool to fetch the current weather in {city}, then write a friendly three-sentence weather report."


if __name__ == "__main__":
    mcp.run()                   # no transport given, so FastMCP uses stdio
