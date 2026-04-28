# Data storage
books = []

def find_book(name):
    for book in books:
        if book["name"] == name:
            return book
    return None

issue_books = []