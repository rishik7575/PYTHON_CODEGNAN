# class animal:
#     def eat(self):
#         print("animal is eating")
#     def sleep(self):
#         print("animal is sleeping")

# class dog(animal):
#     def bark(self):
#         print("dog is barking")


# d=dog()
# d.eat()
# d.sleep()
# d.bark()        



##################################################################################################################



# class vehicle:
    # def start(self):
    #     print("vehicle started")
    # def stop(self):
    #     print("vehicle stopped")

# class car(vehicle):
#     def drive(self):
#         print("car is driving")


# c1=car()
# c1.start()
# c1.stop()
# c1.drive()


# c2=car()
# c2.start()
# c2.stop()
# c2.drive()





###########################################################################################################################




# class employee:
#     def work(self):
#         print("Employee is working")
#     def attendence(self):
#         print("Employee attendance marked") 

# class manager(employee):
#     def conduct_meeting(self):
#         print("Manager is conducting a meeting")
#     def assign_task(self):
#         print("Manager assigned a task")    


# m=manager()
# m.work()
# m.attendence()
# m.conduct_meeting()
# m.assign_task()        



##############################################################################################################################


# class vehicle:
#       def start(self):
#             print("vehicle started")
#       def stop(self):
#             print("vehicle stopped")

# class bike(vehicle):
#       def ride(self):
#             print("Bike is riding")     
#       def apply_brake(self):
#             print("Bike stopped using brakes")


# b=bike()
# b.start()
# b.stop()
# b.ride()
# b.apply_brake()                        

#########################################################################################################################


# class person:
#     def show_name(self):
#         print("my name is rishik")

# class employee(person):
#     def show_salary(self):
#         print("salary is 10000000000000000000000000000000000") 
# class developer(employee)  :
#     def write_code(self):
#         print("dev is writing code")    



# d=developer()
# d.show_name()
# d.show_salary()
# d.write_code()                 


#########################################################################################################################



# class employee:
#     def attendence(self):
#         print("Employee attendance marked")
# class manager(employee):
#     def conduct_meeting(self):
#         print("Manager is conducting a meeting")  
# class developer(employee):
#     def write_code(self):
#         print("Developer is writing code")              


# m=manager()
# m.conduct_meeting()
# m.attendence()

# d=developer()
# d.attendence()
# d.write_code()



###########################################################################################

# class father:
#     def vehicle(self):
#         print("father owns a car")
# class mother:
#     def vehicle(self):
#         print("mother wons a scooter")  
# class child(mother,father):
#     def vehicle(self):
#             print("i owns a bike")    


# c=child()
# c.vehicle()
# father.vehicle(c)
# mother.vehicle(c)
# # c.vehicle()
# # c.vehicle()

# print(child.mro())


###########################################################################################


# class employee:
#     def salary(self):
#         print("Basic salary is 20000")  
# class manager(employee):
#     def salary(self):
#         print("Manager salary is 50000") 


# m=manager()
# m.salary()     

# employee.salary(m)


##############################################################################################################################


# class vehicle:
#     def start(self):
#         print("Vehicle engine started")
#     def fuel(self):
#         print("Vehicle uses fuel")
# class ElectricCar(vehicle):
#     def start(self):
#         print("Electric car started silently")
#     def charge(self):
#         print("Electric car is charging")        

# e=ElectricCar()
# e.start()
# e.fuel()
# e.charge()
# vehicle.start(e)        



##############################################################################################################################


# class person:
#     def display(self):
#         print("this is a person")
# class student(person):
#     def display(self):
#         print("this is a student")   
#         super().display()     


# s=student()
# s.display()        


##############################################################################################################################


# class person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def display_person(self):
#         print(self.name)
#         print(self.age)    
# class student(person):
#     def __init__(self, name, age,course):
#         self.course=course 
#         super().__init__(name,age)
#     def display_student(self):
#         print(self.course)
                
# s=student("rishik",21,"DS")
# s.display_person()
# s.display_student()


##############################################################################################################################


# class employee:
#     def __init__(self,name,basic_salary):
#         self.name=name
#         self.basic_salary=basic_salary
#     def display_employee(self):
#         print("Name:",self.name)
#         print("Basic Salary:",self.basic_salary)    
# class manager(employee):
#     def __init__(self, name, basic_salary,bonus):
#         super().__init__(name,basic_salary)
#         self.bonus=bonus
#     def calculate_salary(self):
#         total_salary=self.basic_salary+self.bonus 
#         print("Bonus:",self.bonus)   
#         print("Total Salary:",total_salary)

# m=manager("rahul",30000,2000)
# m.display_employee()
# m.calculate_salary()        



##############################################################################################################################



