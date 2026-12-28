# 2026-fall-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

Expected Output:  

| Case 1: 0.5, 1.5, 2.5, 4.5, 9.5 (5 values) |  
| --- |
| Case 2: -10.5, -1.8, 3.1, 3.5, 6.3, 7.2 (6 values) |  
| Case 3: 1.1, 2.2, 3.3, 4.4, 5.5 (5 values) |  

---  

Q2: A library tracks its books and which of them are available.  
Write a class LibraryBook. All data members must be private. A main() function is given at the end, [20] do not modify it.  

**Data members:**  
- `bookId` (int): a constant, given when the book is created and never changeable afterwards.  
- `title` (string).  
- `available` (bool): true when the book is created.  
- `totalBooks` (static int): the number of LibraryBook objects that currently exist.  
- `availableBooks` (static int): the number of existing books that are not borrowed.  
- `LIBRARY_NAME` (static constant string): "City Library", shared by all books.  

Both counters are 0 when the program starts.  

**Functions:**  
1. `LibraryBook(int id, string title)`: creates a book that is available, and increases both counters by 1.  
2. `void borrowBook()`: if the book is already borrowed, print "Already borrowed" and change nothing. Otherwise mark the book as borrowed and decrease availableBooks by 1.  
3. `void returnBook()`: if the book is not borrowed, print "Not borrowed" and change nothing. Otherwise mark the book as available and increase availableBooks by 1.  
4. `void display() const`: prints City Library | Book <id>: <title> | Available or City Library | Book <id>: <title> | Borrowed. The library name must come from LIBRARY_NAME.  
5. `static void showStatus()`: prints Total: <totalBooks>, Available: <availableBooks>.  
6. A destructor: decreases totalBooks by 1. If the book is available at that moment, it also decreases availableBooks by 1. A borrowed book has already been removed from availableBooks.  

Fall 2026  
Department of Computer Science
