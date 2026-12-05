class Person: #parent class
    def __init__(self, name, age): #constractor
        self.name = name #attributes
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Position: {self.position}")

class Employee(Person):
    def __init__(self, name, age, position):
        super().__init__(name, age)
        self.position = position

employee1 = Employee("Emman", 20, "IT Support")

employee1.display_info()



