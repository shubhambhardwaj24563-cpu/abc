#prime and notprime
def prime(n):
  f=0
  for i in range(2,n//2+1):
            if (n%i==0):
                f=1
  if(f==0):
        print("prime no=",n)
  else:
        print("not prime no=",n)


n=int(input("enter no  "))
prime(n)