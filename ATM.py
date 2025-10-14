def pin()
 print("welcome to ATM")
 pas=int(input("Enter the password:"))
 while True:
    if(pas==7181):
       print("valid password")
       print("now choose to deposite or withdraw")
       break
    else:
        print("you entered the wrong password!")
        break
                  