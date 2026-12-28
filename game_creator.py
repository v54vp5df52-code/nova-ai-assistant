import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()


class GameCreator:

    def __init__(self):
        self.client = Anthropic(
            api_key=os.getenv("ANTHROPIC_API_KEY")
        )

    def create_game(self, idea):

        response = self.client.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=3000,
            system=(
                "You are Nova Game Creator. "
                "Help users design and develop video games. "
                "Generate Python and Pygame code when requested. "
                "Explain how to run the generated games."
            ),
            messages=[
                {
                    "role": "user",
                    "content": f"Create a game based on this idea: {idea}"
                }
            ]
        )

        return response.content[0].text


if __name__ == "__main__":
    creator = GameCreator()

    idea = input("Describe your game: ")

    print("\nNova is creating your game...\n")

    print(creator.create_game(idea))
