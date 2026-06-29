#polymorphism------It allows different class to use with same method but perform different actions

class employee:
    def work(self):
        print("Employee is working")
class developer(employee):
    def execute(self):
        super().work()

    def work(self):
        print("Developer is developing")
class tester(employee):
    def work(self):
        print("Tester is testing")

a= developer()
a.work()
a.execute()