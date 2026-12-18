''' ASSOCIATION:
Association is a connection between two or more classes that shows how their objects are related to each other.
When one class's object uses or interacts with another class's object,
that's association.'''

'''In simple terms class A knows about the class B and can use it'''


class Teacher:
    
    def __init__(self, name: str) -> None:
        
        self.__name: str = name   # Private
        
    
    def get_name(self) -> str:
        
        return self.__name
    
        
    def teach(self, student: "Student") -> None:
        
        print(f"\n{self.__name} is teaching {student.get_name()}\n")
        
        
    
class Student:
    
    def __init__(self, name: str) -> None:
        
        self.__name: str = name   # Private 
        
        
    def get_name(self) -> str:
        
        return self.__name
    
        
        
        
teacher1 = Teacher("Rahul sir")

student1 = Student("Karan")

teacher1.teach(student1)   # teach takes Student type as parameter
    

            
            