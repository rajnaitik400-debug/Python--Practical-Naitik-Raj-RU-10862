# Name: Naitik Raj
# ERP / Roll Number: RU-25-10862
# Unit: 3
# Question: 3.3

class Book:
    def __init__(self, isbn, title, author):
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True
    @staticmethod
    def valid_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed, self.fine = [], 0

class Library:
    loan_days = 14
    def __init__(self):
        self.books, self.logs = {}, []
    @classmethod
    def set_loan_days(cls, days):
        cls.loan_days = days
    def add_book(self, book):
        if not Book.valid_isbn(book.isbn):
            print("Invalid ISBN:", book.isbn)
            return
        self.books[book.isbn] = book
    def search(self, query):
        return [b for b in self.books.values() if query.lower() in b.title.lower() or query.lower() in b.author.lower()]
    def issue(self, isbn, member):
        book = self.books.get(isbn)
        if not book or not book.available:
            print("Book unavailable")
        elif len(member.borrowed) >= 3:
            print("Borrowing limit reached")
        else:
            book.available = False
            member.borrowed.append(isbn)
            self.logs.append(f"{member.name} borrowed {book.title}")
            print("Issued:", book.title)
    def return_book(self, isbn, member, late_days=0):
        if isbn not in member.borrowed:
            print("This member has not borrowed that book")
            return
        member.borrowed.remove(isbn)
        self.books[isbn].available = True
        fine = max(0, late_days) * 5
        member.fine += fine
        self.logs.append(f"{member.name} returned {self.books[isbn].title}; fine={fine}")
        print("Returned. Fine:", fine)

library = Library()
library.add_book(Book("1234567890", "Python Basics", "A. Author"))
library.add_book(Book("1234567891", "Data Science", "B. Writer"))
member = Member("M01", "Harsh")
while True:
    print("\\n1.Search 2.Issue 3.Return 4.Show catalog 5.Set loan days 0.Exit")
    ch = input("Choice: ").strip()
    if ch == "0": break
    elif ch == "1":
        for b in library.search(input("Title/author: ")):
            print(b.title, "-", b.author, "| Available:", b.available)
    elif ch == "2":
        library.issue(input("ISBN: "), member)
    elif ch == "3":
        library.return_book(input("ISBN: "), member, int(input("Late days: ")))
    elif ch == "4":
        for b in library.books.values(): print(b.isbn, b.title, b.available)
    elif ch == "5":
        Library.set_loan_days(int(input("Default loan days: ")))
        print("Loan period:", Library.loan_days)
    else: print("Invalid choice")
print("Fine balance:", member.fine)
print("Transaction log:", library.logs)
