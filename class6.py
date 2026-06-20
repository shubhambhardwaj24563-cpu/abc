#large and small
class one:
    def show(self):
        a=[1,2,3,4,5,6,7,8,9,10]
        large=a[0]
        small=a[0]
        for i in range(10):
            if(a[i]>large):
                large=a[i]
            if(a[i]<small):
                small=a[i]
        print("The large number is=",large)
        print("the smallest number is=",small)
k=one()
k.show()