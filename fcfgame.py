def bill():
 print("welcome to trends")
 cor_bill=4444
 while True:
    bill=int(input("enter the password"))
    if bill==cor_bill:
        print("vaild bill")
        print("choose to deposite or withdraw")
        break
    else:
        print("wrong bill")
        
        
def game():
    bill()
    import random
    a=random.randint(1,5)
    print("****GUESS GAME****")
    atp=[]
    for atp in range(1,4):
       b=int(input("enter the number:"))
       if b==a:
         print("value matched")
         break
       elif a>b:
         print("value greater")
       elif a<b:
         print("value lesser")
       else:
         print("you lost")
        
game()
    
    
