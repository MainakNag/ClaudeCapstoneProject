import os

from anthropic import Anthropic
from anthropic.types import MessageParam, TextBlock
from dotenv import load_dotenv

load_dotenv()

client = Anthropic(
    api_key=os.getenv("ANTHROPIC_API_KEY")
)

MODEL = "claude-sonnet-4-6"


def extract_text(response) -> str:
    block = response.content[0]

    if isinstance(block, TextBlock):
        return block.text

    return str(block)


def call_claude(prompt: str, max_tokens: int = 1500) -> str:
    messages: list[MessageParam] = [
        {
            "role": "user",
            "content": prompt
        }
    ]

    response = client.messages.create(
        model=MODEL,
        max_tokens=max_tokens,
        messages=messages
    )

    return extract_text(response)