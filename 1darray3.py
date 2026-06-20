#largest and smallest number
x=[1,2,3,4,5,6,7,8,9,10]
large=x[0]
small=x[0]

for i in range(10):
    if(x[i]>large):
     large=x[i]
    if(x[i]<small): 
     small=x[i]
        

print("largest number is",large)
print("smallest number is=",small)