# # oops : employee management system

# ##class and object: creat a class employeewith employee name and slaary
# #encapsulation: (__salary). getter and setter method. Setter should not aloow negative salary
# #inheritance: creat a class manager inheritinf from employee. Add "department" as a variable
# #polimorphism


# from abc import ABC, abstractclassmethod
# #abstract clas
# class work(ABC):
#     @abstractclassmethod
#     def do_work(slef):
#         pass
# #parent class
# class employee(work):
#     def __init__(self,name,salary):
#         self.name=name
#         self.__salary=salary
#     #getter method
#     def get_salary(self):
#         return self.__salary
      
#     def set_slary(self,salary):
#         if salary>=0:
#             self.__salary=salary
#             print("salary updated")
#         else:
#             print("invalid update")
#     def claiculate_bonus(self):
#         return self.__salary * 0.05
#     #abstract method implementation
#     def do_work(self):
#         print(self.name , "is doing employee work")

# class manager(employee):
#     def __init__(self, name, salary,department):
#         super().__init__(name,salary)
#         self.department=department
#     def claiculate_bonus(self):
#         return self.get_salary() * 0.10
#     def do_work(self):
#         print(self.name, "is manager dept.")


# # e1 = employee("r",10000)
# # print(e1.name)
# # print(e1.get_salary())
# # print(e1.claiculate_bonus())
# # e1.do_work()
# # e1.set_slary(60000)
# # print("updated salary is:", e1.get_salary())
# # e1.set_slary(-8888)         
        
    
# m1=manager("s",7000,"AI")
# print(m1.name)
# print(m1.get_salary())
# print(m1.claiculate_bonus())
# m1.do_work()
# m1.set_slary(160000)
# print("updated salary is:", m1.get_salary())
