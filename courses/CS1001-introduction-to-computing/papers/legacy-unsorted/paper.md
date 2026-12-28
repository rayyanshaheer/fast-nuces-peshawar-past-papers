# legacy-unsorted

Q5. Write programs for the following:

5.1 Write a function named "sumFromTo" that takes two integer arguments, call them "first" and "last", and returns as its value the sum of all the integers between first and last inclusive. Thus, for example,

```cpp
cout << sumFromTo(4, 7) << endl;   // will print 22 because 4+5+6+7 = 22
cout << sumFromTo(-3, 1) << endl;  // will print -5 'cause (-3)+(-2)+(-1)+0+1 = -5
cout << sumFromTo(7, 4) << endl;   // will print 22 because 7+6+5+4 = 22
cout << sumFromTo(9, 9) << endl;   // will print 9.
```

**DESCRIPTION:** Compute and returns the sum of all the integers between "first" and "last" inclusive.  
**PARAMETERS:** first, last — The two "endpoints" of the sequence of integers to be summed.  
**RETURNS:** Returns the sum of all the integers from "first" to "last". For example, if first is 9 and last is 12, then the function will return 42 (= 9+10+11+12). If first is 11 and last is 8, then the function will return 38 (= 11+10+9+8). If first is 5 and last is 5, the function will return 5.  
**ALGORITHM:** If first <= last, the addition begins at first and goes up to last. If, instead, first > last, then the addition begins at first and goes down to last.

5.2 Write a program to store following information about a student using structure:

| Field        | Type     |
|--------------|----------|
| name         | string   |
| student ID   | integer  |
| gpa          | double   |

Write a function called curve that takes a Student struct as a reference parameter, and increases their GPA by 0.2. Display all the stored information before and after calling curve function.

5.3 Write a complete C++ program that counts the number of vowels appears in a text file "File1.txt", and prints that number to cout. Make sure to include the necessary header files, and check that "File1.txt" has been opened successfully.

[[FIGURE: 100,720,550,940 | Handwritten C++ code snippet: char ch[100]; for(int i=0; i<100; i++) { if(ch[i]=='a' || ch[i]=='e' || ch[i]=='i' || ch[i]=='o' || ch[i]=='u') count++; }]]

<!-- page 2 -->

1. Write a C++ program to get the sum of the series  
   $$  
   \text{Sum} = 1 - 3^3 + 5^3 - 7^3 + \ldots + (-1)^n (2n-1), \quad n=333  
   $$

2. Write a program that accepts a comma separated sequence of words as input and prints the words in a comma-separated sequence after sorting them alphabetically.  
   Suppose the following input is supplied to the program:  
   `without, hello, bag, world`  
   Then, the output should be:  
   `bag, hello, without, world`

3. Write a program which accepts a sequence of comma separated 4 digit binary numbers as its input and then check whether they are divisible by 5 or not. The numbers that are divisible by 5 are to be printed in a comma separated sequence.

4. Design a function to compute transpose of a given matrix, the matrix size would be 5*5.

5. Write a program, which will find all such numbers between 1000 and 3000 (both included) such that each digit of the number is an even number. The numbers obtained should be printed in a comma-separated sequence on a single line.

6. Design the following pattern in C++.  
   ```
   *
   ***
   *****
   *******
   *********
   ***********
   *********
   *******
   *****
   ***
   *
   ```
