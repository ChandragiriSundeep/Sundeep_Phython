#inheritance ------it allows a child class to use properties and methods of parent class

class employee:
    def work(self):
        print("Employee is working")
class developer(employee):
    def code(self):
        print("devloper is coding")
class tester(employee):
    def test(self):
        print("tester is testing")
a= developer()
a.work()
a.code()

b= tester()
b.work()
b.test()