
from abc import ABC, abstractmethod

class Employee(ABC):
    
    @abstractmethod
    def eat(self):
        pass
    
    @abstractmethod
    def work(self):
        pass


class Worker(Employee):
    
    def eat(self):
        print("\nEmployee is eating in the break time")
    
    def work(self):
        print("\nEmployees are working hard in their shifts\n")


class Robot(Employee):
    
    def work(self):
        print("\nRobots are working day and night\n")

    def eat(self):
        raise Exception("Robota cannot eat!")



w = Worker()
w.eat()
w.work()
            

r = Robot()
r.eat()
