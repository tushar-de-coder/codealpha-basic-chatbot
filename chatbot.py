def chatbot():
    while True:
        user_input = input("You: ").lower().strip()
        if user_input == "hello":
            print("Bot: Hi!")
        elif user_input == "how are you":
            print("Bot: I'm fine, thanks!")
        elif user_input == "help":
            print("Bot: hi how can i help you ")
        elif user_input == "Who are you?":
            print("Bot: I'm a basic bot, nice to meet you!")
        elif user_input == "bye":
            print("Bot: Goodbye!")
         elif user_input == "owner details":
             print("Bot: Name = Tushar
                         location = Haryana
                         connect via =
                         1. instagaram = @yadav_tushar157
                         2. linkiden = https://www.linkedin.com/in/tushar-44b58740b?utm_source=share_via&utm_content=profile&utm_medium=member_android


https://github.com/tushar-de-coder")
            break
        else:
            print("Bot: Try 'hello', 'how are you', 'bye', 'help', 'name', or 'time','owner details'")
chatbot()
