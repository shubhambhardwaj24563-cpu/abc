#average of evena nd odd number

n=int(input("Enter the value  "))
s=0
s1=0
avg=0
avg1=0
c=0
c1=0

i=1

while i<=n:
 print(i)
 if(i%2==0):
  s=s+i
  c+=1
 else:
  s1=s1+i
  c1+=1

 i=i+1
avg=s/c
avg1=s1/c1
print("the average of even number ",avg)
print("the average of odd number",avg1)