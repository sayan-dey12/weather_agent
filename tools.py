import requests

from schemas import (
    CoordinateInput,
    CoordinateOutput,
    WeatherInput,
    WeatherOutput,
)


def get_coordinates(city: str) -> dict:

    validated = CoordinateInput(city=city)

    response = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={
            "name": validated.city,
            "count": 1
        },
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

    if "results" not in data:
        raise Exception(f"City '{city}' not found.")

    result = data["results"][0]

    output = CoordinateOutput(
        city=result["name"],
        latitude=result["latitude"],
        longitude=result["longitude"],
        country=result["country"],
    )

    return output.model_dump()


def get_weather(latitude: float, longitude: float):

    validated = WeatherInput(
        latitude=latitude,
        longitude=longitude,
    )

    response = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": validated.latitude,
            "longitude": validated.longitude,
            "current": [
                "temperature_2m",
                "relative_humidity_2m",
                "wind_speed_10m"
            ]
        },
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

    current = data["current"]

    output = WeatherOutput(
        temperature=current["temperature_2m"],
        humidity=current["relative_humidity_2m"],
        wind_speed=current["wind_speed_10m"],
    )

    return output.model_dump()