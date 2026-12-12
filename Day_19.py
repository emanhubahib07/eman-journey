class Employee:
    def work(self):
        print("Employee is working!")

class Developer(Employee):
    def work(self):
        super().work()
        print("Developer is writing code!")

class Designer(Employee):
    def work(self):
        print("Designer is creating design!")

class ItSupport(Employee):
    def work(self):
        print("IT Support is fixing technical issues!")

Developer1 = Developer()
Designer1 = Designer()
ItSupport1 = ItSupport()

employees = [Developer1, Designer1, ItSupport1]

for employee in employees:
    employee.work()