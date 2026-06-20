#class and object with for loop
class one:
    def even(self,e):
      c1=0
      c2=0
      s=0
      s1=0
      x=e
      for i in range(1,x+1):
       print(i)
       if(i%2==0):
        c1+=1
        s=s+i
        print("even no=",i)
       else:  
        c2+=1
        s1=s1+i
        print("odd no=",i)
      avg=s1/c1
      avg1=s1/c2
      print("the average of even is ",avg)
      print("the average of odd number ",avg1)

    def table(self,t):
        for i in range(1,10+1):
         print(f"{t}*{i}={t*i}")

    
    def fact(self,f):
      fct=1
      for i in range(f,0,-1):
        print(i)
        fct=fct*i
      print("the factorial,",fct )


    def arm(self,a):
      s=0
      for i in str(a):
        r=int(i)
        s=s+r*r*r
      if(s==a):
       print("Armstrong number ",s)
      else:
       print("not armstrong number",a)


k=one()
e=int(input("Enter the value for check even and odd number average "))
k.even(e)

t=int(input("Enter the value for table "))
k.table(t)

fct=int(input("Enter the value for factorial "))
k.fact(fct)

a=int(input("Enter the value for check no is armstrong or not "))
k.arm(a)





    
    
    