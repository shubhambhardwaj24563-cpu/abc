class one:
    def table(self,t1):
       
        for i in range(1,10+1):
            print(t1,'*',i,'=',t1*i)

    class two:
           def fact(self,f1):
                
                f=1
                for i in range(f1,0,-1):
                     print(i)
                     f=f*i
                print("the factorial is=",f)
            
           class three:
                def fab(self,fb):
                    
                     x1=0
                     x2=1
                     print(x1)
                     print(x2)
                     for j in range(1,fb):
                          c=x1+x2
                          x1=x2
                          x2=c
                          print(c)
                class four:
                     def result(self,t2,t1):
                          t2.table(t1)
                          
                          
y=one()
y1=one.two()
c1=int(input("Enter the number for table "))
f1=int(input("Enter the number for the factorial "))
y1.fact(f1)
y2=one.two.three()
fb=int(input("Enter the no for fabonachi series "))
y2.fab(fb)
y3=one.two.three.four()
y3.result(y,c1)




                          
                     
                                                   