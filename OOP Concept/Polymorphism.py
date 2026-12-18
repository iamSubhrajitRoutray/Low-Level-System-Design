'''POLYMORPHISM

"Poly" means many, "morph" means forms.
Polymorphism allows the same method name to behave differently depending on which object calls it.
This makes your code highly flexible and extensible.

• Same method name works differently for different classes
• You don't need to remember multiple method names for similar actions
• Method Overriding: Child class provides its own version of a parent's method

Real life example:
A "draw()" method on a Circle draws a circle, on a Rectangle it draws a rectangle - same name, different behavior'''


class Animal:
    
    def __init__(self, name: str, age: int):
        
        self.name = name
        self.age = age
    
    def eat(self):
        print("\nI am eating\n")
        
    def sleep(self):
        print(f"\nI am sleeping\n")
  
    


class DOG(Animal):
    
    def __init__(self, name: str, age: int, breed: str):
        super().__init__(name, age)
        self.breed = breed
    
    def bark(self):
        print(f"\n{self.name} is barking...bhoww....bhowww\n")
    
    def display(self):
        
        print(f"\nMy name is {self.name} and my age is {self.age}\n")




class CAT(Animal):
    
    def __init__(self, name: str, age: int):
        super().__init__(name, age)
    
    def call(self):
        print(f"\n{self.name} is calling..meoww....meowwww\n")
    
    def meow(self):
        print(f"\nMy name is {self.name} and my age is {self.age}\n")
        
        

# Test Case:

dg = DOG("Ryu", 4,"shiba inu")
dg.display()
dg.bark()


ct = CAT("Kiki", 3)
ct.call()
ct.meow()