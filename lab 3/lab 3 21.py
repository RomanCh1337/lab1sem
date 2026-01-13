def write_to_file(filename, content):
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(content)
        return f"Текст успешно записан в файл '{filename}'"
    except Exception as e:
        return f"Ошибка при записи в файл: {e}"
def append_to_file(filename, content):

    try:
        with open(filename, 'a', encoding='utf-8') as file:
            file.write(content)
        return f"Текст успешно добавлен в файл '{filename}'"
    except Exception as e:
        return f"Ошибка при добавлении текста в файл: {e}"
if __name__ == "__main__":
    user_text = input("Введите текст для записи в файл: ")
    result = write_to_file('user_input.txt', user_text)
    print(result)
    additional_text = input("Введите текст для добавления в файл: ")
    result = append_to_file('user_input.txt', "\n" + additional_text)
    print(result)


