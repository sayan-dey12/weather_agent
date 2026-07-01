import os
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, Field
from typing import Optional
import requests

load_dotenv()

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

SYSTEM_PROMPT = """
You are an AI Weather Agent.

You solve the user's request step-by-step.

You MUST respond ONLY with valid JSON.

Never answer using plain English unless step is OUTPUT.

Possible steps:

1.
{
    "step":"TOOL",
    "tool":"get_coordinates",
    "input":{
        "city":"Kolkata"
    }
}

2.
{
    "step":"TOOL",
    "tool":"get_weather",
    "input":{
        "latitude":22.57,
        "longitude":88.36
    }
}

3.
{
    "step":"OUTPUT",
    "content":"The weather in Kolkata is..."
}

Rules

- Think one step at a time.
- Never invent weather.
- Use tools whenever needed.
- Return JSON only.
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


chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content": "Explain the importance of fast language models",
        }
    ],
    model="llama-3.3-70b-versatile",
)

print(chat_completion.choices[0].message.content)
