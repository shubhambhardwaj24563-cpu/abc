def show(n):
    s=0
    s1=0
    avg1=0
    avg2=0
    c1=0
    c=0
    for i in range(0,n+1):
        if(i%2==0):
            s=s+i
            c+=1
            print("even number",i)
        else:
            s1=s1+i
            c1+=1
            print("odd numbers",i)
    avg1=s/c
    avg2=s1/c1 
    print("Sum of even number is=",s)
    print("count of even numbers",c)
    print("avg of even number=",avg1)
    print("sum of odd numbers=",s1)
    print("count of odd numbers",c1)
    print("avg of odd number=",avg2)           
  
n=int(input("Enter the value= "))
show(n)