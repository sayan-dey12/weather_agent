from enum import Enum
from typing import Any, Dict, Optional

from pydantic import BaseModel, Field


class AgentStep(str, Enum):
    PLAN = "PLAN"
    TOOL = "TOOL"
    OUTPUT = "OUTPUT"



class AgentOutput(BaseModel):

    step: AgentStep = Field(
        ...,
        description="Current step of the agent."
    )

    content: Optional[str] = Field(
        default=None,
        description="Reasoning or final answer."
    )

    tool: Optional[str] = Field(
        default=None,
        description="Tool name to execute."
    )

    input: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Tool arguments."
    )



class Observation(BaseModel):

    step: str = "OBSERVE"

    tool: str

    input: Dict[str, Any]

    output: Dict[str, Any]



class CoordinateInput(BaseModel):

    city: str


class CoordinateOutput(BaseModel):

    city: str

    latitude: float

    longitude: float

    country: str


class WeatherInput(BaseModel):

    latitude: float

    longitude: float


class WeatherOutput(BaseModel):

    temperature: float

    humidity: int

    wind_speed: float


class FinalWeatherResponse(BaseModel):

    answer: str