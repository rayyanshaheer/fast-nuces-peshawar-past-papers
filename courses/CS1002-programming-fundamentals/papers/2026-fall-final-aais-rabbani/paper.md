# 2026-fall-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

final pile:  
void cardDeck(Stack s, Queue q, int *cards, int n);  

- cards is an array of size n. The deck is stored in it from index 0 to n-1, index 0 is the top card.  
- s and q are empty. Use them as needed.  
- Store the final pile in cards, from top to bottom.  

You are only allowed to use isempty(), push(x), pop(), top() functions from the Stack class and the isempty(), front(), enqueue(x), dequeue() functions from the Queue class. pop() and dequeue() return nothing, so read the value with top() or front() first. Do not write your own stack or queue class, and do not use anything from std:: (such as std::stack or std::queue).  

Consider the following Example:  

| Step             | Deck (top to bottom) | Pile (top to bottom) |  
|------------------|----------------------|----------------------|  
| Start            | 1 2 3 4 5 (Input)    | empty                |  
| Put 1 on pile    | 2 3 4 5              | 1                    |  
| Move 2 to bottom | 3 4 5 2              | 1                    |  
| Put 3 on pile    | 4 5 2                | 3 1                  |  
| Move 4 to bottom | 5 2 4                | 3 1                  |  
| Put 5 on pile    | 2 4                  | 5 3 1                |  
| Move 2 to bottom | 4 2                  | 5 3 1                |  
| Put 4 on pile    | 2                    | 4 5 3 1              |  
| Move 2 to bottom | 2                    | 4 5 3 1              |  
| Put 2 on pile    | empty                | 2 4 5 3 1 (Output)   |  

CLO 4: Determine bugs in programs and recognize required operations with data structures.  

Q5: Consider the following code to calculate the height of a tree:  
[15]  

```cpp
int height(Node* root) {
    if (root == nullptr) return -1;
    if (height(root->left) > height(root->right))
        return 1 + height(root->left);
    else
        return 1 + height(root->right);
}
```

This function returns the correct height, but it becomes very slow on larger trees. Consider the following tree:  


![Binary tree with root 100, left child 50 (with children 32 and 75), right child 150](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[100] --> B[50]
    A --> C[150]
    B --> D[32]
    B --> E[75]
```

- Root node is 100 with left child 50 and right child 150.
- Node 50 has two children: 32 (left) and 75 (right).
- Node 150 is a leaf node.
- All nodes are labeled with their integer values.

</details>
  

a. Analyze the code by tracing every call to height() on the tree above, starting from the root node.  
[5]  

Fall 2026  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

# PF Lab (CL1002)  
Final Exam Fall-26  

Date: ________  
Course Instructor(s)  
Mr. Aais Rabbani  

Total Time (Hrs): 2:20  
Total Marks: 100  
Total Questions: 3  

Roll No          Section          Student Signature  

---  


Attempt all the questions.  

- Your output must match the format shown in the sample outputs.  
- Where a question asks for specific functions, you must write and use them.  
- The suggested time for each question is given next to its marks.  
- Name each file as `rollno_degree_section_question.c`, for example `p267xxxx_SE_A_Q1.c`.  
- Make sure you upload the correct files on Aegis. Uploading the right file is your own responsibility.  

---  

## Q1: The Grid and the Key [35 marks, 60 min]  

Write a program that takes two matrices of integers from the user: a 6 × 6 matrix called the **grid** and a 2 × 2 matrix called the **key**. Store both in 2D arrays. The program must turn the grid into a smaller 3 × 3 **result matrix**.  

Go through the grid in small squares of four values (two rows, two columns). Start at the **top-left corner**, go left to right, then move down. For each square:  

1. Find the largest value in the key, `key_max`.  
2. Find the largest of the four grid values, `group_max`.  
3. Put the larger of `key_max` and `group_max` in the result.  

Print the result matrix.  

**Example.** The largest value in the key is 110. The four values in the top-left corner of the grid (rows 1–2, columns 1–2) are 128, 197, 31 and 176; their largest is 197, which is larger than 110, so the result starts with 197. The next four values to the right (rows 1–2, columns 3–4) are 80, 88, 62 and 76; their largest is 88, which is smaller than 110, so the next value is 110, and so on.  


![Grid (6 × 6)](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

| 128 | 197 | 80  | 88  | 134 | 0   |
|-----|-----|-----|-----|-----|-----|
| 31  | 176 | 62  | 76  | 14  | 60  |
| 11  | 145 | 32  | 89  | 11  | 7   |
| 12  | 167 | 48  | 89  | 31  | 8   |
| 51  | 18  | 255 | 67  | 13  | 60  |
| 161 | 19  | 76  | 67  | 41  | 40  |

</details>
  

![Key (2 × 2)](assets/fig_p02_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

| 33 | 45 |
|----|----|
| 11 | 110 |

</details>
  

![Result (3 × 3)](assets/fig_p02_03.png)

<details>
<summary>Diagram data (AI-readable)</summary>

| 197 | 110 | 134 |
|-----|-----|-----|
| 167 | 110 | 110 |
| 161 | 255 | 110 |

</details>
  

Fall 2026  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  


![Two side-by-side boxes showing input/output for Run 1 and Run 2 of a 6x6 grid and 2x2 key, with resulting 3x3 grid](assets/fig_p03_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

Enter the 6x6 grid:  
128 197 80 88 134 0  
31 176 62 76 14 60  
11 145 32 89 11 7  
12 167 48 89 31 8  
51 18 255 67 13 60  
161 19 76 67 41 40

Enter the 2x2 key:  
33 45  
11 110

Result (3x3):  
197 110 134  
167 110 110  
161 255 110

</details>


Run 1  
Run 2  

---

**Q2: The Lucky Bus Tickets**  
[30 marks, 40 min]

To celebrate its anniversary, the city bus service is giving free rides to lucky passengers. Every ticket has a number printed on it. A ticket wins a free ride only if **both** of these are true:

1. The number reads the same forwards and backwards (for example 383 or 12121).
2. The sum of its digits is a prime number (for example 1 + 2 + 1 + 2 + 1 = 7).

Sana works at the ticket counter, and passengers keep handing her tickets to check. Write a program for her that first asks how many tickets there are, then takes each ticket number and shows its reverse, its digit sum, and whether it wins. At the end, print the total number of free rides.

You must write and use these functions:

- `int reverseNumber(int n)`: returns the number with its digits reversed.
- `int digitSum(int n)`: returns the sum of the digits of the number.
- `int isPrime(int n)`: returns 1 if the number is prime, otherwise 0.
- `int isWinner(int ticket)`: returns 1 if the ticket wins, otherwise 0. It must use the three functions above.

---

Fall 2026  
Department of Computer Science

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Peshawar Campus

<!-- Boxed sample output 1 -->
```
How many tickets? 5
Ticket 1: 12121
Reverse: 12121, Digit sum: 7 -> FREE RIDE
Ticket 2: 4554
Reverse: 4554, Digit sum: 18 -> No prize
Ticket 3: 1231
Reverse: 1321, Digit sum: 7 -> No prize
Ticket 4: 383
Reverse: 383, Digit sum: 14 -> No prize
Ticket 5: 515
Reverse: 515, Digit sum: 11 -> FREE RIDE
Total free rides: 2
```
Run 1

<!-- Boxed sample output 2 -->
```
How many tickets? 3
Ticket 1: 9
Reverse: 9, Digit sum: 9 -> No prize
Ticket 2: 10001
Reverse: 10001, Digit sum: 2 -> FREE RIDE
Ticket 3: 7
Reverse: 7, Digit sum: 7 -> FREE RIDE
Total free rides: 2
```
Run 2

---

**Q3: The Hottest Month** [35 marks, 40 min]

The weather station in Peshawar records the highest temperature of every day. At the end of the month, Mr. Kamran has to send a short report to the head office, and he wants a program to prepare it for him.

Write a program that takes the number of days (at most 31) and the temperature of each day, stores them in an array, and then prints:

1. The average temperature, to one decimal place.
2. The hottest day and its temperature. If two days are equally hot, report the first one.
3. The day numbers of all days hotter than the average.
4. The longest heatwave: the longest run of back-to-back days with a temperature of 40 or more, with its first and last day. If no day reaches 40, print `No heatwave this month.`

<!-- Boxed sample input/output 1 -->
```
Enter number of days: 10
Day 1: 36
Day 2: 41
Day 3: 43
Day 4: 39
Day 5: 40
Day 6: 42
Day 7: 44
Day 8: 41
Day 9: 35
Day 10: 38

Average temperature: 39.9
Hottest day: Day 7 (44)
Days above average: 2 3 5 6 7 8
Longest heatwave: 4 days (Day 5 to Day 8)
```
Run 1

<!-- Boxed sample input/output 2 -->
```
Enter number of days: 6
Day 1: 30
Day 2: 34
Day 3: 37
Day 4: 32
Day 5: 37
Day 6: 31

Average temperature: 33.5
Hottest day: Day 3 (37)
Days above average: 2 3 5
No heatwave this month.
```
Run 2

— Good Luck —

Fall 2026
Department of Computer Science
