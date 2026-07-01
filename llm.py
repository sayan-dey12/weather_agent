import os

from dotenv import load_dotenv
from groq import Groq

from schemas import AgentOutput

load_dotenv()


class LLM:

    def __init__(self):

        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

        self.model = "llama-3.3-70b-versatile"

    def generate(self, messages):

        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            response_format={
                "type": "json_object"
            }
        )

        raw = response.choices[0].message.content

        parsed = AgentOutput.model_validate_json(raw)

        return raw, parsed