class Student: #ito yung class
    def __init__(self, name, age, course, grade): #ito yung constructor
        #ito yung attributes
        self.name = name
        self.age = age
        self.course = course
        self.__grade = grade

        #getters
    def get_grade(self):
        return self.__grade
    #setter
    def update_grade(self, new_grade):
        if new_grade >= 0 and new_grade <= 100:
            self.__grade = new_grade
            return "Update Successful!"
        else:
            return "Invalid Grade!"
def add_student():
    Name = input("Enter your name: ")
    Age = int(input("Enter your age: "))
    Course = input("Enter your course: ")
    Grade = int(input("Enter your grade: "))
    new_student = Student(Name, Age, Course, Grade)
    students.append(new_student)
    print("Student Added Successfully!")

def search_student():
    search = input("Enter name: ")
    found = False

    for student in students:
        if search.lower() == student.name.lower():
            print(f"Student Found Successfuly!")
            print(f"Name: {student.name}")
            print(f"Age: {student.age}")
            print(f"Course: {student.course}")
            print(f"Grade: {student.get_grade()}")
            found = True
            break
    if not found:
        print("Student no found!")
def update_grade():
    search = input("Enter name: ")
    found = False

    for student in students:
        if search.lower() == student.name.lower():
            new_grade = int(input("Enter new grade: "))
            result = student.update_grade(new_grade)
            print(result)
            found = True
            break
    if not found:
        print("Student not found!")

def delete_student():
    search = input("Enter name to delete student!: ")
    Found = False

    for student in students:
        if search.lower() == student.name.lower():
            students.remove(student)
            print("Student Successfully remove!")
            Found = True
            break
    if not Found:
        print("Student not found!")

def count_student():
    print(f"Total of students: {len(students)}")

def average_grade():
    if len(students) == 0:
        print("No student available!")
    else:
        total_grade = 0
        for student in students:
            total_grade += student.get_grade()           
        average = total_grade / len(students)
    print(f"Student average grade: {average}")

student1 = Student("Emman", 20, "BSIT", 90)
student2 = Student("John", 11, "BSIT", 83)

students = [student1, student2]



while True:
    print("==== Student Management System With OOP ====")
    print("[1] ADD STUDENT")
    print("[2] DISPLAY STUDENT")
    print("[3] SEARCH STUDENT")
    print("[4] UPDATE STUDENT")
    print("[5] DELETE STUDENT")
    print("[6] COUNT STUDENT")
    print("[7] AVERAGE GRADE")
    print("[8] EXIT")
    choice = int(input("Enter number: "))

    if choice == 1:
        add_student()
    elif choice == 2:
        if len(students) == 0:
            print("No student availlable!")
        else:
            for student in students:
                 print(f"Name: {student.name}")
                 print(f"Age: {student.age}")
                 print(f"Course: {student.course}")
                 print(f"Grade: {student.get_grade()}\n")

    elif choice == 3:
        search_student()
    elif choice == 4:
        update_grade()
    elif choice == 5:
        delete_student()
    elif choice == 6:
        count_student()
    elif choice == 7:
        average_grade()
    elif choice == 8:
        print("Thank your for using my SMS with OOP")
        break
    else:
        print("Invalid please try again!")


    while True:
        again = input("Do you want to try again? y/n")
        if again.lower() == 'y':
            break
        elif again.lower() == 'n':
            print("Thank you for using my SMS with OOP")
            exit()
        else:
            print("Invalid y/n only!")
