#mulitlevel inheritance
class one:
    def res1(self):
     print("app1")
class two(one):
    def res2(self):
     self.res1()
     print("app2")
class three(two):
    def res3(self):
     self.res2()
     print("app3")

e=three()
e.res3()
    