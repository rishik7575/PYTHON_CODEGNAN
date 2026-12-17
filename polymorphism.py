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
