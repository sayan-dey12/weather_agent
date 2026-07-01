from typing import Callable

from tools import (
    get_coordinates,
    get_weather,
)


class ToolExecutor:

    def __init__(self):

        self.tools: dict[str, Callable] = {
            "get_coordinates": get_coordinates,
            "get_weather": get_weather,
        }

    def has_tool(self, tool_name: str) -> bool:

        return tool_name in self.tools

    def execute(
        self,
        tool_name: str,
        tool_input: dict,
    ) -> dict:

        if tool_name not in self.tools:
            raise Exception(
                f"Unknown tool '{tool_name}'."
            )

        tool = self.tools[tool_name]

        return tool(**tool_input)