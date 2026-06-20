class one:
    def show1(self):
        print("hello")
        x=int(input("Enter no="))
        y=int(input("Enter no="))
        s=x+y
        print("total sum=",s)
    def show2(self):
        print("world")
        r=int(input("Enter no="))
        area=3.14*r*r
        print("area of circle=",area)
z=one()
z.show1()
z.show2()
