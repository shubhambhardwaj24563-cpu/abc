# Python program equivalent to the given C++ code

class Employee:


    # Function to get data
    def getdata(self):
        self.id = int(input("Enter Id : "))
        self.name = input("Enter Name : ")

    # Function to display data
    def putdata(self):
        print(self.id, self.name)



emp=[]# list store
n = int(input("Enter Number of Employees - "))
for i in range(n):
   e=Employee()
   e.getdata()
   emp.append(e)
for z in emp:
   z.putdata()



