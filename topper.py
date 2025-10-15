# student mark entries in dictionary
n= int(input("How many students? "))
student = {}
marks ={}
for i in range(n):
    name= input(f"Enter name of the student{i+1} :")
    total= int(input(f"Enter Mark of {name}: "))
    student[name]=total
print("\n dictionary:",student)
topper=max(student,key=student.get)
print("topper:",topper,"with",student[topper],"marks")
    


    
