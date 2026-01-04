from openai import OpenAI
from dotenv import load_dotenv
import requests
import json

# ----------------------------------------
# Load environment variables
# ----------------------------------------
load_dotenv()

client = OpenAI()

# ----------------------------------------
# TOOL IMPLEMENTATION (REAL WORLD ACTION)
# ----------------------------------------
def get_weather_report(city: str):
    """
    Fetches weather information for a given city using wttr.in
    """
    url = f"https://wttr.in/{city.lower()}?format=%25C+%25t"
    response = requests.get(url)

    if response.status_code == 200:
        return f"The weather in {city} is {response.text.strip()}"
    return "Weather service failed"


# ----------------------------------------
# TOOL SCHEMA (WHAT MODEL IS ALLOWED TO CALL)
# ----------------------------------------
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather_report",
            "description": "Get current weather for a given city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City name, e.g. Lucknow, Delhi"
                    }
                },
                "required": ["city"]
            }
        }
    }
]

# ----------------------------------------
# SYSTEM PROMPT (VISIBLE PLANNING)
# ----------------------------------------
SYSTEM_PROMPT = """
You are a helpful assistant that follows a structured agent loop.

You MUST follow these steps:

1. First, produce a JSON object called `plan` with:
   - intent
   - extracted entities
   - chosen tool (or null)
   - reason for choosing the tool

2. If the intent is related to current weather,
   you MUST call the `get_weather_report` tool.

3. After receiving the tool result (observation),
   produce a final natural-language answer for the user.

Rules:
- The plan must be explicit and readable.
- Tool calls must be separate from the plan.
- Do NOT hide steps.
"""

# ----------------------------------------
# MAIN AGENT LOOP
# ----------------------------------------
def main():
    user_query = input("> ")

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_query}
    ]

    while True:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=messages,
            tools=tools,
            tool_choice="auto"
        )

        message = response.choices[0].message

        print("\n================ RAW MODEL MESSAGE ================")
        print(message)

        # 🔴 CRITICAL: always append assistant message first
        messages.append(message)

        # 1️⃣ TOOL CALL
        if message.tool_calls:
            for call in message.tool_calls:
                if call.function.name == "get_weather_report":
                    args = json.loads(call.function.arguments)

                    print("\n🌍 EXECUTING TOOL...")
                    observation = get_weather_report(args["city"])
                    print("📡 OBSERVATION:", observation)

                    # Send tool response (must reference tool_call_id)
                    messages.append({
                        "role": "tool",
                        "tool_call_id": call.id,
                        "content": observation
                    })

            continue  # loop back to model

        # 2️⃣ FINAL ANSWER
        if message.content:
            print("\n✅ FINAL ANSWER:")
            print(message.content)
            break


# ----------------------------------------
# ENTRY POINT
# ----------------------------------------
if __name__ == "__main__":
    main()
