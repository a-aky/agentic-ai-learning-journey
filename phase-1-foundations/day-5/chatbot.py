
import os

from dotenv import load_dotenv
from openai import OpenAI, OpenAIError


# 1. Load environment variables
load_dotenv()


# 2. Read configuration
api_key = os.getenv("OPENAI_API_KEY")
model_name = os.getenv("OPENAI_MODEL")


# 3. Validate configuration
if not api_key:
    raise ValueError("OPENAI_API_KEY is missing in the .env file")

if not model_name:
    raise ValueError("OPENAI_MODEL is missing in the .env file")


# 4. Create the API client
client = OpenAI(api_key=api_key)


# 5. Define application instructions
SYSTEM_INSTRUCTIONS = """
You are an enterprise IT support assistant.

Your responsibilities:
1. Explain IT problems in simple language.
2. Suggest safe troubleshooting steps.
3. Ask clarifying questions when necessary.
4. Never claim that you accessed or modified a company system.
"""


# 6. Function to communicate with the LLM
def ask_llm(user_message: str) -> str:

    response = client.responses.create(
        model=model_name,
        instructions=SYSTEM_INSTRUCTIONS,
        input=user_message
    )

    return response.output_text


# 7. Command-line application
def main():

    print("IT Support AI Assistant")
    print("Type 'exit' to close the application.")

    while True:

        user_message = input("\nYou: ").strip()

        if user_message.lower() == "exit":
            print("Assistant: Goodbye!")
            break

        if not user_message:
            print("Assistant: Please enter a question.")
            continue

        try:
            answer = ask_llm(user_message)
            print("\nAssistant:", answer)

        except OpenAIError as error:
            print("\nAPI error:", error)

        except Exception as error:
            print("\nUnexpected error:", error)


if __name__ == "__main__":
    main()
