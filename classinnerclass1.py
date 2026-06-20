#inner class
class one:
    def table(self,n):
        for i in range(1,10+1):
            print(n,'*',i,'=',n*i)
    class two:
        def fact(self,k,n,fct):
            k.table(n)
            f=1
            for i in range(fct,0,-1):
                print(i)
                f=f*i
            print("the factorial is=",f)
        class three:
            def cir(self,k,z,n,fct,r):
                k.table(n)
                z.fact(k,n,fct)
                area=3.14*r*r
                print("circle=",area)

k=one()
z=one.two()
n=int(input("Enter the number for the table "))
fct=int(input("Enter the number for factorial "))
z.fact(k,n,fct)
r=int(input("Enter no="))
e=one.two.three()
e.cir(k,z,n,fct,r)

