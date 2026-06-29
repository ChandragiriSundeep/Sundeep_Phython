# Encapsulation---Protecting data inside a class 

class bank:
    def __init__(self):
        self.__totalbalance =2000
    
    def showbalance(self):
        print(self.__totalbalance)
    
    def deposit(self,amount):
        self.__totalbalance +=amount

    def credit(self,amount):
        self.__totalbalance -=amount

b= bank()
b.credit(3000)
b.__totalbalance=0
b.deposit(5000)
b.showbalance()

