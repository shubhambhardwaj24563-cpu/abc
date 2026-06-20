#inner class
class one:
    def table(self,n):
      
        for i in range(1,10+1):
            print(n,'*',i,'=',n*i)
    class two:
        def fact(self,x,n,fct):
            x.table(n)
            f=1
            for i in range(fct,0,-1):
                print(i)
                f=f*i
            print("the factorial is=",f)
        def series(self,n1):
             a1=0
             b1=1
             print(a1)
             print(b1)
             for j in range(1,n1):
                 c=a1+b1
                 a1=b1
                 b1=c
                 print(c)
                 
        class three:
            def fab(self,m,n1):
                m.series(n1)


k=one()
z=one.two()
n=int(input("Enter the number for the table "))
fct=int(input("Enter the number for factorial "))
x1=int(input("enter any no="))
z.fact(k,n,fct)
t=one.two.three()
t.fab(z,x1)
