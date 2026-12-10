'''AGGREGATION:
Aggregation is a weak "has-a" relationship where one class contains objects of another class,
BUT the contained objects can survive independently even if the container is destroyed.

Simple terms: "Class A has Class B, but B can exist without A" '''


from typing import List

# Student class (can exist independently)

class Student:
    
    def __init__(self, name: str, roll_no: int) -> None:
        
        self.__name: str = name
        self.__roll_no: int = roll_no
    
    def get_name(self):
        return self.__name
        
    def get_roll_no(self):
        return self.__roll_no
    
    
# Department class (contains Students :- Aggregation)

class Department:
    
    def __init__(self, dept_name: str) -> None:
        
        self.__dept_name: str = dept_name
        
        self.__students: List[Student] = []
        
        
    def add_student(self, student: Student) -> None:
        
        self.__students.append(student)
    
    
    def show_students(self) -> None:
        
        print(f"\nStudents in {self.__dept_name} Department:")
        
        for student in self.__students:
            
            print(f"\n  - {student.get_name()} (Roll no: {student.get_roll_no()})\n")



# Creating Student object (They exist independently)

student1 = Student("Rahul", 107)
student2 = Student("Kirti", 104)
student3 = Student("Aryan", 100)
student4 = Student("Shreya", 110)


# Creating Department object

cs_dept = Department("Computer Science")


'''Aggregation happening here!'''  # Adding students to department: 

cs_dept.add_student(student1)
cs_dept.add_student(student2)
cs_dept.add_student(student3)
cs_dept.add_student(student4)


# Display students:

cs_dept.show_students()


'''IMPORTANT'''  # even if we delete the Department the students will still exist:

del cs_dept  # Department deleted


# Students are still alive and can be used:

print(f"\nStudents still exist: {student1.get_name(), student2.get_name(), student3.get_name(), student4.get_name()}\n")
