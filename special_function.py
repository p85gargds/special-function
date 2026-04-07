class book:
    def __init__(self,author,name,pages):
        self.author = author
        self.name = name
        self.pages = pages
    def __len__(self):
        return self.pages
b = book("J.K. Rowling", "Harry Potter", 500)
print(len(b))