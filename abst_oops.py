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





# from abc import ABC,abstractmethod
# class notification(ABC):
#     @abstractmethod
#     def send(self,message):
#         pass
# class email(notification)        :
#     def send(self,message):

#         print("Sending Email: ",message)


# e = email()
# e.send("Your order is confirmed")   
# 
# 
# class student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def display_methods(self)    :
#         print("name:",self.name)
#         print("Age:",self.age)

# s=student("rishik",21)
# s1=student("rahuk",22)
# s.display_methods()
# s1.display_methods()

# class company:
#     def __init__(self,emp_name,salary):
#         self.emp_name=emp_name
#         self.salary=salary
#         self.inc=0
#     def increment(self,inc):
#         self.inc=inc
#         self.salary=self.salary + self.inc  

#     def emp_info(self)   :
#         print(self.emp_name)
#         print(self.salary)
#         print(self.inc)

# c=company("rishik",30000)
# c.increment(2000)
# c.emp_info()

# c1=company("ri",30000)
# c1.increment(2000)
# c1.emp_info()


# class bank_account:
#     def __init__(self,holder_name,balance):
#         self.holder_name=holder_name
#         self.balance=balance
#         self.amount=0
#     def deposit(self,amount):
#         self.amount=amount
#         if self.amount>=1:
#             self.balance=self.balance + self.amount
#             print("deposit succes",self.balance)
#         else:    
#             print("deposit not possible")
#     def withdraw(self,amount):
#         if amount<=self.balance:
#             self.balance=self.balance-amount
#             print("with draw succes",self.balance)
#         else:
#             print("withdraw not possible")
#     def acc_infr(self):
#         print(self.holder_name)
#         print(self.balance)   
# b=bank_account("r",20000)   
# b.deposit(4000)         
# b.withdraw(20000) 



# class product:
#     def __init__(self,prod_name,price,available_qnt):
# #         self.prod_name=prod_name
# #         self.price=price
# #         self.available_qnt=available_qnt
# #     def purchase(self,qnt):
# #         if qnt<=self.available_qnt:
# #             self.available_qnt=self.available_qnt-qnt
# #             print("order placed")
# #         else:
# #             print("order not placed ")
# #     def update_stock(self,upd):
# #         if upd>=1:
# #            self.available_qnt=self.available_qnt+upd
# #            print("available qnt is ",self.available_qnt)
# #         else:
# #             print("update not possible")
# #     def info(self):
# #         print(self.prod_name)
# #         print(self.available_qnt)
# #         print(self.price)

# # p=product("puri",20,2)
# # p.update_stock(30)
# # p.purchase(40)
# # p.info()


# # class employe:
# #     def __init__(self,name,salary):
# #         self.name=name
# #         self.__salary=salary
# #     def get_salary(self):
# #         return self.__salary    
# #     def set_salary(self,amount):
# #         if amount>=1:
# #           self.__salary=self.__salary+amount
# #           print("update succesful",self.__salary)
# #         else:
# #             print("update of slary not possible")
# # e=employe("rishik",100000)
# # e.set_salary(3000)



# class bankccount:
#     def __init__(self,name,balance):
#         self.name=name
#         self.__balance=balance
#     def get_balance(self):
#         return self.__balance
#     def set_dep(self,amount):
#         if amount>=1:
#             self.__balance=self.__balance+amount
#             print("depost succesful",self.__balance)
#         else:
#             print("invalid amount")
#     def set_with(self,cash):
#         if cash<=self.__balance and cash>0:
#             self.__balance=self.__balance-cash
#             print("withdraw succesful",self.__balance)
#         else:
#             print("not valid")
# b=bankccount("rahul",10000)
# b.set_dep(2000)
# b.set_with(10000)           







        