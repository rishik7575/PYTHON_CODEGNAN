# from abc import ABC ,abstractmethod

# class bank(ABC):
#     @abstractmethod
#     def interest_rate(self):
#         pass

# class sbi(bank):
#     def interest_rate(self):
#         print("SBI interest rate is 7%")    

# s=sbi()
# s.interest_rate()        


##############################################################################################################################################

# from abc import ABC ,abstractmethod

# class payment(ABC):
#     @abstractmethod
#     def pay(self,amount):
#         pass
# class upi(payment):
#     def pay(self,amount):
#         self.amount=amount
#         print("Paid",amount," using UPI")    

# u=upi()
# u.pay(560)        