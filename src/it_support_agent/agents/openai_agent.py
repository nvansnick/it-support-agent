import json
import os
from typing import Any

from openai import OpenAI
from dotenv import load_dotenv

from it_support_agent.schema import tools_schema
from it_support_agent.tools import AVAILABLE_FUNCTIONS

load_dotenv()
client = OpenAI(api_key=os.getenv('OPENAI_APIKEY'))

SYSTEM_PROMPT = (
    "You are a Level 1 IT Responder. Investigate server issues. "
    "If CPU or Memory is > 90%, restart the service. If logs show critical dependency errors "
    "(like connection refused) that a restart won't fix, escalate to an engineer."
)


def run_it_agent(user_issue: str):
    print(f"\n--- New Incident: {user_issue} ---")

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_issue}
    ]

    while True:
        print("\n[AI Thinking...]")
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=messages,
            tools=tools_schema,
            tool_choice="auto"
        )

        response_msg = response.choices[0].message
        messages.append(response_msg)

        if response_msg.tool_calls:
            for tool_call in response_msg.tool_calls:
                func_name = tool_call.function.name
                func_args = json.loads(tool_call.function.arguments)

                function_to_call = AVAILABLE_FUNCTIONS.get(func_name)

                if function_to_call:
                    tool_output = function_to_call(**func_args)

                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "name": func_name,
                        "content": tool_output
                    })

        else:
            print(f"\n[FINAL RESPONSE]: {response_msg.content}")
            break