class demo:
    def add(self,a,b):
        s=a+b
        print("sum=",s)
    def cir(self,r):
        area=3.14*r*r
        print("circle=",area)
    def sqr(self,area2):
        print("area of square=",area2)
k=demo()
x1=int(input("Enter no="))
x2=int(input("Enter no="))
k.add(x1,x2)
z=int(input("Enter no="))
k.cir(z)
side=int(input("enter any side="))
square=side*side
k.sqr(square)