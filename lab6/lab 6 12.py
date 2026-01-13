class UserAccount:
    def __init__(self, username, email, password):
        self.username = username
        self.email = email
        self.__password = password

    def set_password(self, new_password):
        self.__password = new_password
        print("Пароль изменён")

    def check_password(self, password):
        return password == self.__password

username = input("Введите имя пользователя: ")
email = input("Введите email: ")
password = input("Введите пароль: ")

user = UserAccount(username, email, password)

check = input("Введите пароль для проверки: ")
print("Результат проверки:", user.check_password(check))

new_pass = input("Введите новый пароль: ")
user.set_password(new_pass)

check = input("Введите пароль ещё раз для проверки: ")
print("Результат проверки:", user.check_password(check))