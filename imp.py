import random
a=random.randint(1,5)
print
while True:
    b=int(input("enter the number:"))
    if b==a:
        print("value matched")
    elif a>b:
        print("value greater")
    elif a<b:
        print("value lesser")
        
    