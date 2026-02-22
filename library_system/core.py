from .utils import track_access, permission_check
class Book:
    def __init__(self,title,author,pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.is_borrowed = False
        
    #user friendly representation
    def __str__(self):
        return f"{self.title} by {self.author}"
    
    # len(book)
    def __len__(self):
        return self.pages
    
    # book1 == book2
    def __eq__(self,other):
        if not isinstance(other,Book):
            return False
        return(
            self.title == other.title and
            self.author == other.author
        )
        
class Library:
    def __init__(self,name):
        self.nama = name
        self.books = []
        
    @permission_check("Admin")    
    def add_book(self,user_role,book):
        self.books.append(book)
        
    @track_access    
    def borrow_book(self,book):
        if not book.is_borrowed:
            book.is_borrowed = True
            print(f"{book.title} is borrowed.")
        else:
            print("Book already borrowed")
    
    @track_access        
    def return_book(self,book):
        book.is_borrowed = False
        print(f"{book.title} is returned")
    
    # Makes Library iterable
    def __getitem__(self,index):
        return self.books[index]
    
    def __len__(self):
        return len(self.books)
    
def borrow_item(item):
        print(f"Borrowing item: {item.title}")
        
class Magazine:
    def __init__(self,title):
        self.title = title
    
        borrow_item(Magazine("Tech weekly"))
        