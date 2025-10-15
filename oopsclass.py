class student:
    def read(self):# self is using in order to point the current instant of object
        print("students read")
    def write(self):
        print("students write")
s1=student()
s2=student()
s1.read()
s1.write()
s2.read()
s2.write()