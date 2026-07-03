import os
from typing import Any

from anthropic import Anthropic
from dotenv import load_dotenv

from src.it_support_agent.schema import tools_schema
from src.it_support_agent.tools import AVAILABLE_FUNCTIONS

load_dotenv()
client = Anthropic(api_key=os.getenv("CLAUDE_APIKEY"))

SYSTEM_PROMPT = (
    "You are a Level 1 IT Responder. Investigate server issues. "
    "If CPU or Memory is > 90%, restart the service. If logs show critical dependency errors "
    "(like connection refused) that a restart won't fix, escalate to an engineer."
)


def run_it_agent(user_issue: str) -> None:
    print(f"\n--- New Incident: {user_issue} ---")

    messages: list[dict[str, Any]] = [
        {"role": "user", "content": user_issue}
    ]

    while True:
        print("\n[AI Thinking...]")
        response = client.messages.create(
            model="claude-opus-4-8",
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            tools=tools_schema,
            messages=messages,
        )

        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason != "tool_use":
            final_text = next((b.text for b in response.content if b.type == "text"), "")
            print(f"\n[FINAL RESPONSE]: {final_text}")
            break

        for block in response.content:
            if block.type != "tool_use":
                continue

            function_to_call = AVAILABLE_FUNCTIONS.get(block.name)
            if function_to_call:
                tool_output = function_to_call(**block.input)
                messages.append({
                    "role": "tool",
                    "tool_call_id": block.id,
                    "name": block.name,
                    "content": tool_output,
                })
