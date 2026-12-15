class Member:
    MAX_BOOKS = 3

    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []

    def borrow_book(self, book):
        if len(self.borrowed_books) >= Member.MAX_BOOKS:
            raise ValueError("Ən çox 3 kitab götürmək olar")
        book.borrow(self.name)
        self.borrowed_books.append(book)

    def return_book(self, book):
        if book not in self.borrowed_books:
            raise ValueError("Bu kitab sizdə deyil")
        book.give_back()
        self.borrowed_books.remove(book)

    def list_books(self):
        if len(self.borrowed_books) == 0:
            print("Kitab yoxdur")
        else:
            for book in self.borrowed_books:
                print(book.info())

    def __str__(self):
        return f"{self.name} (ID: {self.member_id}), kitab sayı: {len(self.borrowed_books)}"
