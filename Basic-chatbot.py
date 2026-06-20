import datetime

def chatbot():
    print("=" * 30)
    print("      PYTHON CHATBOT")
    print("=" * 30)
    print("Type 'help' for commands")
    print("Type 'bye' to exit")
    print("=" * 30)

    while True:
        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hi!")

        elif user == "how are you":
            print("Bot: I am fine, thanks!")

        elif user == "what is your name":
            print("Bot: I am a Python chatbot.")

        elif user == "thanks":
            print("Bot: You are welcome. Have a nice day!")

        elif user == "good morning":
            print("Bot: Good Morning! Have a great day!")

        elif user == "good night":
            print("Bot: Good Night! Sweet dreams!")

        elif user == "time":
            current_time = datetime.datetime.now()
            print("Bot: Current Time =", current_time.strftime("%I:%M:%S %p"))

        elif user == "help":
            print("\nAvailable Commands:")
            print("- hello")
            print("- how are you")
            print("- what is your name")
            print("- thanks")
            print("- good morning")
            print("- good night")
            print("- time")
            print("- bye")

        elif user == "bye":
            print("Bot: Goodbye!")
            break

        else:
            print("Bot: Sorry, I don't understand.")

chatbot()