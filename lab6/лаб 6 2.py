class Vehicle:
    def __init__(self, make, model):
        self.make = make
        self.model = model

    def get_info(self):
        return f"Транспортное средство: марка = {self.make}, модель = {self.model}"


class Car(Vehicle):
    def __init__(self, make, model, fuel_type):
        super().__init__(make, model)
        self.fuel_type = fuel_type

    def get_info(self):
        return (f"Автомобиль: марка = {self.make}, "
                f"модель = {self.model}, "
                f"тип топлива = {self.fuel_type}")

print("\nСоздание транспортного средства")

make = input("Введите марку автомобиля: ")
model = input("Введите модель автомобиля: ")
fuel = input("Введите тип топлива: ")

car = Car(make, model, fuel)

print("\nИнформация о транспортном средстве:")
print(car.get_info())
