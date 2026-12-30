class parent:

    def helloP(self):
        print("hello parent")

class child(parent):

    def helloC(self):
        print("hello child")

child1 = child()
child1.helloP()
child1.helloC()