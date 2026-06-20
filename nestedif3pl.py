cp=int(input("Enter the cost price"))
sp=int(input("Enter the selling price"))
if(sp>cp):
 profit=sp-cp
 print("proft=",profit)
elif(cp>sp):
 loss=cp-sp
 print("loss",loss)
else:
 print("no loss  no profit")
 