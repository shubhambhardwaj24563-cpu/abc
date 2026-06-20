#hierarchical inheritance
class one:
    def table(self,n):
      
        for i in range(1,10+1):
            print(n,"*",i,"=",n*i)

    def fact(self,fct):
        f=1
        
        for i in range(fct,0,-1):
            print(i)
            f=int(f*i)
        print("the factorial number ",f)

class two(one):
    def arm(self,n):
        self.table(n)
        s=0
        a=int(input("enter the number for arm "))
        for digit in str(a):
            d=int(digit)
            s=s+d*d*d
        if(s==a):
            print("Armstrong number ",s)
        else:
            print("Not Armstrong number ",a)
class three(one):
    def sum(self,fct,no):
        self.fact(fct)
        s=0
       
        for digit in str(no):
            s=s+int(digit)
        print("the sum of digit ",s)
k=two()
n=int(input("Enter the value for table "))
k.arm(n)

z=three()
fct=int(input("Enter the factorial number "))
no=int(input("Enter the digit "))
z.sum(fct,no)




        