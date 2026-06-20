class one:
    def simple(self,p,r,t):
        si=0
        si=p*r*t/100
        print("the simple intrest is=",si)
    def circle(self,r):
        c=0
        c=2*3.14*r
        print("perimeter of circle is=",c)
    def rect(self,l,w):
        p=2*(l+w)
        print("the perimter of rectangle",p)
k=one()
p=int(input("Enter the value of principle "))
r=int(input("Enter the value of rate "))
t=int(input("Enter the value of time "))
k.simple(p,r,t)

r=int(input("Enter the radius of circle "))
k.circle(r)

l=int(input("Enter the value of length "))
w=int(input("Enter the value of width "))
k.rect(l,w)