'''COMPOSITION
Composition is a strong "has-a" relationship where one class owns objects of another class.
If the container object is destroyed, the contained objects are also destroyed automatically.

Simple terms: Class A owns Class B completely, if A dies, B also dies '''


from typing import Optional


class Engine:
    
    def __init__(self, engine_type, horsepower) -> None:
        
        self.__engine_type = engine_type
        self.__horsepower = horsepower
        
        
    def get_details(self) -> str:
        return f"{self.__engine_type} Engine with ({self.__horsepower} HP)"
    
    def start(self) -> None:
        print(f"{self.__engine_type} engine started!")
        

# class Car (owns Engine - Composition) 

class Car:
    
    def __init__(self, brand, model, engine_type, horsepower) -> None:
        
        self.__brand: str = brand
        self.__model: str = model
        
        # COMPOSITION: Engine is created insite Car's constructor
        self.__engine = Engine(engine_type, horsepower)
        
    
    def get_car_details(self) -> None:
        
        print(f"\nCar: {self.__brand}:{self.__model}")
        
        print(f"\nEngine: {self.__engine.get_details()}\n")
        
        
    def start_car(self):
        
        print(f"\nStarting {self.__brand} {self.__model}..!\n")
        
        self.__engine.start()
        
        print("\nCar is ready to drive!\n")
        
    
# Creating car object:
my_car = Car("Audi", "R8", "v10", "3700")

# Display car details:
my_car.get_car_details()
            
# Start the car:
my_car.start_car()
        


'''IMPORTANT'''   # When we deleet the car, the engine is also destroyed:

print("\n...Destroying the car....\n")

del my_car    # Car deleted, the engine is also deleted automatically


# Now we cannot access the engine separately; it was part of the car
# Engine has no independent existence outside of the car

print("\nCar and it's Engine both are destroyed.\n")
