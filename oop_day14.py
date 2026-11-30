class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        print(f"{self.brand} {self.model} {self.year}")
        
car1 = Car("Toyota", "Vios", 2022)
car2 = Car("Honda", "Civic", 2024)

car1.display_info()
print(car1.model)
print(car1.year)
print(car2.brand)
print(car2.model)
print(car2.year)
