from .core import Library, Book, borrow_item

def main():
    print("Running library system...")
    print("System started...")
    lib = Library("Smart Library")
    
    book1 = Book("Python Basics","John Doe", 300)
    book2 = Book("AI Guide","Emmanuel Manzi", 250)
    
    lib.add_book("Admin",book1)
    lib.add_book("Admin",book2)
    
    for book in lib:
        print(book)
        
    lib.borrow_book(book1)
    lib.borrow_book(book2)
    
    #Duck Typing Demo
    
    class Magazine:
        def __init__(self,title):
            self.title = title
            
    borrow_item(Magazine("Science Montly"))
    
if __name__ == "__main__":
    main()