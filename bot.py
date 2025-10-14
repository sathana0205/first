while True:
    user=input("you:")
    if user.lower() in ["bye","exit","quit"]:
        print("Bot: goodbye!")
        break
    else:
        print("Bot:you said->",user)
        
    