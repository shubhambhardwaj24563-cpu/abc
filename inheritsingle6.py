class one:
    def show(self):
        a=int(input("Enter the numbers "))
        z=[]
        for i in range(a):
            z.append(int(input("enter no")))
            large=z[0]
            small=z[0]
        for i in range(a):
            if(z[i]>large):
                large=z[i]
            if(z[i]<small):
                small=z[i]
        print("The large number is=",large)
        print("the smallest number is=",small)
        print()
class two(one):
    def display(self):
        self.show()
    z1=[]
    for i in range(2):
        z2=[]
        for j in range(2):
            z2.append(int(input("enter nos=")))
        z1.append(z2)
    for i in range(2):
        for j in range(2):
            print(z1[i][j],end="")
        print()
k=two()
k.display()


