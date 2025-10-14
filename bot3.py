dt={"hi":"good morning",
    "how are you":" I am fine",
    "fine":"good",}
print("welcome,how can i help you")
while True:
    user=input("you:")
    if user.lower() in ["hi"]:
        print(dt['hi'])
    elif user.lower() in ["how are you"]:
        print(dt['how are you'])
    elif user.lower() in ["fine"]:
        print(dt['fine'])
        break
    else:
        print("bot:am not able to understand")