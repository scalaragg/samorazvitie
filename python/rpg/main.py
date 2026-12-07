class Book:
    def __init__(self, title, author, pages,is_read = False):
        self.title = title
        self.author = author
        while pages <= 0:
            pages = int(input("Введите корректное число страниц: "))
        self.pages = pages
        self.is_read = is_read

    def show_book(self):
        print(f"Книга: {self.title}\nАвтор: {self.author}\nСтраниц: {self.pages}\nПрочитано: {self.is_read}\n")

    @property
    def pages(self):
        return self.__pages

    @pages.setter
    def pages(self, new_pages):
        if new_pages <= 0:
            print("Количество страниц должно быть положительным")
            return 
        self.__pages = new_pages

    def add_pages(self, amount):
        while amount <= 0:
            amount = int(input("Введите корректное число страниц: "))
        self.pages += amount
        print(f"Теперь в книге {self.pages} страниц")

    def mark_as_read(self):
        self.is_read = True
        print(f"Книга {self.title} прочитана!")

    def mark_as_unread(self):
        self.is_read = False
        print(f"Книга {self.title} ещё не прочитана")

book1 = Book("Король в жёлтом", "Я", 400)
book2 = Book("Король в да", "Я", 0)


