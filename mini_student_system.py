class Student: #ito yung class
    def __init__(self, name, age, course, grade): #ito yung constructor
        #ito yung attributes
        self.name = name
        self.age = age
        self.course = course
        self.__grade = grade

    def get_grade(self):
        return self.__grade
    
    def update_grade(self, new_grade):
        if new_grade >= 0 and new_grade <= 100:
            self.__grade = new_grade
            return "Update Successful!"
        else:
            return "Invalid Grade!"

    def check_grade(self): #ito naman yung method1
        if self.__grade >= 90:
            return "Excellent"
        elif self.__grade >= 75:
            return "Passed!"
        else:
            return "Failed!"
        
    def display_info(self): #method 2 ito
        remarks = self.check_grade()
        print("===== Student Information =====")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Course: {self.course}")
        print(f"Grade: {self.__grade}")
        print(remarks)

    def compare_grade(self, other_student):
        if self.__grade > other_student.__grade:
            return f"{self.name} has higher grade!"
        elif self.__grade < other_student.__grade:
            return f"{other_student.name} has higher grade!"
        else:
            return "Both have the same grade!"
            
student1 = Student("Emman", 19, "BSIT", 91) #ito yung object
student2 = Student("Rodelons", 20, "BSIT", 92)
student3 = Student("Angello", 21, "BSIT", 91)

print(student1.get_grade())
print(student1.update_grade(75))
print(student1.get_grade())
student1.display_info()
