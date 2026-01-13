class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def get_info(self):
        return f"Название книги: {self.title}.\nАвтор: {self.author}.\nГод издания: {self.year}"



book1 = Book("Мертвые души", "Николай Гоголь", 1842)
print(book1.get_info())