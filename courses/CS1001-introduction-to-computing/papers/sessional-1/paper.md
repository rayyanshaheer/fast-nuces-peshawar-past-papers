# sessional-1

# NATIONAL UNIVERSITY
## OF COMPUTER & EMERGING SCIENCES
### PESHAWAR CAMPUS

---

**Name:** Mehboob Ali  
**Semester:** Fall 2017  
**Time allowed:** 60 mins  
**Course:** CS101 Intro. to Computing  

**Examination:** Sessional - I  
**Total marks:** 18  
**Weight:** 10  
**Date:** Sep, 2017  
**Instructor:** Dr. Nauman  

---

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


![Hand-drawn diagram illustrating abstraction: input → black box (labeled "computer") → output, with "how it is done" labeled as "don't matter" and arrows showing internal steps being ignored. Text above: "Abstraction means 'A task is given to a computer or data is input into computer and once it completes the work, how it is done we don't care, just we put input it gives output is called Abstraction.'"](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[Input] --> B(Computer)
    B --> C[Output]
    style B fill:#f9f9f9,stroke:#333,stroke-width:2px
    B -->|Internal steps (ignored)| D[How it is done]
    D -->|Don't matter| B
```

- The "Computer" box represents a black box abstraction.
- Arrows from the black box to "How it is done" and back are labeled to indicate internal processes are irrelevant.
- The diagram visually emphasizes that only input and output matter in abstraction.

</details>


---

CS101 Intro. to Computing (Fall 2017 - Sessional - I)

<!-- page 2 -->

2. In what sense is a software crash a good thing? (Crash, not clash.)

3. What is the final value we get when we evaluate the following expression.

True or False and False or False

4. Write a single-line piece of code to find the highest number from the following: 1, 24, 7, 8, 11, 23, 9, 3, 98

5. What would be the result of the following piece of code. Give a one-line explanation as to why you would get this output.

```text
y = 4
t = pow(y, 2)
print T
```

6. What will be the value of this expression. You must show your working in the box below.

$$
\max(\min(-8, -9), \min(\pow(2, 2), -7))
$$

CS101 Intro. to Computing (Fall 2017 - Sessional - I)

<!-- page 3 -->

7. You can use the sqrt method from the math module using two methods:

```
math.sqrt(36)
```

or

```
sqrt(36)
```

Your import statements for each of these method would look different. What would these two import statements be?

First import = `import math`  
Second import = `from math import sqrt`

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



CS101 Intro. to Computing (Fall 2017 - Sessional - I)

<!-- page 4 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Name:**  
**Program:** BSCS  
**Semester:** SPRING – 2018  
**Time Allowed:** 1:00 hour  
**Course:** CS101 (Introduction to Computing)  
**Examination:** Sessional I  
**Total Marks:** 25  
**Weightage:** 15%  
**Date:** 19/2/2018  
**Instructor:** Shakir Ullah Shah  

---

**NOTE:** Attempt all questions. In case of an ambiguity in a question, make an assumption, write your assumption and carry on with the question. Two marks for intuitive and meaningful Identifier names and function documentation. Hint for last question: dx = x2 – x1, dy = y2 – y1

---

## 1. In the following code there are two NameError. Try to locate and correct it: [2]

```python
def fizzbuzz(number):
    output = str(number)
    if number % 3 == 0:
        output = output+"is divisible by 3"
    return putput
print fizzbuzz(123)
```

---

## 2. What will be the output of the following: [2+3+5]

### 2.1
```python
def print_numbers(n):
    if n==1:
        print n
        #return
    else:
        print n
        print_numbers(n-1)
print print_numbers(7)
```

### 2.2
```python
def newLine():
    print '|'+' '*5+'|'

def threeLines():
    newLine()
    newLine()
    newLine()

print "First Line."
threeLines()
print "Second Line."
```

### 2.3
```python
def my_function(x,y,z):
    if x>y:
        if y>z:
            return x,y,z
        elif x>z:
            return x,z,y

print 1,my_function(1,2,3)
print 2,my_function(1,3,2)
print 3,my_function(2,1,3)
print 4,my_function(2,3,1)
print 5,my_function(3,1,2)
print 6,my_function(3,2,1)
```

---

## 3. Declare a variable ‘dollars’ and ‘cents’ and assign them 50 and 30 respectively, then show the output like I have $50.30 [3]

---

## 4. Write a function ‘isDivisible’ that takes two arguments. isDivisible returns either True or False to indicate whether the first parameter is or is not divisible by second parameter. e.g. [4]

```text
isDivisible(12,5)          isDivisible(8,2)
12 is not divisible by 5    8 is divisible by 2
```

---

## 5. Write a function ‘distance’ to find the distance between two points, given by the coordinates (x1, y1) and (x2, y2). By the Pythagorean theorem, the distance is: [6]

$$
\text{Distance} = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}
$$

$$
\text{distance}(1,2,4,6) = \sqrt{(4-1)^2 + (6-2)^2} = \sqrt{3^2 + 4^2} = \sqrt{9 + 16} = \sqrt{25} = 5.0
$$

---

**Paper Name:** Introduction to Computing

<!-- page 5 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** CS-14  
**Semester:** FALL - 2014  
**Time Allowed:** 1:00 hour  
**Course:** Introduction to Computing [REDACTED]  

**Examination:** Sessional - I  
**Total Marks:** 26  
**Weightage:** 15  

---

**NOTE:** Attempt all questions.

---

## Section 1: Answer all of the following questions and please be precise in your answers (no more than 3 lines for any definition).  
**(Marks: 10)**

1. What is a CPU and what are its functions?  
2. What are the two basic units of CPU and what are their functions?  
3. What are the 4 steps in Machine Cycle?  
4. What are the two types of memory contained in system units?  
5. What are the three basic types of RAM chip?  
6. What is a port and name any three ports?  
7. What is a Bus and name different type of buses?  
8. What is an input device and name any 3 input devices?  
9. What is an output devices and name any 3 output devices?  
10. What is an IP address and domain name?

---

## Section 2: Convert the following numbers into the given bases.  
**(Marks: 10)**

1. (51)₁₀ = ( )₂  
2. (56)₈ = ( )₂  
3. (DA56)₁₆ = ( )₂  
4. (1110101100101000)₂ = ( )₁₆  
5. (10101)₂ = ( )₁₀  
6. (11010011)₂ = ( )₈  
7. (2F8)₁₆ = ( )₁₀  
8. (35)₁₀ = ( )₈  
9. (AB)₁₆ = ( )₈  
10. (97)₈ = ( )₁₀

---

Paper Name  
of  

Page 1
