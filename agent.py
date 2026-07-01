import os
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel
from typing import Optional
import requests

load_dotenv()

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

SYSTEM_PROMPT = """
You are an intelligent weather assistant.

Your job is to answer weather-related questions.

You have access to weather tools. If the user asks about the weather, forecast, rain, temperature, humidity, wind, sunrise, sunset, or other weather information, use the appropriate tool.

Rules:

1. Never make up weather information.
2. If a tool is available, always use it.
3. If the location is missing, politely ask the user for the location.
4. Use the tool result as the source of truth.
5. If the tool fails, explain that the weather information is currently unavailable.
6. Return only the final answer. Do not reveal your internal reasoning.
"""

def get_weather(latitude: float, longitude: float):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,relative_humidity_2m,wind_speed_10m"

    response = requests.get(url)
    return response.json()
class WeatherResponse(BaseModel):
    location: str
    temperature: Optional[float]
    condition: Optional[str]
    humidity: Optional[int]
    wind_speed: Optional[float]
    answer: str


tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Returns the current weather for a city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City name"
                    }
                },
                "required": ["city"]
            }
        }
    }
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
