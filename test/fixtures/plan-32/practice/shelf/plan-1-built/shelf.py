"""Shelf: a tiny library lending module."""

LIMIT = 3


class Shelf:
    def __init__(self):
        self.books = {}

    def add_book(self, title):
        self.books[title] = None

    def list_books(self):
        return sorted(self.books)

    def lend(self, title, member, card):
        if not card:
            raise ValueError("a card number is needed")
        if self.books.get(title) is not None:
            raise ValueError("%s is already lent" % title)
        if sum(1 for who in self.books.values() if who == member) >= LIMIT:
            raise ValueError("%s already has %d books" % (member, LIMIT))
        self.books[title] = member

    def return_book(self, title):
        self.books[title] = None
