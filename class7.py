class one:
    def show(self,a):
        
        s=0
        for i in range(5):
            a.append(int(input("Enter the numbers")))
            for i in range(5):
                s=s+a[i]
                print(a[i])
        print("the sum of array")
k=one()
a=[]
k.show(a)