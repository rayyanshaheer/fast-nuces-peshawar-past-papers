# 2026-final

National University of Computer and Emerging Sciences  
Peshawar Campus

# Programming Fundamental-Lab (CL1002)
**Final- Exam**

Total Time (Min): 150  
Total Marks: 60  
Total Questions: 3  

Lab Instructor  
Syed Muhammad Behram Shah  

Student Signature  


---

## Question 1: [Marks 20]

Write a C program for an ATM / Bank system that has the following options. The program must display the menu again and again until the user chooses Exit.

1. Check Balance  
2. Deposit Money  
3. Withdraw Money  
4. Mini Statement  
5. Exit  

The starting balance of the account is 1000.

### Functions to implement:

- `void checkBalance()` prints the current balance.  
- `void deposit()` asks for an amount and adds it to the balance.  
- `void withdraw()` asks for an amount and subtracts it from the balance.  
- `void miniStatement()` prints the number of deposits, the number of withdrawals, and the total amount deposited and withdrawn.

### Conditions:

1. **Minimum balance**: After a withdrawal, the balance must never fall below 100.  
2. **Deposit bonus**: If the deposit amount is 5000 or more, add a bonus of 2% of the deposit to the balance.  
3. **Withdrawal limit**: A single withdrawal cannot be more than 2000.  
4. **Account lock**: If the user makes 3 failed withdrawals in a row, print "Account locked" and exit the program.  
5. **Invalid input**: For any other menu number, print "Invalid choice". If the user enters a letter instead of a number, also print "Invalid choice" and do not let the program crash.

<!-- page 2 -->

# Question 2:
[Marks: 20]

A bus has 10 seats stored in an array. 0 means free and 1 means booked.

Write a function `int findBlock(int *seats, int n, int k)` that finds the first group of k free seats sitting next to each other. Return the starting seat number, or -1 if no such group exists.

Sample: array = 1 0 0 1 0 0 0 1 0 0

**Sample output:**
```
Enter number of seats together (k): 3
Seats 5, 6, 7 are available.

Enter number of seats together (k): 2
Seats 2, 3 are available.

Enter number of seats together (k): 4
No block of 4 seats available.
```

# Question 3:
[Marks 20]

Write a C program to implement a two-player Tic-Tac-Toe game on a 3×3 board using a 2D array.

## Requirements

1. Use a 3×3-character array to store the board. Initially, fill it with the characters '1' to '9' so players can see the cell numbers.
2. Player 1 uses 'X' and Player 2 uses 'O'. Players play one after another.
3. Display the board after every move.
4. Take the cell number (1 to 9) from the player.
5. Input validation: if the number is outside 1-9, or the cell is already taken, show an error message and ask the same player again.
6. After every move, check for a winner:
   - any 3 same symbols in a row, or
   - any 3 same symbols in a column, or
   - any 3 same symbols in a diagonal
7. If all 9 moves are played and nobody wins, declare the game a Draw.
8. Print the winner (or draw) at the end.

## Sample output:
```
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9

Player 1 (X), enter cell number (1-9): 5

 1 | 2 | 3
---+---+---
 4 | X | 6
---+---+---
 7 | 8 | 9

Player 2 (O), enter cell number (1-9): 5
Invalid move! Try again.
Player 2 (O), enter cell number (1-9): 3

 1 | 2 | O
---+---+---
 4 | X | 6
---+---+---
 7 | 8 | 9

Player 1 (X), enter cell number (1-9): 10
Invalid move! Try again.
Player 1 (X), enter cell number (1-9): 7

 1 | 2 | O
---+---+---
 4 | X | 6
---+---+---
 X | 8 | 9

 0 | 2 | 3
---+---+---
 4 | X | 6
---+---+---
 7 | 8 | X

Player 2 (O), enter cell number (1-9): 1

 0 | 2 | 3
---+---+---
 4 | X | 6
---+---+---
 7 | 8 | 9

Player 1 (X), enter cell number (1-9): 7

 0 | 2 | 0
---+---+---
 4 | X | 6
---+---+---
 X | 8 | X
```
