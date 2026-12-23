# #OOPS Employee management system
# #Class and Object: Create a class Employee with attributes name, salary
# #Encapsulation: (__salary), getter adn setter methods, setter should not allow negative salary
# #Inheritance: Create a subclass Manager that inherits from Employee and has an additional attribute department
# #Polymorphism(Method Overriding): Create a method calculate_bonus() in both parent and child class
# # Employee Bonus: 5% of salary
# # Manager bonus:  10% of salary
# # Abstraction: Create a class "Work" as Abstract class and create one ,ethod "do_work".
# # Make "employee" inherit from work and implement "do_work" method
# # Constructor: Use __init__ for attributes and super() to call the parent constructor

# from abc import ABC, abstractmethod
# #Abstraction: Create a class "Work" as Abstract class and create one ,ethod "do_work".
# class Work(ABC):
#     @abstractmethod
#     def do_work(self):
#         pass
# #Parent Class: Employee
# class Employee(Work):
#     def __init__(self, name, salary):
#         self._name = name
#         self._salary = salary

#     #getter Method for salary
#     def get_salary(self):
#         return self._salary
    
#     #setter Method for salary
#     def set_salary(self, salary):
#         if salary >= 0:
#             self._salary = salary
#             print("Salary updated")
#         else:
#             print("Invalid salary")

#     def calculate_bonus(self):
#         return self._salary * 0.05

#     #Abstract method implementation
#     def do_work(self):
#         print(f"{self._name} is doing employee work.")

# class Manager(Employee):
#     def __init__(self, name, salary, department):
#         super().__init__(name, salary)
#         self.department = department

#     def get_department(self):
#         return self.department

#     def calculate_bonus(self):
#         return self.get_salary() * 0.10
    
#     def do_work(self):
#         print(f"{self._name} is managing the {self.department} department.")
# print("Employee details:")
# e1 = Employee("A", 50000)
# print(e1._name)
# print("Salary:", e1.get_salary())
# print("Bonus:", e1.calculate_bonus())
# e1.do_work()
# e1.set_salary(60000)
# print("Updated Salary:", e1.get_salary())
# e1.set_salary(-10000)  # Invalid salary

# print("Manager details:")
# m1 = Manager("B", 70000, "HR")
# print(m1._name)
# print("Salary:", m1.get_salary())
# print("Department:", m1.get_department())
# print("Bonus:", m1.calculate_bonus())
# m1.do_work()
# m1.set_salary(60000)
# print("Updated Salary:", m1.get_salary())
# m1.set_salary(-10000)