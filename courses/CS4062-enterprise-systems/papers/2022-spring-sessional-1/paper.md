# 2022-spring-sessional-1

# National University
of Computer & Emerging Sciences Peshawar Campus

Program:  
Semester: Spring-2022  
Time Allowed: 01 hour  
Course: CS4071-Enterprise Systems Development  

Examination: Sessional-I  
Total Marks: 50 Weightage: 10  
Date:  
Instructor Name:  

---

**NOTE:** Attempt all questions.

---

## Q 1.  
Write a function `def solution(A, B, K)` that, given three integers A, B, and K, returns the number of integers within the range [A..B] that are divisible by K, i.e. { A ≤ i ≤ B, i mod K = 0 }.

For example, for A = 6, B = 11, and K = 2, your function should return 3, because there are three numbers divisible by 2 within the range [6 -- 11], namely 6, 8, and 10.

Write an efficient algorithm for the following assumptions:

- A and B are integers within the range [0 -- 1,000,000],
- K is an integer within the range [1 -- 1,000,000],
- A ≤ B.

(10 Marks)

---

## Q 2.  
Given two classes i.e. “Person” and “Student”. “Person” is a parent class, while “Student” is a child class, which inherits the “Person” class. Override the constructor and print method of superclass “Person” to get the expected output given at the end.

```python
class Person:
    def __init__(self, fname, lname):
        self.firstname = fname
        self.lastname = lname

    def print(self):
        print(self.firstname, self.lastname)

class Student(Person):
    ...
    ...
    ...

x = Student("Ahmad", "Ali", 1221)
x.print()
```

**Expected Output:**
```
Registration No: 1221
Name: Ahmad Ali
```

(05 Marks)
