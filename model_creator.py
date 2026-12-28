import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()


class ModelCreator:

    def __init__(self):
        self.client = Anthropic(
            api_key=os.getenv("ANTHROPIC_API_KEY")
        )

    def create_model(self, idea):

        response = self.client.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=3000,
            system="""
            You are Nova AI Model Creator.

            Help users:
            - Design machine learning models.
            - Generate Python AI code.
            - Explain neural networks.
            - Build training pipelines.
            - Debug machine learning projects.

            Provide practical, working examples.
            """,
            messages=[
                {
                    "role": "user",
                    "content": f"Help me build this AI model: {idea}"
                }
            ]
        )

        return response.content[0].text


if __name__ == "__main__":
    creator = ModelCreator()

    idea = input("What AI model do you want to create? ")

    print("\nNova is designing your AI model...\n")

    print(creator.create_model(idea))
