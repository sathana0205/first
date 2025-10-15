class student:
    def read(self,roll,name):# self is using in order to point the current instant of object
        self.roll=roll
        self.name=name
        print("students read")
    def write(self):
        print("student roll",self.roll)
        print("student name",self.name)
        print("students write")
s1=student()
s2=student()
s1.read(12,"sathana")
s1.write()
s2.read(13,"mani")
s2.write() 