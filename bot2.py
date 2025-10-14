while True:
    user=input("you:")
    if user.lower() in ["hi","hello","hey"]:
        print("Bot: hell0 sathana!")
    elif user.lower() in ["how are you"]:
        print("Bot: I am fine")
    elif user.lower() in["how was day today"]:
        print("Bot: good")
    elif user.lower() in ["bye","exit","quit"]:
         print("Bot: goodbye!")
         break
    else:
        print("Bot: I am not able to understand")
         
    
        
         