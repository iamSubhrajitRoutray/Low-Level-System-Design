'''ABSTRACTION

Abstraction is about reducing complexity.
You expose only the necessary details to the user and hide all the complicated internal logic.
The user doesn't need to know how things work inside, just that they work.'''


from abc import ABC, abstractmethod


class Shape(ABC):
    
    @abstractmethod
    def perimeter(self):
        pass
    
    @abstractmethod
    def area(self):
        pass


    
class Rectangle(Shape):
    
    def __init__(self, lenght: int, breadth: int):
        
        self.lenght = lenght
        
        self.breath = breadth
        
        print(f"\nGiven: Lenght: {self.lenght}, Breadth: {self.breath}")
        
    
    def perimeter(self):
        
        print(f"\nPerimeter of Rectangle = {2 * (self.lenght + self.breath)}\n")
        
    
    
    def area(self):
        
        print(f"Area of Rectangle = {self.lenght * self.breath}\n")
        



class Circle(Shape):
    
    from math import pi
    
    def __init__(self, radius: int):
        
        self.radius = radius
    
        print(f"\nGiven radius: {self.radius}\n")
    
    def perimeter(self):
    
        print(f"Perimeter of Circle = {round((2 * self.pi * self.radius), 2)}\n")
        
    def area(self):
        
        print(f"Area of Circle = {round(self.pi * (self.radius ** 2), 2)}\n")



# MAIN/DRIVER CODE:

'''RECTANGLE'''
rec = Rectangle(5, 2)
rec.perimeter()
rec.area()



'''CIRCLE'''
cir = Circle(5)
cir.perimeter()
cir.area()
    
    