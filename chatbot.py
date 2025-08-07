def simplechatbot():
    while True:
        user_input = input("You: ") 
        if user_input.lower() in ['exit', 'quit']:
            print("Chatbot: Goodbye!")
            break   
        if user_input == "":
            print("Chatbot: Please enter a message.")
            continue
        elif user_input.lower() == "hello":
            print("Chatbot: Hello! How can I assist you today?")    
        elif user_input.lower() == "how are you?":
            print("Chatbot: I'm just a program, but thanks for asking! How can I help you?")
        elif user_input.lower() == "what is your name?":
            print("Chatbot: I am a simple chatbot created to assist you.")
        else:
            print("Chatbot: I'm not sure how to respond to that. Can you ask something else?")  
simplechatbot()
