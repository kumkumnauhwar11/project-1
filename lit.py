class Book:

    def __init__(self, book_name, author):
        self.book_name = book_name
        self.author = author
        self.available = True

    def borrow_book(self):
        if self.available:
            print("The book", self.book_name, "by", self.author, "is now borrowed.")
            self.available = False
        else:
            print("Sorry! This book is not available.")

    def return_book(self):
        if not self.available:
            self.available = True
            print("You have returned", self.book_name, "by", self.author)
        else:
            print(self.book_name, "wasn't borrowed.")

    def show_info(self):
        if self.available:
            status = "Available"
        else:
            status = "Not Available"
        print("The book", self.book_name, "by", self.author, "-", status)


class Library:

    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print("Added", book.book_name, "to", self.name)

    def show_books(self):
        print("\nBooks in", self.name, ":")
        for book in self.books:
            book.show_info()


#testing

my_library = Library("My College Library")

book_1 = Book("Gunaho Ka Devta", "ABC")
book_2 = Book("Diary of Anne Frank", "Anne Frank")
book_3 = Book("Detective Sherlock Holmes", "XYZ")
book_4 = Book("Water and Ice", "Robert Frost")

my_library.add_book(book_1)
my_library.add_book(book_2)

my_library.show_books()

book_2.borrow_book()
book_2.borrow_book()   # try borrowing again

book_1.return_book()

my_library.show_books()
