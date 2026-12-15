import json

from library.book import Book
from library.member import Member


def load_books(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        print("books.json tapılmadı")
        return []
    except json.JSONDecodeError:
        print("books.json faylı düzgün formatda deyil")
        return []
    return [Book(d["title"], d["author"], d["year"], d["isbn"]) for d in data]


books = load_books("books.json")
if len(books) < 5:
    print("Kifayət qədər kitab yoxdur, proqram dayandı")
else:
    book1, book2, book3, book4, book5 = books[:5]

    fazile = Member("Fazile", 1)
    sefiqe = Member("Sefiqe", 2)

    print("--- Üzv 2 kitab götürür ---")
    try:
        fazile.borrow_book(book1)
        fazile.borrow_book(book2)
        print("Fazile 2 kitab götürdü")
    except ValueError as ex:
        print("Xəta:", ex)

    print("--- Başqa üzv eyni kitabı götürməyə çalışır ---")
    try:
        sefiqe.borrow_book(book1)
    except ValueError as ex:
        print("Xəta:", ex)

    print("--- Birinci üzv 4-cü kitabı götürməyə çalışır ---")
    try:
        fazile.borrow_book(book3)
        print("Fazile 3-cü kitabı götürdü")
        fazile.borrow_book(book4)
    except ValueError as ex:
        print("Xəta:", ex)

    print("--- Kitab qaytarılır, sonra ikinci üzv götürür ---")
    try:
        fazile.return_book(book1)
        print("Fazile kitabı qaytardı")
        sefiqe.borrow_book(book1)
        print("Sefiqe kitabı götürdü")
    except ValueError as ex:
        print("Xəta:", ex)

    print("--- Bütün kitabların vəziyyəti ---")
    for book in books:
        print(book)

    print("--- Üzvlər ---")
    print(fazile)
    print(sefiqe)
    print("book1 kimdədir:", book1.borrowed_by)
