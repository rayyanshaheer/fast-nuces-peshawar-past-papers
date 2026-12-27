# 2024-spring-final

National University of Computer and Emerging Sciences  
Peshawar Campus

**Input:**

```text
Number of laptops: 2
Laptop 1: Dell, 120000, 3, 16000000000, 512000000000, 16000000000
Laptop 2: HP, 95000, 1, 8000000000, 256000000000, 8000000000
```


**Output:**

```text
Eligible Laptops:
Dell, Price: 120000, Warranty: 3 Years
```


Figure 2

---

**Q3:** Write a C++ program in which **two 3×3 matrices** are dynamically created in the `main()` function. Pass both matrices to a function that compares them element by element and **stores the maximum value at each position in a third dynamically created matrix**. Display the resulting maximum matrix, and ensure that all three dynamically allocated matrices are properly **deallocated before the program ends**.

**Input:**
Enter elements of Table 1:
```
1 5 3
4 2 6
7 8 9
```

**Input:**
Enter elements of Table 2:
```
2 3 5
1 7 4
6 9 8
```

**Output:**
Maximum Table:
```
2 5 5
4 7 6
7 9 9
```

memory deallocated for all matrices.

Figure 3

---

**Q4:** Write a C++ program that dynamically creates a **2D array** to store the marks of students in different subjects. The user should enter the number of students (rows) and the number of subjects (columns). **Allocate memory dynamically for the 2D array** and allow the user to input the marks. Pass the 2D array to a function that calculates and displays the **average marks of each student**, and also shows the **second highest average score**. Ensure that all dynamically allocated memory is properly released before the program terminates.

**Input:**

```text
Enter number of students: 2
Enter number of subjects: 3
Enter marks for Student 1:
Subject 1: 80
Subject 2: 75
Subject 3: 90
Enter marks for Student 2:
Subject 1: 60
Subject 2: 70
Subject 3: 65
```


**Output:**
Student 1 Average = 81.67, Student 2 Average = 65.00, Second highest: 65.00

Figure 4

---

**Q5:** A library stores information about books, including **author name, price, and author address**, where the address consists of **city and country**. Use a **pointer to a structure array** to store multiple books and take all details from the user. Pass the address of a book to a function that adds **10% tax to the price of any book whose price is greater than 100**, and show **all details of each book** (author, address, price) inside the function.

**Input/Output:**
Enter number of books: 2

Book 1:
Author Name: Ali
Price: 120
City: Lahore, Country: Pakistan
Price after 10% tax: 132

Book 2:
Author Name: Ahmad
Price: 90
City: Peshawar, Country: Pakistan
Tax is not added as price is below 100

Spring 2024
Department of Computer Science
