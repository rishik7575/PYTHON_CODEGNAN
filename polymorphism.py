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


class teacher:
    def work(self):
        print("Teacher teaches students")
class doctor:
    def work(self):
        print("Doctor treats patients")        

def perform_work(person):
    person.work()

t=teacher()
d=doctor()
perform_work(t)
perform_work(d)    
