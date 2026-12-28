# 2023

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** CS & SE  
**Semester:** Fall-2023  
**Time Allowed:** 02 hours 30 minutes  
**Course:** Programming Fundamentals Lab  
**Examination:** Final  
**Total Marks:** 50 Weightage: 40  
**Lecturers:** M. Saeed Sarwar  
**Date:** 12th December, 2023  

---

## NOTE:
- Attempt all questions.
- Don’t rush, carefully understand the problem, and then go for solution.
- Understanding the question is the part of Exam.
- An individual may be assigned a straight-forward 0 if he submitted assessed (task is copied/cheated from another individual/interpersonal using internet).
- Create a folder named as Roll_number_name and section i.e (23P_1234_Ah_CS_IA), copy all the files (Q1.c, Q2.c) in that folder and submit the folder.

---

## Question #1  
[**Marks 10**]

Ali really likes his number five; the task here is that you must multiply each number by 5 raised to the number of digits of each number. So, for example:

```
multiply (3) == 15          // 3 * 5^1
multiply (10) == 250       // 10 * 5^2
multiply (200) == 25000    // 200 * 5^3
multiply (0) == 0          // 0 * 5^1
multiply (-3) == -15       // -3 * 5^1
```

Create a C function named `multiply` which would take the number as argument as shown above and return number multiplied by 5 raised to the number of digits in number.

---

## Question #2  
[**Marks 10**]

Given an array of integers `elements` and an integer `target`, your task is to return the indices of the two numbers in the array such that they add up to the specified target. You can assume that each input array would have exactly one solution, and you are not allowed to use the same element twice.

You are free to return the answer in any order. If no such pair is found, output a message indicating that the target is not found.

**Input:** `elements = [2,7,11,15]`, `target = 9`  
**Output:** `[0,1]`  
**Explanation:** Because `elements[0] + elements[1] == 9`, we return `[0, 1]`.

<!-- page 2 -->

# Question #3
[Marks 10]

A high school has 20 lockers, each assigned to one of the 20 students. On the first day of school, the principal organizes a game with the following rules:

1. The first student opens all the lockers.  
2. The second student closes every even-numbered locker.  
3. The third student toggles the state (open if closed, close if open) of every third locker.
4. The fourth student toggles the state of every fourth locker, and so on.  
5. The nth student toggles the state of every nth locker. After the game, some lockers are open, while others are closed.

This pattern continues until all 20 students have taken their turn. After the game, some lockers are open, while others are closed.

Write a C program that prompts the user to enter 'Y' to initiate the game. After the game concludes, the program should output the number of open and closed lockers, specifying which lockers are open and which are closed.

# Question #4
[Marks 20]

The history teacher at your school needs help in grading a True/False test. The students’ IDs and test answers are stored in a file. The first entry in the file contains answers to the test in the format:

```
TFTFTFTTTTFTFTFTFTFT
```

Every other entry in the file is the student ID, followed by a blank, followed by the student’s responses. For example, the entry:

```
ABC54301 TFTFTFTT TFTFTFTTFT
```

indicates that the student ID is ABC54301 and the answer to question 1 is True, the answer to question 2 is False, and so on. This student did not answer question 9. The exam has 20 questions, and the class has more than 20 students. Each correct answer is awarded two points, each wrong answer gets one point deducted, and no answer gets zero points. Write a program that processes the test data. The output should be the student’s ID, followed by the answers, followed by the test score, followed by the test grade. Assume the following grade scale: 90%–100%, A; 80%–89.99%, B; 70%–79.99%, C; 60%–69.99%, D; and 0%–59.99%, F.
