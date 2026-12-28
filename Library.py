book=input("\nEnter the name of books , you want to register (saperated by ','):")

class library:
    def __init__(self,x):
        self.book2= x
        self.book= self.book2.split(",")
    
    def books(self):
        print(f"\nFollowing books are available in this Library:")
        for item in self.book :
            print(item)
    
    def no(self):
        self.i=0
        while self.i<(len(self.book)):
            self.i+=1
        print(f"\n{self.i} books are available in this library.")

f=library(book)
f.books()
f.no()

b=book.split(book)
if f.i==(len(b)):
    print(f"\nYes! No. of books are equal to len(book)")
else:
    print("\nSorry some error occured.")