import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

class NovaAssistant:

    def __init__(self):
        api_key = os.getenv("ANTHROPIC_API_KEY")

        if not api_key:
            raise ValueError("Missing ANTHROPIC_API_KEY")

        self.client = Anthropic(api_key=api_key)

    def chat(self, prompt):
        response = self.client.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=1500,
            system=(
                "You are Nova, a helpful AI development assistant. "
                "You specialize in creating AI models, developing games, "
                "and helping users write and understand code."
            ),
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        return response.content[0].text


if __name__ == "__main__":
    nova = NovaAssistant()

    print("Nova AI is ready! Type 'exit' to quit.")

    while True:
        prompt = input("\nYou: ")

        if prompt.lower() == "exit":
            break

        try:
            print("\nNova:", nova.chat(prompt))
        except Exception as error:
            print("Error:", error)
