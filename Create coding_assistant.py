import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()


class CodingAssistant:

    def __init__(self):
        self.client = Anthropic(
            api_key=os.getenv("ANTHROPIC_API_KEY")
        )

    def help_with_code(self, request):

        response = self.client.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=3000,
            system="""
            You are Nova Coding Assistant.

            Your job is to:
            - Write clean Python code.
            - Debug programming errors.
            - Explain complicated code.
            - Build software projects.
            - Help developers learn programming.

            Always provide clear explanations
            and practical solutions.
            """,
            messages=[
                {
                    "role": "user",
                    "content": request
                }
            ]
        )

        return response.content[0].text


if __name__ == "__main__":
    assistant = CodingAssistant()

    print("Nova Coding Assistant is ready!")
    print("Type 'exit' to quit.")

    while True:
        request = input("\nWhat do you need help with? ")

        if request.lower() == "exit":
            break

        try:
            print("\nNova:\n")
            print(assistant.help_with_code(request))

        except Exception as error:
            print("Error:", error)
