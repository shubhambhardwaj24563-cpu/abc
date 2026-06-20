class one:
    def show1(self):
        print("content1")
    def show2(self):
        print("content2")
class two(one):
    def result(self):
        self.show1()
        self.show2()
k=two()
k.result()
