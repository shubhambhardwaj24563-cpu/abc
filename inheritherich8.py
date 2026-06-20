# hierarchical

class one:
    def show1(self):
        print("content1")
    def show2(self):
        print("content2")
class two(one):
    def final1(self):
        self.show2()
        self.show1()
        print("two class data")
class three(one):
    def final2(self):
        self.show2()
        print("three class data")
class four(one):
    def final3(self):
        self.show1()
        print("four class data")
k=two()
k.final1()
z=three()
z.final2()
n=four()
n.final3()