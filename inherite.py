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