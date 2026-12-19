# class bankaccount:
#     def __init__(self,account_holder,balance):
#         self.account_holder=account_holder
#         self._balance=balance


# b=bankaccount("Rahul",5000)
# print(b.account_holder)
# print(b._balance)

############################################################################################################################

# class student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.__marks=marks

# s=student("Rahul",20)
# print(s.name)
# print(s._student__marks)


############################################################################################################################


# class student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.__marks=marks
#     def get_marks(self):
#         return self.__marks

# s=student("rahul",20)
# print(s.get_marks())
# print(s.name )   

############################################################################################################################


# class bankaccount:
#     def __init__(self,name,marks):
#         self.name=name
#         self.__marks=marks
#     def get_marks(self):
#         return self.__marks
#     def set_marks(self,marks):
#         self.__marks=marks
# b=bankaccount("Rahul",23)
# print("Name:",b.name)
# print("old marks:",b.get_marks())
# b.set_marks(90)
# print("new marks:",b.get_marks())

############################################################################################################################

# class bankaccount:
#     def __init__(self,account_holder,balance):
#         self.account_holder=account_holder
#         self.__balance=balance
#     def get_balance(self):
#         return self.__balance

#     def set_balance(self,balance):

#         if balance>=0:
#             self.__balance=balance    
#         else:
#              pass

# b=bankaccount("rahul",5000)
# # print("current balance",b.get_balance())

# # b.set_balance(3000)
# # print("updated balance:",b.get_balance())
# # b.set_balance(-2000)
# # print("updated balance:",b.get_balance())

# b.set_balance(7000)
# b.set_balance(-500)
# b.set_balance(9000)

# print(b.get_balance())


############################################################################################################################


# class atm:
#     def __init__(self,balance):
#         self.__balance=balance


#     def get_balance(self):
#         return self.__balance
#     def withdraw(self,amount):
        
#         if amount>self.__balance:   
#             print("insufficient fund")
#         elif amount<=0:
#             print("invalid amount")
#         else:
#             self.__balance=self.__balance-amount
#             print("withdraw succesful")
# a = atm(10000)

# a.withdraw(3000)
# print("Remaining balance:", a.get_balance())  
# a.withdraw(9000)
# print("Remaining balance:", a.get_balance())  
# a.withdraw(-500)

# print("Remaining balance:", a.get_balance())            


############################################################################################################################


# class atm:
#     def __init__(self,balance):
#         self.__balance=balance
#     def get_balance(self):
#         return self.__balance
#     def deposit(self,amount):
#         self.amount=amount
#         if self.amount>0:
#             self.__balance=self.amount+self.__balance
#             print(self.__balance)
#         else:
#             print("invalid amount")
#     def withdraw(self,amount):
#         if amount   >self.__balance:
#             print("insufficient amount")
#         else:
#             print("withdraw succesful")
#             self.__balance=self.__balance-amount
#             print(self.__balance)     
# a = atm(10000)

# a.deposit(5000)
# a.withdraw(3000)
# a.deposit(-500)

# print("Final balance:", a.get_balance())