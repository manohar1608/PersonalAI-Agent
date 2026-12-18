
import json
import requests

from config import (
    GROQ_API_KEY,
    GROQ_MODEL,
    GROQ_API_URL,
    SYSTEM_PROMPT
)

from tools.registry import TOOLS, execute_tool


class AIBrain:

    def __init__(self):

        if not GROQ_API_KEY:
            raise ValueError(
                "GROQ_API_KEY is missing. Check your .env file."
            )

        self.conversation = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]

    def ask(self, user_message):

        original_length = len(self.conversation)

        self.conversation.append({
            "role": "user",
            "content": user_message
        })

        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        }

        try:

            # Allow multiple rounds of tool calls.
            for attempt in range(5):

                payload = {
                    "model": GROQ_MODEL,
                    "messages": self.conversation,
                    "tools": TOOLS,
                    "tool_choice": "auto",
                    "parallel_tool_calls": False,
                    "temperature": 0.6
                }

                response = requests.post(
                    GROQ_API_URL,
                    headers=headers,
                    json=payload,
                    timeout=60
                )

                response.raise_for_status()

                result = response.json()

                message = result["choices"][0]["message"]

                # Check whether the AI wants to execute a tool.
                tool_calls = message.get("tool_calls")

                if tool_calls:

                    # Preserve the assistant's tool-call message.
                    self.conversation.append(message)

                    for tool_call in tool_calls:

                        function_name = tool_call["function"]["name"]
                        arguments = tool_call["function"]["arguments"]

                        print(f"\n[Manu AI Tool]: {function_name}")

                        if isinstance(arguments, str):
                            arguments = json.loads(arguments)

                        tool_result = execute_tool(
                            function_name,
                            arguments
                        )

                        print(f"[Tool Result]: {tool_result}")

                        # Send the tool result back to the AI.
                        self.conversation.append({
                            "role": "tool",
                            "tool_call_id": tool_call["id"],
                            "content": str(tool_result)
                        })

                    # Ask the AI to process the tool result.
                    continue

                # Normal text response.
                ai_response = message.get("content")

                if isinstance(ai_response, str) and ai_response.strip():

                    self.conversation.append({
                        "role": "assistant",
                        "content": ai_response
                    })

                    # Limit conversation history.
                    if len(self.conversation) > 21:
                        self.conversation = (
                            [self.conversation[0]]
                            + self.conversation[-20:]
                        )

                    return ai_response

                raise ValueError(
                    f"Unexpected AI response: {message}"
                )

            raise RuntimeError(
                "Maximum tool-calling rounds reached."
            )

        except requests.exceptions.HTTPError as error:

            self.conversation = self.conversation[:original_length]

            print("\nAPI HTTP Error:", error)

            if response.status_code == 401:
                return "Your API key is invalid."

            if response.status_code == 429:
                return "API rate limit reached. Please try later."

            print("Groq response:", response.text[:1000])

            return "I encountered an API error."

        except requests.exceptions.RequestException as error:

            self.conversation = self.conversation[:original_length]

            print("\nConnection Error:", error)

            return "I cannot connect to the AI service."

        except Exception as error:

            self.conversation = self.conversation[:original_length]

            print("\nUnexpected Error:", repr(error))

            return "I encountered an unexpected error. Check the terminal."


if __name__ == "__main__":

    assistant = AIBrain()

    print("================================")
    print("       MANU AI BRAIN")
    print("================================")
    print("Assistant is ready!")
    print("Type 'exit' to quit.")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() in ["exit", "quit", "stop"]:
            print("Manu AI: Goodbye!")
            break

        if not question:
            continue

        answer = assistant.ask(question)

        print("\nManu AI:", answer)
