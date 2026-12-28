def nova():
    print("==============================")
    print("       NOVA AI ASSISTANT")
    print("==============================")
    print("Your personal AI development assistant.")
    print()
    print("1. Create an AI model")
    print("2. Create a game")
    print("3. Coding assistant")
    print("4. Exit")

    choice = input("\nWhat would you like to do? ")

    if choice == "1":
        print("Welcome to the AI Model Creator!")
        print("Nova will help you build AI models.")

    elif choice == "2":
        print("Welcome to the Game Creator!")
        print("Nova will help you develop games.")

    elif choice == "3":
        print("Welcome to the Coding Assistant!")
        print("Nova is ready to help with code.")

    elif choice == "4":
        print("Goodbye!")

    else:
        print("Invalid choice. Try again.")

if __name__ == "__main__":
    nova()
