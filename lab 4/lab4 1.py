import math

number = 25
result = math.sqrt(number)
print("Квадратный корень из", number, "равен", result)

from math import *

def task_1 (number):
    return sqrt(number)

result = float(input("Введите число: "))

print(task_1(result))

from datetime import *

time_right_now = datetime.now()

print("Текущие дата и время: ", time_right_now)