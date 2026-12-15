from datetime import datetime


class Book:
    def __init__(self, title, author, year, isbn):
        self.title = title
        self.author = author
        self.year = year
        self.isbn = isbn
        self.is_available = True
        self.borrowed_by = None

    def borrow(self, member_name=None):
        if not self.is_available:
            raise ValueError("Kitab artıq verilib")
        self.is_available = False
        self.borrowed_by = member_name

    def give_back(self):
        self.is_available = True
        self.borrowed_by = None

    def age(self):
        return datetime.now().year - self.year

    def info(self):
        if self.is_available:
            status = "mövcuddur"
        else:
            status = "verilib"
        return f"{self.author} — {self.title} ({self.year}) | {status}"

    def __str__(self):
        return self.info()
