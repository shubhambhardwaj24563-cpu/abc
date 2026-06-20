#multilevel inheritance
class one:
    def table(self,n):
      
        for i in range(1,10+1):
            print(n,"*",i,"=",n*i)
class two(one):
    def fact(self,fct):
        self.table(n)
      
        f=1
        for i in range(fct,0,-1):
            print(i)
            f=f*i
        print("factorial=",f)
e=two()
n=int(input("Enter the number for table"))
fct=int(input("enter the number for the factorial"))
e.fact(fct)