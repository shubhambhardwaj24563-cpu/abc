class One:
    def show1(self, msg1):
        print(msg1)

    def show2(self, msg2):
        print(msg2)

class Two(One):
    def result(self, a, b):
        self.show1(a)
        self.show2(b)

k = Two()
k.result("content1", "content2")
