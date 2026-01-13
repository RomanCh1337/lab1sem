
def read_example_file_with_error_handling():
    try:
        with open("example.txt", "r", encoding="utf-8") as file:
            print("Содержимое файла:")
            print(file.read())
    except FileNotFoundError:
        print("Ошибка: файл example.txt не существует! Создайте файл или проверьте имя.")

read_example_file_with_error_handling()
