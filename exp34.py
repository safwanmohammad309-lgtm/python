class publisher:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("published:", self.name)


class book(publisher):
    def __init__(self, name, title, author):
        publisher.__init__(self, name)
        self.title = title
        self.author = author


class python(book):
    def __init__(self, name, title, author, price, no_of_pages):
        book.__init__(self, name, title, author)
        self.price = price
        self.no_of_pages = no_of_pages

    def display(self):
        print("publisher:", self.name)
        print("title:", self.title)
        print("author:", self.author)
        print("price:", self.price)
        print("no of pages:", self.no_of_pages)


p = python("ABC", "Python Basics", "John", 500, 200)
p.display()

