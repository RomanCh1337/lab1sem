
def create_example_file():
    with open("example.txt", "w", encoding="utf-8") as file:
        file.write("Первая строка\n")
        file.write("Вторая строка\n")
        file.write("Третья строка\n")
    return "Файл example.txt создан."

def read_file(mode="all"):
    try:
        with open("example.txt", "r", encoding="utf-8") as file:
            if mode == "all":
                return file.read()
            elif mode == "lines":
                return [line.rstrip("\n") for line in file]
            else:
                return "Ошибка: неизвестный режим чтения."
    except FileNotFoundError:
        return "Ошибка: файл example.txt не найден!"

result1 = create_example_file()
result2 = read_file("all")
result3 = read_file("lines")

print(result1)
print(result2)
print(result3)
