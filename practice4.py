# class Mobile:
#     def __init__(self,brand,price):
#         self.brand=brand
#         self.price=price

# m1=Mobile("samsung",20000)        
# m2=Mobile("apple",80000)

# print("BRAND:",m1.brand)
# print("price:",m1.price)

# print("BRAND:",m2.brand)
# print("price:",m2.price)

##############################################################################################

# class employee:
#     def __init__(self,name,age,salary):
#         self.name=name
#         self.age=age
#         self.salary=salary


# e1=employee("rahul",25,30000)
# e2=employee("rishik",21,100000000000)     

# print("details:",e1.name,e1.age,e1.salary)
# print("details:",e2.name,e2.age,e2.salary)

##############################################################################################

# class student:
#     def __init__(self,name,age,marks):
#         self.name=name
#         self.age=age
#         self.marks=marks

#     def display(self):
#         print(self.name,self.age,self.marks)
      
# s1=student("rishik",21,90)
# s2= student("rahul",22,85)
# s3=student("arun",20,95)      


# s1.display()
# s2.display()
# s3.display()

##############################################################################################

# class Student:
#     def __init__(self, name):
#         self.name = name
#         print("Constructor executed")

#     def display(self):
#         print("Hello", self.name)


# s1 = Student("Rishik")
# s1.display()
# # s1.display()


##############################################################################################

# class employee:
#     def __init__(self,name,salary,department):
#         self.name=name
#         self.salary=salary
#         self.department=department
#     def annual_salary(self):
#         print("Details",self.name ,self.salary*12 ,self.department)  

# e1=employee("rahul",40000,"IT")
# e2=employee("rishik",1000000000,"CEO")

# e1.annual_salary()
# e2.annual_salary()


##############################################################################################



# class BankAccount():
#     def __init__(self,account_holder,balance):
#         self.account_holder=account_holder
#         self.balance=balance
#     def deposit(self,amount):
#         self.balance= amount+self.balance 
#         print("current balance:",self.balance)
#     def withdraw(self,withdraw):
#         self.withdra=withdraw
#         if withdraw<=self.balance:
#             self.balance=self.balance-self.withdra
#             print("available balance is:",self.balance)
#         else:
#             print("Insufficient balance") 

# b1=BankAccount("rishik",5000)
# b1.deposit(2000)
# b1.withdraw(1500)
# print("Final Balance:", b1.balance)         



##############################################################################################  


# class book:
#     def __init__(self,book_name,author,price,available):
#         self.book_name=book_name
#         self.author=author
#         self.price=price
#         self.available=available

#     def display(self):
#         print(self.book_name)   
#         print("Author:", self.author)
#         print("Price:", self.price)
#         print("Available:", self.available)
#     def borrow_book(self):
#         if self.available :
#             print("Book borrowed successfully")
#         else:
#             print("Book is not available")


# b1=book("python basics","john",500,True)   
# b2=book("sql basics","david",400,False)  


# b1.display()
# b1.borrow_book()
# b2.display()  
# b2.borrow_book()
              
     

##############################################################################################  





# class Student:
#     def __init__(self,name,maths,science,english):
#         self.name=name
#         self.maths=maths
#         self.science=science
#         self.english=english
#     def total_marks(self):
#         return self.maths+self.science+self.english
        
#     def percentage(self):
#         self.percent= ((self.maths+self.science+self.english)/300)*100
#         return self.percent
#     def result(self):
#         if self.persent() >= 40:
#             return("pass")
#         else:
#             return("fail")
    

# s1=Student("rishik",80,75,90)
# s2=Student("rahul",30,35,25)        

# print(s1.total_marks())
# print(s1.percentage())
# print(s1.result())

# print(s2.total_marks())
# print(s2.percentage())
# print(s2.result())


##############################################################################################  



