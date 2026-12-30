
# 1. IMPORTS AND GROQ API CONFIGURATION

import os
import json
import re
import html
import requests

from dotenv import load_dotenv
from groq import Groq
from groq import (
    AuthenticationError,
    RateLimitError,
    APIConnectionError,
    APIStatusError
)

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=api_key)

MODEL = "openai/gpt-oss-20b"


# 2. NASA API TOOL

def get_nasa_apod():
    url = "https://science.nasa.gov/wp-json/wp/v2/apod-basic/"

    response = requests.get(url, timeout=20)
    response.raise_for_status()

    data = response.json()

    if not data:
        raise ValueError("NASA returned no astronomy picture data")

    apod = data[0]

    explanation = html.unescape(
        re.sub(r"<[^>]+>", " ", apod["explanation"])
    )

    return {
        "title": apod["title"],
        "date": apod["date"],
        "explanation": explanation,
        "image_url": apod["url"]
    }


# 3. LLM TOOL DEFINITION AND CONVERSATION HISTORY

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_nasa_apod",
            "description": (
                "Get NASA's latest Astronomy Picture of the Day, "
                "including its title, date, explanation and image URL."
            ),
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    }
]

messages = [
    {
        "role": "system",
        "content": (
            "You are Space Explorer AI. "
            "Explain space topics in simple English. "
            "Use the NASA tool when the user asks about "
            "NASA's latest astronomy picture. "
            "Never invent NASA data."
        )
    }
]


# 4. AI AGENT LOGIC AND TOOL EXECUTION

def run_agent(user_question):
    messages.append({
        "role": "user",
        "content": user_question
    })

    for step in range(5):
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=tools,
            tool_choice="auto"
        )

        assistant_message = response.choices[0].message

        if not assistant_message.tool_calls:
            answer = assistant_message.content or "I couldn't generate an answer."

            messages.append({
                "role": "assistant",
                "content": answer
            })

            return answer

        messages.append(assistant_message)

        for tool_call in assistant_message.tool_calls:
            function_name = tool_call.function.name

            if function_name == "get_nasa_apod":
                nasa_data = get_nasa_apod()
                tool_result = json.dumps(nasa_data)
            else:
                tool_result = json.dumps({
                    "error": "Unknown tool requested"
                })

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": tool_result
            })

    raise RuntimeError("Agent reached its maximum tool-call steps")


# 5. MAIN PROGRAM AND ERROR HANDLING

def main():
    print("\n================================")
    print("       SPACE EXPLORER AI")
    print("================================")
    print("Ask me anything about space!")
    print("Type 'exit' to stop.\n")

    while True:
        user_question = input("You: ").strip()

        if user_question.lower() == "exit":
            print("Space Explorer AI shutting down. Bye!")
            break

        if not user_question:
            continue

        try:
            answer = run_agent(user_question)
            print("\nSpace Explorer AI:", answer)
            print()

        except AuthenticationError:
            print("Invalid Groq API key!")

        except RateLimitError:
            print("Groq rate limit reached. Try again later.")

        except APIConnectionError:
            print("Unable to connect to Groq. Check your internet.")

        except APIStatusError as e:
            print("Groq API error:", e.status_code)

        except requests.exceptions.RequestException as e:
            print("NASA API request failed:", e)

        except Exception as e:
            print("Something went wrong:", e)


if __name__ == "__main__":
    main()
