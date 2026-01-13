
def write_new_file():
    text = input("Введите текст для записи в файл: ")
    with open("user_input.txt", "w", encoding="utf-8") as file:
        file.write(text + "\n")
    print("Текст записан в user_input.txt (файл создан заново).")

def append_to_file():
    text = input("Введите текст для добавления в файл: ")
    with open("user_input.txt", "a", encoding="utf-8") as file:
        file.write(text + "\n")
    print("Текст добавлен в user_input.txt.")

write_new_file()
append_to_file()
