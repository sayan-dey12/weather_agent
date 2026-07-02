import json

from llm import LLM
from prompts import SYSTEM_PROMPT
from schemas import (
    AgentStep,
    Observation,
)
from tool_executor import ToolExecutor


class WeatherAgent:

    MAX_ITERATIONS = 10

    def __init__(self):

        self.llm = LLM()

        self.executor = ToolExecutor()

        self.messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            }
        ]

    def chat(self, user_message: str):

        self.messages.append(
            {
                "role": "user",
                "content": user_message,
            }
        )

        for iteration in range(self.MAX_ITERATIONS):

            raw, parsed = self.llm.generate(
                self.messages
            )

            self.messages.append(
                {
                    "role": "assistant",
                    "content": raw,
                }
            )

            print()

            print("=" * 60)

            print(parsed)

            print("=" * 60)

            if parsed.step == AgentStep.PLAN:

                print("🧠", parsed.content)

                continue

            if parsed.step == AgentStep.TOOL:

                self._execute_tool(parsed)

                continue

            if parsed.step == AgentStep.OUTPUT:

                return parsed.content

        raise RuntimeError(
            "Maximum iterations exceeded."
        )

    def _execute_tool(self, parsed):

        tool_name = parsed.tool

        tool_input = parsed.input

        print()

        print(f"🛠 Calling {tool_name}")

        print(tool_input)

        try:

            result = self.executor.execute(
                tool_name,
                tool_input,
            )

        except Exception as e:

            result = {
                "error": str(e)
            }

        print(result)

        observation = Observation(
            tool=tool_name,
            input=tool_input,
            output=result,
        )

        self.messages.append(
            {
                "role": "developer",
                "content": f"""
                    Tool execution completed.

                    Tool:
                    {tool_name}

                    Input:

                    {json.dumps(tool_input, indent=2)}

                    Result:

                    {json.dumps(result, indent=2)}

                    If the result contains everything needed,
                    DO NOT call this tool again.

                    Continue to the next required step.
                    """
                        }
        )