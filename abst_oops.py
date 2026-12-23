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







# class employee:
#     def __init__(self,emp_name,salary):
#         self.emp_name=emp_name
#         self.salary=salary
# class manager(employee):
#     def __init__(self, emp_name, salary,department):
#         super().__init__(emp_name,salary)
#         self.department=department
#     def info(self):
#         print(self.emp_name,self.salary,self.department)    

# m=manager("r",2,"cd")
# m.info()


# class vehicle:
#     def __init__(self,name,price):
#         self.name=name
#         self.price=price
#     def calculate_tax(self):
#         tax=self.price*0.05
#         print(tax)  
# class car(vehicle):
#     def __init__(self,name,price,car_type):
#         super().__init__(name,price)
#         self.car_type=car_type
#     def calculate_tax(self) :
#         tax=self.price*0.10
#         print(tax)  
# v=vehicle("bmw",1550)
# v.calculate_tax()
# c=car("s",2888,"suv")
# c.calculate_tax()


# class employee:
#     def __init__(self,name,salary):
#         self.name=name
#         self.salary=salary
#     def calculate_bonus(self):
#         bonus=self.salary*0.05
#         print(bonus) 
# class manager(employee):
#     def __init__(self, name, salary,department):
#         super().__init__(name, salary)           
#         self.department=department
#     def calculate_bonus(self):
#         bonus=self.salary*0.15
#         print(bonus)
# e=employee("r",1000)
# e.calculate_bonus()
# m=manager("s",3000,"ws")
# m.calculate_bonus()            


# from abc import ABC,abstractmethod

# class payment(ABC):
#     @abstractmethod
#     def pay(self):
#         pass
# class upi(payment):
#     def pay(self):
#         print("uip payment")
# class card(payment):
#     def pay(self):
#         print("card payment")
# u=upi() 
# u.pay()
# c=card()
# c.pay()       

# from abc import ABC,abstractmethod
# class HospitalWork(ABC):
#     @abstractmethod
#     def perform_duty(self):
#         pass

# class employee(HospitalWork):
#     def __init__(self,emp_name,salary):
#         self.emp_name=emp_name
#         self.__salary=salary
       
#     def get_salary(self):
#         return self.__salary
#     def set_salary(self,salary):
#         if salary>=0:
#             print(self.__salary)
#         else:
#             pass
#     def info(self):
#             print(self.emp_name)
#             print(self.get_salary())     
#     def perform_duty(self):
#         print("employee performing duety")
#     def calculate_bonus(self):
#         self.__salary=self.__salary*0.05
#         print(self.__salary)
        
# class doctor(employee):
#     def __init__(self, emp_name, salary,specialization):
#         super().__init__(emp_name, salary)
#         self.specialization=specialization
#     def perform_duty(self):
#         print("doctorm perform duety")
#     def info(self):
#             print(self.emp_name)
#             print(self.get_salary()) 
#             print(self.specialization)    
#     def calculate_bonus(self):
#             self.__salary=self.get_salary()*0.15
#             print(self.__salary)

# e=employee("r",10)
# e.info()
# e.perform_duty()
# e.calculate_bonus()

# d=doctor("s",30,"bds")
# d.info()
# d.perform_duty()
# d.calculate_bonus()


# from abc import ABC,abstractmethod

# class library(ABC):
#    @abstractmethod
#    def info(self):
#         pass
# class child(library):
#     def info(self,book_name,quantity):

# from abc import ABC,abstractmethod

# class library:
#     def __init__(self,name,quantity,price):
#         self.name=name
#         self.__quantity=quantity
#         self.price=price
#         self.membership_attr = False
#     def get_quantity(self):
#         return self.__quantity
#     def set_quantity(self,amount):
#         if  amount>=0 :
#             self.__quantity=self.__quantity+amount
#             print("value updated",self.__quantity)
#         else:
#             print("not unpaded")
#     def cal(self):
#             if not self.membership_attr:
#              discount= self.price*0.05     
#              print(discount)   
# class premium_book(library):
#     def __init__(self,name,quantity,membership_attr,price):
#         super().__init__(name,quantity,price)        
#         self.membership_attr=membership_attr
    
#     def cal(self):
#         if self.membership_attr:
#             discount= self.price*0.15
#             print(discount)

# class borrow(ABC):
#     @abstractmethod
#     def borr(self):
#         pass
# class kid(borrow):
#     def borr(self,borr_book):
#         self.borr_book=borr_book
#         print("borrowed succesful",self.borr_book)

# l=library("r",20,30)
# l.get_quantity()
# l.set_quantity(40)
# l.cal()
# p=premium_book("s",77,True,30)
# p.cal()


# k=kid()
# k.borr("python")


# from abc import ABC,abstractmethod


# class cust:
#     def __init__(self,name,number,bill):
#         self.name=name
#         self.__number=number
#         self.bill=bill
       
#     def get_number(self):
#         return self.__number
#     def set_number(self,number):
#         if str(len(number))==10:
#             self.__number=str(number)
#             print("valid number",self.__number)
#         else:
#             print("invalid number")
#     def info(self):
#             print(self.name)
#             print(self.get_number())
        
# class prem(cust):
#     def __init__(self,name,number,mem_id,bill):
#         super().__init__(name,number,bill)
#         self.mem_id=mem_id  
#     def cal(self): 
#          disc=self.bill*0.15
#          self.bill-=disc
#          print(self.bill)
# class non_prem(cust):
#     def cal(self):
#           disc=self.bill*0.05
#           self.bill-=disc
#           print(self.bill)
# class paymet(ABC):
#     @abstractmethod
#     def process(self):
#         pass
# class upi(paymet):
#     def process(self):
#         print("paymnet done to upi:")
# class card(paymet):
#     def process(self):
#         print("paymnet done to card:")


# c=cust("r",7569559330,3000)
# c.info()
# c.get_number()
# c.set_number('9347338231')

# p=prem("s",9876543211,101,4000)
# p.cal()

# n=non_prem("g",9876543213,6000)
# n.cal()


# c = card()
# c.process()


    