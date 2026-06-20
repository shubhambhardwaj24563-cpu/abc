class one:
    def even(self,n):
        sum=0
        sum1=0
        c1=0
        c2=0
        avg1=0
        avg2=0
      
        for i in range(1,n+1):
         
            if(i%2==0):
                print("even number",i)
                c1+=1
                sum=sum+i
            else:
                print("odd number",i)
                c2+=+1
                sum1=sum1+i
        avg1=sum/c1
        avg2=sum1/c2
        print("the sum of even numbers",sum)
        print("the average of even numbers",avg1)
        print("the sum of odd numbers",sum1)
        print("the average of odd numbers",avg2)
class two(one):
    def armstrong(self,m,x):
        self.even(m)
        s=0
        for digit in str(x):
            d=int(digit)
            s=s+d*d*d
        if(x==s):
            print("armstrong number",s)
        else:
            print("not armstrong number",x)
k=two()
m=int(input("Enter the number "))
x=int(input("Enter the value for check armstrong number "))
k.armstrong(m,x)
