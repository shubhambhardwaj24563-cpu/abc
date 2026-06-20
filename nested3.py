#Write a program to calculate electricity bill:If units ≤ 100 → ₹2/unit
#Else if units ≤ 200 → ₹3/unit >200 Else → ₹5/unit

unit=int(input("Enter the total unit consumed"))
if(unit>200):
    bill =unit*5
    print("greate than 200 unit bill=",bill)
elif(unit<=200 and unit>=100):
    bill=unit*3
    print(" unt is=",bill)
else:
    bill=unit*2
    print("100 The bill amount is=",bill)