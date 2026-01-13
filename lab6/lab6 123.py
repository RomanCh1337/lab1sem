class Vehicle:
    def init(self, make, model):
        self.make = make
        self.model = model

    def get_info(self):
        return f"Марка: {self.make}, Модель: {self.model}"


class Car(Vehicle):
    def init(self, make, model, fuel_type):
        super().init(make, model)
        self.fuel_type = fuel_type

    def get_info(self):
        return f"Марка: {self.make}, Модель: {self.model}, Тип топлива: {self.fuel_type}"


make = input("Введите марку авто: ")
model = input("Введите модель: ")
fuel = input("Введите тип топлива: ")

car = Car(make, model, fuel)

print("Информация об авто:")
print(car.get_info())