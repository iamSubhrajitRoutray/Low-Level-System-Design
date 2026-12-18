'''INHERITANCE

Inheritance allows one class to acquire the properties and methods of another class.
This avoids writing the same code again and again, and makes your codebase much cleaner.

• Parent class (also called base class) contains common, shared features
• Child class (also called derived class) inherits everything from the parent
• Child class can also add its own new attributes and methods on top
• Changes made in the parent class automatically reflect in child classes

• Real life example:
Animal class has eat() and sleep(). Dog and Cat inherit these, and Dog adds bark(), Cat adds meow()'''


# Parent: Super class

class Animal:
    
    def __init__(self, name: str, age: int):
        
        self.__name = name
        self.__age = age
    
    def get_name(self) -> str:
        return self.__name
    
    def get_age(self) -> int:
        return self.__age
    
    def eat(self) -> None:
        print(f"\n{self.__name} is eating...")
    
    def sleep(self) -> None:
        print(f"\n{self.__name} is slpeeing.")
    


class Dog(Animal):   # Dog "is-a" Animal.
    
    def __init__(self, name: str, age: int, breed: str):
        super().__init__(name, age)
        self.__breed = breed
        
    def get_breed(self):
        return self.__breed 
    
    def bark(self) -> None:
        print(f"\n{self.get_name()} is braking...Bhoww !! Bhoww !!\n")
    
    def playing(self) -> None:
        print(f"{self.get_name()} is playing fetch...!\n")
        


# Test Case:

my_dog = Dog("shibu", 5, "shiba inu")

my_dog.sleep()
my_dog.eat()
my_dog.bark()
my_dog.playing()
