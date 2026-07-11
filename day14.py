# inheritance

# single inheritance
from datetime import date


class Parent:
    a = 10
    b = 11

    def test(self):
        return self.b + self.a


class Child(Parent):
    a = 20
    d = 100
    c = 2


# obj = Child()
# print(obj.d)
# print(obj.b)
# print(obj.a)
# print("...........")
# print(obj.test())


# mutilevel inheritance


class GrandParent:
    name = "Broadway"
    location = "Tinkune"

    def __init__(self):
        print("I am from Grand Parent ")


class Parent(GrandParent):
    a = 10
    b = 11

    def __init__(self):
        print("I am from Parent ")
        GrandParent.__init__(self)

    def test(self):
        return self.b + self.a


class Child(Parent):

    def __init__(self):
        print("I am from Child ")
        Parent.__init__(self)

    a = 20
    d = 100
    c = 2


obj = Child()
print(obj.d)
print(obj.b)
print(obj.a)
print("...........")
print(obj.test())
print(obj.name)


"""
10. Book → Author → Publication

Create:

Book class with title and price
Author class with author name
Publication class with publisher and year

Tasks:

Display complete book details

"""


class Book:

    def __init__(self, title, price):
        self.title = title
        self.price = price


class Author(Book):

    def __init__(self, author, title, price):
        self.author_name = author
        super().__init__(title, price)


class Publication(Author):

    def __init__(self, **kwargs):
        self.publisher = kwargs.get("publisher")
        self.year = kwargs.get("year")
        # Author.__init__(self,)
        super().__init__(kwargs.get("auther"), kwargs.get("title"), kwargs.get("price"))

    def display(self):
        return {
            "title": self.title,
            "price": self.price,
            "auther_name": self.author_name,
            "publisher": self.publisher,
            "year": self.year,
        }

    def check_recently(self):
        if self.year == date.today().year:
            return self.display()
        return

# print(Publication.__mro__)``
obj = Publication(
    title="Python Handbook",
    price=500,
    auther_name="Ramlal shrestha",
    publisher="Asmita publication",
    year=2025,
)
# print(obj.display())
# print(obj.check_recently())