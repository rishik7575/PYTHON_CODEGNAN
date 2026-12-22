# # NUMPY --> numerical python

# # it is an python library which is used to do mathematical operations efficiently
# # ND array(N-Dimensional array) (vectors)

# # import numpy as np
# # numbers =np.array([10,20,30,40])
# # result=numbers*2
# # print(result)

# # why is numpy better

# # faster numerical computations
# # supports vectorized operations
# # used for ml model calculations

# # creating Numpy arrays
# # 1D array
# # import numpy as np
# # arr=np.array([10,20,30,40,50])
# # print(arr)
# # print(arr.ndim)
# # print(arr.shape)
# # print(arr.dtype)



# # 2D ARRAY

# # import numpy as np

# # arr = np.array([
# #     [10, 20, 30, 40, 50],
# #     [12, 34, 55, 77,35]
# # ])

# # print(arr)
# # print(arr.ndim)
# # print(arr.shape)
# # print(arr.dtype)
# # print(arr.size)

# #  special Numpy array creation
# # this functions are frequently used in ml and dl
# # np.zeros()



# # import numpy as np
# # arr=np.ones((2,3))
# # print(arr)

# # np.full() - creates an array containing a constant value

# # import numpy as np
# # arr= np.full((2,3),7)
# # print(arr)


# # np.eye() - creates an identity matrix matrix operations and linear algebra
# # an identity matrix contains 1 on the main diagonal and 0 everywhere else


# # Nimpy random Module

# # random number generation is important in ml because models often use random 
# # initilization, shuffling,sampling
# # random() - generates random floating point values b/w 0 and 1

# # uniform() - it generates random values within a specified range 

# # choice() - it generates random numbers following a standard normal distribution
# # mean =0, sd=1
# # seed() - makes random results reproucible

# import numpy as np

# a=np.array([
#     [10,20,30],
#     [40,50,60],
#     [70,80,90]
# ])
# print(np.sum(a,axis=0))



#OOPS Employee management system
#Class and Object: Create a class Employee with attributes name, salary
#Encapsulation: (__salary), getter adn setter methods, setter should not allow negative salary
#Inheritance: Create a subclass Manager that inherits from Employee and has an additional attribute department
#Polymorphism(Method Overriding): Create a method calculate_bonus() in both parent and child class
# Employee Bonus: 5% of salary
# Manager bonus:  10% of salary
# Abstraction: Create a class "Work" as Abstract class and create one ,ethod "do_work".
# Make "employee" inherit from work and implement "do_work" method
# Constructor: Use __init__ for attributes and super() to call the parent constructor

from abc import ABC, abstractmethod
#Abstraction: Create a class "Work" as Abstract class and create one ,ethod "do_work".
class Work(ABC):
    @abstractmethod
    def do_work(self):
        pass
#Parent Class: Employee
class Employee(Work):
    def __init__(self, name, salary):
        self._name = name
        self._salary = salary

    #getter Method for salary
    def get_salary(self):
        return self._salary
    
    #setter Method for salary
    def set_salary(self, salary):
        if salary >= 0:
            self._salary = salary
            print("Salary updated")
        else:
            print("Invalid salary")

    def calculate_bonus(self):
        return self._salary * 0.05

    #Abstract method implementation
    def do_work(self):
        print(f"{self._name} is doing employee work.")

class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

    def get_department(self):
        return self.department

    def calculate_bonus(self):
        return self.get_salary() * 0.10
    
    def do_work(self):
        print(f"{self._name} is managing the {self.department} department.")
print("Employee details:")
e1 = Employee("A", 50000)
print(e1._name)
print("Salary:", e1.get_salary())
print("Bonus:", e1.calculate_bonus())
e1.do_work()
e1.set_salary(60000)
print("Updated Salary:", e1.get_salary())
e1.set_salary(-10000)  # Invalid salary

print("Manager details:")
m1 = Manager("B", 70000, "HR")
print(m1._name)
print("Salary:", m1.get_salary())
print("Department:", m1.get_department())
print("Bonus:", m1.calculate_bonus())
m1.do_work()
m1.set_salary(60000)
print("Updated Salary:", m1.get_salary())
m1.set_salary(-10000)