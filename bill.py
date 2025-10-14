# run onetime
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
