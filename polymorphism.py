# class car:
#     def start(self):
#         print("Car starts with a key")
# class bike:
#     def start(self):
#         print("Bike starts with a button")

# c=car()
# c.start()
# b=bike()
# b.start()                


################################################################################################################################################


# class teacher:
#     def work(self):
#         print("Teacher teaches students")
# class doctor:
#     def work(self):
#         print("Doctor treats patients")        

# def perform_work(person):
#     person.work()

# t=teacher()
# d=doctor()
# perform_work(t)
# perform_work(d)    

################################################################################################################################################



# class python:
#     def learn(self):
#         print("Learning Python")
# class java:
#     def learn(self):
#         print("Learning java")
# class sql:
#     def learn(self):
#         print("Learning sql")      

# a=[python(),java(),sql()]

# for b in a:
#     b.learn()

# p=python()
# j=java()
# s=sql()
# b.learn(p) 
# b.learn(j) 
# b.learn(s)


##############################################################################################################################

# class animal:
#     def __init__(self,name):
#         self.name=name
#     def sound(self):
#         print("Animal makes a sound")    

# class dog(animal):
#     def __init__(self,name):
#        super().__init__(name)
#     def sound(self):
#        print(self.name,"Dog barks")
# class Cat(animal) :
#    def __init__(self, name):
#       super().__init__(name)
#    def sound(self)    :
#       print(self.name,"cat meow")
# a=[dog("leo"),Cat("cccc")]

# for c in a :
#    c.sound()
   
###########################################################################################################################


# class payment:
#     def __init__(self,amount):
#         self.amount=amount
#     def process_payment(self):
#         print("Processing payment")
# class upi(payment):
#     def __init__(self, amount,upi_id):
#         self.upi_id=upi_id
#         super().__init__(amount)

#     def process_payment(self):
#         print("UPI payment successful")         
# class Card(payment):
#     def __init__(self, amount,card_number):
#         super().__init__(amount) 
#         self.card_number=card_number
#     def process_payment(self):
#         print("Card payment successful") 

# payments=[upi(1000,202020),Card(3000,747483839393)] 
# for p in payments:
#     p.process_payment()                        


###########################################################################################################################


# class employee:
#     def __init__(self,name,salary):
#         self.name=name
#         self.salary=salary
#     def calculate_bonus(self,bonus):
#         self.bonus=(self.salary*5)/100
#         print("Employee bonus:",)    
# class manager(employee):
#     def __init__(self, name, salary):
#         super().__init__(name,salary)
#     def calculate_bonus(self):
#         self.bonus=(self.salary*20)/100
#         print("Manager bonus:",self.bonus)

# class developer(employee):
#     def __init__(self, name, salary):
#         super().__init__(name, salary)
#     def calculate_bonus(self):
#         self.bonus=(self.salary*10)/100
#         print("Developer bonus:",self.bonus)
# e=employee("sai",50000)
# m=manager("Rahul",100000)     
# d=developer("harsh",70000)

# # e.calculate_bonus()
# m.calculate_bonus()
# d.calculate_bonus()

# employee.calculate_bonus(e)


###########################################################################################################################


# class shape:
#     def __init__(self,name):
#         self.name=name
#     def calculate_area(self):    
#         print("Area calculation not defined")
# class rectangle(shape):
#     def __init__(self,name, length,width):
#         self.length=length
#         self.width=width
#         super().__init__(name)
#     def calculate_area(self):
#         return self.length*self.width
# class circle(shape):
#     def __init__(self, name,radius):     
#         self.radius=radius
#         super().__init__(name)
#     def calculate_area(self):
#         area=3.14*self.radius*self.radius
#         return area


# r=rectangle("ww",20,40)
# c=circle("cc",30)
# print("The area of rectangle",r.calculate_area())
# print("The area of circle",c.calculate_area() )               
                


###########################################################################################################################


# class notification:
#     def __init__(self,reciver):
#         self.reciver=reciver
#     def send(self):
#         print("Sending notification")
# class email(notification):
#     def __init__(self, reciver,subject):
#         self.subject=subject            
#         super().__init__(reciver)
#     def send(self):
#          print("Reciver name:",self.reciver)
#          print("Subject:",self.subject)
# class sms(notification):
#     def __init__(self, reciver,message):
#         self.message=message           
#         super().__init__(reciver)
#     def send(self):
#         print("Reciver name:",self.reciver)
#         print("Message:",self.message)

# n=notification("Rahul")
# e=email("rahul","transection of 40 done to sai")     
# s=sms("Rahul"," 40rs is debeted as 12th")       

# n.send()
# e.send()
# s.send()


###########################################################################################################################


# class vehicle:
#     def __init__(self,brand):
#         self.brand=brand
#     def rental_info(self):
#         print( "Vehicle rental details"   )
# class car(vehicle):
#     def __init__(self,brand,seats):
#         super().__init__(brand)
#         self.seats=seats
#     def rental_info(self):
#         super().rental_info()
#         print(self.brand)
#         print(self.seats)
# class bike(vehicle):
#     def __init__(self, brand,engine):   
#         super().__init__(brand)
#         self.engine=engine
#     def rental_info(self):
#         super().rental_info()
#         print(self.brand)
#         print(self.engine)

# c=car("bmw",4)    
# b=bike("yamaha","v4")
# c.rental_info()
# b.rental_info()              


###########################################################################################################################


# class employee:
#     def __init__(self,name):
#         self.name=name
#     def calculate_rating(self):
#         return "Average"   
# class developer(employee):
#     def __init__(self, name,bug_fix):
#         super().__init__(name)
#         self.bug_fix=bug_fix
#     def calculate_rating(self):
#         if self.bug_fix>=20:
#             return "Excellent"
#         else:
#             return "Good"
# class tester(employee):
#     def __init__(self, name,test_cases):
#         super().__init__(name)
#         self.test_cases=test_cases
#     def calculate_rating(self):
#         if self.test_cases>=50:
#             return "Excellent"
#         else:
#             return "good"
# d=developer("app",70)
# t=tester("web",40)
# print("developer rating:",d.calculate_rating())
# print("tester rating:",t.calculate_rating())


###########################################################################################################################        


# class tr:
#     def __init__(self,name,salary):
#         self.name=name
#         self.salary=salary

# t=tr("r",2)
# print(t.name)
# print(t.salary)

###########################################################################################################################        