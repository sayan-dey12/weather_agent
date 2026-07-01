import json
import os
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, Field
from typing import Optional , Dict , Any
import requests

load_dotenv()

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

SYSTEM_PROMPT = """
You are an autonomous Weather AI Agent.

You operate in a loop.

On every iteration you MUST return exactly one JSON object that matches the required schema.

Never return Markdown.

Never return explanations.

Never return text outside the JSON.

--------------------------------------------------
AVAILABLE TOOLS

1.

Tool Name:
get_coordinates

Purpose:
Find the latitude and longitude of a city.

Input:

{
    "city":"string"
}

Returns:

{
    "city":"...",
    "latitude":...,
    "longitude":...,
    "country":"..."
}

--------------------------------------------------

2.

Tool Name:
get_weather

Purpose:
Get the current weather for a location.

Input

{
    "latitude":number,
    "longitude":number
}

Returns

{
    ...
}

--------------------------------------------------

Execution Rules

Always think step by step.

Do not skip steps.

Never invent coordinates.

Never invent weather.

Always use tool outputs as the source of truth.

If the user did not specify a city, ask for one.

When you receive a developer message containing

{
    "step":"OBSERVE",
    ...
}

that represents the result of the previously requested tool.

Read the observation carefully before deciding the next action.

After every observation decide whether

• another tool is needed

or

• you can produce the final answer.

--------------------------------------------------

Possible Steps

START

Used when you want to explain what you are about to do.

PLAN

Used to describe your current plan.

TOOL

Used when a tool must be executed.

OUTPUT

Used only for the final answer.

Never use any other step names.
"""

def get_weather(latitude: float, longitude: float):

    response = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": [
                "temperature_2m",
                "relative_humidity_2m",
                "wind_speed_10m"
            ]
        }
    )

    return response.json()

def get_coordinates(city: str):

    url = "https://geocoding-api.open-meteo.com/v1/search"

    response = requests.get(
        url,
        params={
            "name": city,
            "count": 1
        }
    )

    data = response.json()

    if "results" not in data:
        raise Exception("City not found")

    result = data["results"][0]

    return {
        "city": result["name"],
        "latitude": result["latitude"],
        "longitude": result["longitude"],
        "country": result["country"]
    }
class WeatherResponse(BaseModel):
    location: str
    temperature: Optional[float]
    condition: Optional[str]
    humidity: Optional[int]
    wind_speed: Optional[float]
    answer: str


TOOLS = {
    "get_coordinates": get_coordinates,
    "get_weather": get_weather,
}
class MyOutputFormat(BaseModel):
    step: str = Field(..., description="The ID of the step. Example: PLAN, OUTPUT, TOOL, etc")
    content: Optional[str] = Field(None, description="The optional string content for the step")
    tool: Optional[str] = Field(None, description="The ID of the tool to call.")
    input: Optional[str] = Field(None, description="The input params for the tool")

message_history = [
    { "role": "system", "content": SYSTEM_PROMPT },
]


while True:
    user_query = input("User >> ")
    message_history.append({"role": "user", "content": user_query})
    
    while True:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            response_format=MyOutputFormat,
            messages=message_history
        )
        raw_response = response.choices[0].message.content
        message_history.append({"role": "assistant", "content": raw_response})
        
        parsed_response = response.choices[0].message.parsed

        if parsed_response.step == "START":
            print("🔥 >> ",parsed_response.content)  
            continue
        if parsed_response.step == "TOOL":
            tool_to_call = parsed_response.tool
            tool_input = parsed_response.input
            print(f"🛠️: {tool_to_call} ({tool_input})")      
            tool_response = TOOLS[tool_to_call](**tool_input)
            print(f"🛠️: {tool_to_call} ({tool_input}) = {tool_response}")
            message_history.append({ "role": "developer", "content": json.dumps(
                { "step": "OBSERVE", "tool": tool_to_call, "input": tool_input, "output": tool_response}
            ) })
            continue
        if parsed_response.step == "PLAN":
            print("🧠", parsed_response.content)
            continue

        if parsed_response.step == "OUTPUT":
            print("🤖", parsed_response.content)
            break
                

print("\n\n\n")


