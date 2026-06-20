#herichal
class one:
    def add(self, x, y):
        try:
            return f"Addition: {x + y}"
        except TypeError:
            return "Not valid data"
        finally:
            print("The addition is done")


class two(one):   
    def sub(self, x, y):
        self.add(x,y)
        try:
            return f"Subtraction: {x - y}"
        except TypeError:
            return "Not valid data "
        finally:
            print("The subtraction is done")
class three(one):
    def mul(self,x,y):
        self.add(x,y)
        try:
            return f"multiplication: {x*y}"
        except TypeError:
            return "Not valid data "
        finally:
            print("The multiplication is done")




try:
    x = int(input("Enter first number: "))
    y = int(input("Enter second number: "))

    c1=three()
    print(c1.add(x, y))   
    print(c1.mul(x, y))     
    c2=two()
    print(c2.sub(x, y))   
    print(c2.add(x, y))     

except ValueError:
    print("Error: Please enter valid integers.")
