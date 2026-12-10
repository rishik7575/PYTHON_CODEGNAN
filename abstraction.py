# from abc import ABC, abstractmethod
# class Employess(ABC):
#     def __init__(self,name):
#         self.name=name
#     def display(self):
#         print("emp name",self.name)  
#     @abstractmethod                                ##using abstractionmethod to perform abstraction
#     def claiculate_salery(self):                   ##we use pass because we should not define anything in abstract calling methon
#         pass                                        
# class developer(Employess):                        ##always abstract method is called and declared in child class
#     def claiculate_salery(self):
#         print("salery is 50000")

# d=developer("rahul")                                
# d.display()
# d.claiculate_salery()            


from abc import ABC, abstractmethod


class shape(ABC):
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimeter(self):
        pass
class rectangle(shape):
    def __init__(self,length,breath):
        self.leangth=length
        self.breath= breath
    def area(self):
        print("area:",self.leangth*self.breath)
    def perimeter(self):
        print("perimeter:", 2*(self.leangth+self.breath)  )

r=rectangle(10,5)
r.area()
r.perimeter()          

