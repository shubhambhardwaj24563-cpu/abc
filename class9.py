class one:
    def show(self,a):
        a=[]
        for i in range(5):
            a.append(int(input("Enter the number")))
        for i in range(5):
            print(a[i],end="")
        print()
k=one()
a=[]
k.show(a)