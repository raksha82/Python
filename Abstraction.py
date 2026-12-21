from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class UPI(Payment):
    def pay(self, amount):
        print("Paid", amount)

gpay = UPI()
phonepe = UPI()
bhim = UPI()
gpay.pay(500)
