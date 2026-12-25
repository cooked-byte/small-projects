while True:
    user_input = input("you: ")
    if user_input == 'how are you doing?' or user_input == 'how are you doing':
        print("I'm doing well, thank you!")
    elif user_input == 'how old are you?':
        print('99 years old!')
    elif user_input == 'what is todays date?': 
        from datetime import date
        today = date.today()
        print(f"Today's date is: {today}")
    elif user_input == 'exit!':
        print("Goodbye!")
        break
    elif user_input == 'what is the time?':
        from datetime import datetime
        now = datetime.now()
        current_time = now.strftime("%H:%M:%S")
        print(f"Current Time is: {current_time}")  
    elif user_input == 'what is the weather like?':
        print("I'm sorry, I don't have access to real-time weather information.")
    else:
        print("I am sorry, I did not understand")       