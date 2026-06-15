"""Simple in-memory storage for books (no database)."""

books = [
    {"id": 1, "title": "1984", "author": "George Orwell", "price": 9.99},
    {"id": 2, "title": "Brave New World", "author": "Aldous Huxley", "price": 8.50},
]

_next_id = 3


def get_all_books():
    return books


def get_book(book_id):
    for b in books:
        if b["id"] == book_id:
            return b
    return None


def add_book(title, author, price):
    global _next_id
    book = {"id": _next_id, "title": title, "author": author, "price": price}
    books.append(book)
    _next_id += 1
    return book


def update_book(book_id, title, author, price):
    book = get_book(book_id)
    if book:
        book["title"] = title
        book["author"] = author
        book["price"] = price
    return book


def delete_book(book_id):
    book = get_book(book_id)
    if book:
        books.remove(book)
    return book
