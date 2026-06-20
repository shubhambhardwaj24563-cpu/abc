#single inherit
class one:
    def add(self,x,y):
        try:
            return f"Addition: {x+y}"
        except TypeError:
            return "not valid data type"
        finally:
            print("the addition is done")
class two(one):
    def sub(self,x,y):
        self.add(x,y)
        try:
            return f"Addition: {x-y}"
        except TypeError:
            return "not valid data "
        finally:
            print("the sub is done")

try:
    x = int(input("Enter first number: "))
    y = int(input("Enter second number: "))

    c1=two()
    print(c1.add(x, y))
    print(c1.sub(x, y)) 
    

    
except ValueError:
    print("Error: Please enter valid integers.")

            

