from abc import ABC, abstractmethod

class PaymentProvider(ABC):
    @abstractmethod
    def pay(self,amount) -> None:
        pass
class BkashPayment(PaymentProvider):

    def pay(self, amount):
        print(f"Bkash payment: {amount}")

class NagadPayment(PaymentProvider):
    def pay(self,amount):
        print(f"Nagad: {amount}")
        
class PaymentService():

    def __init__(self,payment:PaymentProvider):
        self.payment = payment

    def checkout(self, amount):
        self.payment.pay(amount)


service1 = PaymentService(BkashPayment())
service = PaymentService(NagadPayment())
service1.checkout(1000)
service.checkout(2000)