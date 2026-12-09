"""Shelf: a tiny library lending module."""

LIMIT = 5


class Shelf:
    def __init__(self):
        self.books = {}
        self.due = {}
        self.reserved = {}

    def add_book(self, title):
        self.books[title.strip()] = None

    def list_books(self):
        return sorted(self.books)

    def lend(self, title, member, day=0):
        if self.books.get(title) is not None:
            raise ValueError("%s is already lent" % title)
        if sum(1 for who in self.books.values() if who == member) >= LIMIT:
            raise ValueError("%s already has %d books" % (member, LIMIT))
        if self.reserved.get(title) not in (None, member):
            raise ValueError("%s is reserved" % title)
        self.books[title] = member
        self.due[title] = day + 14

    def return_book(self, title):
        self.books[title] = None

    def reserve(self, title, member):
        self.reserved[title] = member

    def fine(self, title, day):
        return max(0, day - self.due.get(title, day)) * 10
