class one:
    def table(self,t1):
        for i in range(1,10+1):
            print(t1,"*",i,"=",t1*i)
class two(one):
    def show(self,x,n):
     self.table(x)
     f=1
     for i in range(n,0,-1):
        print(i)
        f=f*i
     print("factorial=",f)
     
k=two()
t1=int(input("Enter the value for table"))
t2=int(input("enter no="))
k.show(t1,t2)


