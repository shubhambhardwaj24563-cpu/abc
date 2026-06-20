class demo:
    def __init__(self,a,b):
        print("hello")

        self.n1=a
        self.n2=b
    def display(self):
        print (self.n1,self.n2)


x=int(input("enter no="))
y=int(input("enter no="))
z=demo(x,y)

z.display()