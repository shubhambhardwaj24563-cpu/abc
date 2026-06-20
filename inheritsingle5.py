class one:
    def show(self,a):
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
    def display(self,x):
        self.show(x)
   
k=two()
z=int(input("Enter the numbers "))
k.display(z)


