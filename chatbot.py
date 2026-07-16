# Basic Chatbot 

# Function to run the chatbot
def chatbot():
    print()
    print("="*80)
    print("                       Welcome to Basic Chatbot             ")
    print("="*80)

    # Loop runs until the User enters bye
    while True:

        # Taking input from the User
        user_message=input("You : ").lower()

        # Predefined responses
        if user_message in ["hello","hi"]:
            print("Bot : Hi!")
        elif user_message=="how are you":
            print("Bot :I'm fine, thanks.")
        elif user_message=="what is your name":
            print("Bot : My name is Basic Chatbot.")
        elif user_message=="who are you":
            print("Bot : I am a simple chatbot.")
        elif user_message=="bye":
            print("Bot : Goodbye !")
            break

        # Response for unknown messages
        else:
            print("Bot : Sorry, I don't understand that. ")

# calling the Chatbot function ()

chatbot()

print("\n****** Thank you for using Basic Chatbot *****")



    