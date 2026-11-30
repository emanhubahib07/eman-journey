class Student:
    def __init__(self, name, age, course, grade):
        self.name = name
        self.age = age
        self.course = course
        self.grade = grade

    def check_grade(self):
        if self.grade >= 90:
            print("Excellent!")
        elif self.grade >= 75:
            print("Passed!")
        else:
            print("Failed!")
    def display_info(self):
        print("===== Student Information =====")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Course: {self.course}")
        print(f"Grade: {self.grade}")
    
student1 = Student("Emman", 19, "BSIT", 91)
student2 = Student("Rodelons", 20, "BSIT", 82)

student1.display_info()
student1.check_grade()
student2.display_info()
student2.check_grade()