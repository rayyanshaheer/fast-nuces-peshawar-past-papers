# sessional-1

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS-CS (e.g. EE12ABC)  
**Semester:** SPRING – 2015  
**Time Allowed:** 1:00 hour  
**Course:** Computer Programming  

**Examination:** Sessional - I  
**Total Marks:** 30  
**Weightage:** 15  
**Date:** 09-03-2015  
**Instructor:** M. Tehseen  

---

**NOTE:** Attempt all questions.

---

## Q1. Answer the following questions briefly, consider this diagram for questions a to e. (10)


![4x4 grid of numbers from 1 to 16](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

| 1  | 2  | 3  | 4  |
|----|----|----|----|
| 5  | 6  | 7  | 8  |
| 9  | 10 | 11 | 12 |
| 13 | 14 | 15 | 16 |

</details>


**a.** How many dimensions this array has.

**b.** Considering the base name is matrix, declare and initialize the given array using initialization at the time of declaration method.

**c.** Write a looping structure to print all the elements of this array column wise.

**d.** Write the statement to multiply variables containing values 9 and 4, and assigns it to the variable containing value 14.

**e.** Write a piece of code to calculate the sum of all the even values present in the last row.

**f.** Make a structure that can store Date in a format, 12 March, 2015.

**g.** Make a structure that can be used to store the following data of an employee.
1. Name up to 10 characters.
2. Salary and Age.
3. Date of Joining.

**h.** Consider the following piece of code and comment what it does.
```cpp
struct Employee e[3];
strcpy(e[1].name, "KHAN");
```

**i.** Considering the same code as in question h above what will be the output of the following line.
```cpp
int i=1;
cout<<e[i].name;
cout<<e[i].name[i];
```

**j.** Write down the input and output statements to take the Date of joining at runtime and print it for e[1] variable.

---

## Q2. a. Write a program to calculate the average of the values present in an array of five elements, (5)
1. Values in array should be taken at runtime in main.
2. Two functions should be made one for calculating the sum and second for calculating the average both of the functions should be called in main.
3. Array should be passed as argument where it is necessary.
4. Don’t declare array globally.

**b.** Write a brief note on IF-Else statement and justify your elaboration with the help of proper example. (5)

---

## Q3. a. Write down the differences among FOR, WHILE and DO-WHILE loops. (5)

**b.** Write a program to take a number at runtime and display whether the number is prime or not. (5)

---

Paper Name  
Page 1 of

<!-- page 2 -->

**Name:** Mehboob Ali  
**Semester:** Fall 2017  
**Time allowed:** 60 mins  
**Course:** CS101 Intro. to Computing  
**Examination:** Sessional - I  
**Total marks:** 18  
**Weight:** 10  
**Date:** Sep, 2017  
**Instructor:** Dr. Nauman  

| Q. No.: | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Sum | Sign |
|---------|---|---|---|---|---|---|---|---|---|----|-----|------|
| Scored: |   |   |   |   |   |   |   |   |   |    |     |      |
| Total:  | 3 | 2 | 2 | 1 | 2 | 2 | 2 | 1 | 1 | 2  | 12  |      |

---

- Attempt all questions on the question sheet.
- Answer the questions as concisely as possible. Please keep your text within the provided space.
- You may use the back of each page for rough work and brainstorming.
- Think about the question before answering. You have a lot of time to solve the paper but every question would require time to see what the examiner wants. Do not rush.
- In case of objective type questions, pick the most appropriate answer and put a checkmark in the box to its left.
- For all questions which ask about output/result of code, assume you wrote just the code given in the question in a new notebook cell and no input was given to the interpreter before it.
- Have fun and enjoy the paper!

---

1. Explain the concept of abstraction in no more than 3 lines. Make sure your answer covers the whole concept and defines it clearly. Also, draw a figure that clarifies your answer.


![Diagram showing input to a box labeled "NO matter" producing output, with handwritten text describing abstraction as giving input to a computer and receiving output without caring about the internal process](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[Input] --> B[NO matter]
    B --> C[Output]
```

- The diagram shows a simple input-output flow where the internal process is abstracted away, labeled "NO matter".
- The box labeled "NO matter" represents the abstracted computation or transformation.
- Arrows indicate direction of data flow: from input to the abstracted process, then to output.

</details>


Score: 3/3

CS101 Intro. to Computing (Fall 2017 - Sessional - I)

<!-- page 3 -->

2. In what sense is a software crash a good thing? (Crash, not clash.)  
Suppose you input something to computer while processing. Your computer don't work, it totally stopped and no other input it takes, it is totally hanged or not working is called crash.

3. What is the final value we get when we evaluate the following expression.  
True or False and False or False  
False

4. Write a single-line piece of code to find the highest number from the following: 1, 24, 7, 8, 11, 23, 9, 3, 98  
max(1, 24, 7, 8, 11, 23, 9, 3, 98)

5. What would be the result of the following piece of code. Give a one-line explanation as to why you would get this output.  
```python
y = 4
t = pow(y, 2)
print t
```  
The result is 16. The `pow` function computes 4 squared, which is 16, and `print t` outputs the integer 16.

6. What will be the value of this expression. You must show your working in the box below.  
$$ \max(\min(-8, -9), \min(\text{pow}(2, 2), -7)) $$  
Working:  
min(-8, -9) = -9  
pow(2, 2) = 4  
min(4, -7) = -7  
max(-9, -7) = -7  
The value is -7

CS101 Intro. to Computing (Fall 2017 - Sessional - I)

<!-- page 4 -->

7. You can use the sqrt method from the math module using two methods:

```python
math.sqrt(36)
```

or

```python
sqrt(36)
```

Your import statements for each of these methods would look different. What would these two import statements be?

First import: `import math`  
Second import: `from math import sqrt`

8. If we have the following piece of code:

```python
x = 'a'
y = x * 2
```

What is the type of the variable y?

String

9. For the above question, what code would you write to find the type of the variable y?

`type(y)`

10. What is the output of the following piece of code? (You do not need to show your working.)

```python
a = min
b = max
a(1, b(2, 4))
```

The output will be 1


![A comic strip with three panels. The top panel shows a person flying over a landscape with the text "YOU'RE FLYING! HOW?" and "PYTHON!". The bottom left panel says "I LEARNED IT LAST NIGHT. EVERYTHING IS SO SIMPLE! HELLO WORLD IS JUST print 'Hello, world!'". The bottom middle panel says "I DUNNO... DYNAMIC TYPING? WHITESPACE? COME JOIN US! PROGRAMMING IS FUN AGAIN! IT'S A WHOLE NEW WORLD UP HERE! BUT HOW ARE YOU FLYING?". The bottom right panel says "I JUST TYPED import antigravity THAT'S IT? ... I ALSO SWALLOWED EVERYTHING IN THE FEEDING CHIMNEY FOR FORMATION. BUT I THINK THIS IS THE PYTHON."](assets/fig_p04_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[YOU'RE FLYING! HOW?] --> B[PYTHON!]
    C[I LEARNED IT LAST NIGHT. EVERYTHING IS SO SIMPLE! HELLO WORLD IS JUST print 'Hello, world!'] --> D[I DUNNO... DYNAMIC TYPING? WHITESPACE? COME JOIN US! PROGRAMMING IS FUN AGAIN! IT'S A WHOLE NEW WORLD UP HERE! BUT HOW ARE YOU FLYING?]
    D --> E[I JUST TYPED import antigravity THAT'S IT? ... I ALSO SWALLOWED EVERYTHING IN THE FEEDING CHIMNEY FOR FORMATION. BUT I THINK THIS IS THE PYTHON.]
```

- The comic strip is structured as a top panel and three bottom panels, with dialogue flowing from left to right and top to bottom.
- The top panel depicts a flying stick figure labeled "PYTHON!" above a landscape, with another stick figure on the ground exclaiming "YOU'RE FLYING! HOW?".
- The bottom panels contain sequential dialogue boxes with stick figures, illustrating a humorous narrative about learning Python and its `import antigravity` Easter egg.

</details>


CS101 Intro. to Computing (Fall 2017 - Sessional - I)

<!-- page 5 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS-CS (e.g. EE12ABC)  
**Semester:** SPRING – 2015  
**Time Allowed:** 1:00 hour  
**Course:** Computer Programming  

**Examination:** Sessional - I  
**Total Marks:** 30  
**Weightage:** 15  
**Date:** 09-03-2015  
**Instructor:** M. Tehseen  

---

**NOTE:** Attempt all questions.

---

## Q1. Answer the following questions briefly, consider this diagram for questions a to e. (10)


![4x4 grid of numbers from 1 to 16](assets/fig_p05_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

| 1  | 2  | 3  | 4  |
|----|----|----|----|
| 5  | 6  | 7  | 8  |
| 9  | 10 | 11 | 12 |
| 13 | 14 | 15 | 16 |

</details>


a. How many dimensions this array has.

b. Considering the base name is matrix, declare and initialize the given array using initialization at the time of declaration method.

c. Write a looping structure to print all the elements of this array column wise.

d. Write the statement to multiply variables containing values 9 and 4, and assigns it to the variable containing value 14.

e. Write a piece of code to calculate the sum of all the even values present in the last row.

f. Make a structure that can store Date in a format, 12 March, 2015.

g. Make a structure that can be used to store the following data of an employee.

   1. Name up to 10 characters.
   2. Salary and Age.
   3. Date of Joining.

h. Consider the following piece of code and comment what it does.
```cpp
struct Employee e[3];
strcpy(e[1].name, "KHAN");
```

i. Considering the same code as in question h above what will be the output of the following line.
```cpp
int i=1;
cout<<e[i].name;
cout<<e[i].name[i];
```

j. Write down the input and output statements to take the Date of joining at runtime and print it for e[1] variable.

---

## Q2. a. Write a program to calculate the average of the values present in an array of five elements, (5)
   1. Values in array should be taken at runtime in main.
   2. Two functions should be made one for calculating the sum and second for calculating the average both of the functions should be called in main.
   3. Array should be passed as argument where it is necessary.
   4. Don’t declare array globally.

b. Write a brief note on IF-Else statement and justify your elaboration with the help of proper example. (5)

---

## Q3. a. Write down the differences among FOR, WHILE and DO-WHILE loops. (5)

b. Write a program to take a number at runtime and display whether the number is prime or not. (5)

---

Paper Name  
Page 1 of
