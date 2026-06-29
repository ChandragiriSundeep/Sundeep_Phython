# abstraction----------1.it will hide the internal details
#                      2. it will show what the user needs

from abc import ABC, abstractmethod #-----------ABC----Abstract base class
class ATM(ABC):
    @abstractmethod
    def withdraw(self):
        pass

class SBI(ATM):
    def withdraw(self):
        print("Money withdraw from SBI bank")

class HDFC(ATM):
    def withdraw(self):
        print("Money withdraw from HDFC bank")
ATM1=SBI()
ATM2=HDFC()
ATM1.withdraw()
ATM2.withdraw()