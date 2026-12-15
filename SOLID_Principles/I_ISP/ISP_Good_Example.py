
from abc import ABC, abstractmethod

class Workable:
    
    def work(self):
        pass

class Eatable:
    
    def eat(self):
        pass
    
    
class Employee(Workable, Eatable):
    
    def work(self):
        print("\nEmployees are working hard in their shifts!")
    
    def eat(self):
        print("\nEmployee is eating in the break time.\n")
        

class Robot(Workable):
    
    def work(self):
        print("\nRobots are working day and night!\n")
        


e = Employee()
e.work()
e.eat()


r = Robot()
r.work()
