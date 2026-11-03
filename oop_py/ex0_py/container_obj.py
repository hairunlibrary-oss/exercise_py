class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    
class Book:
    def __init__(self, title, author, published_year):
        self.title = title
        self.author = author
        self.published_year = published_year

    def info(self):
        return f"Title: {self.title}, Author: {self.author}, Published Year: {self.published_year}"