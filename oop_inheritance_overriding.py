class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is : {self.name}")
        print(f"My age is : {self.age}")

class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def introduce(self):
        super().introduce()
        print(f"I am taking: {self.course}")


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        super().introduce()
        print(f"I teach {self.subject}")

student1 = Student("Emman", 20, "BSIT\n")
student2 = Teacher("John", 14, "Python")
student1.introduce()
student2.introduce()

    