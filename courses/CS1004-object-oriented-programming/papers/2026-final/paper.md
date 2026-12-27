# 2026-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Object Oriented Programming (CS1004)  
**Final - Exam**  

Date: December 14 2026  
Course Instructor(s): M. Zulqarnain  

Total Time (Hrs.): 3  
Total Marks: 100  
Total Questions: 6  


---


## Attempt all the questions.  

### CLO : 1. Demonstrate the basic concepts of OOP.  

| Question 1 | 3*6 = Marks 18 | Estimated time 30 Min |  
|------------|----------------|------------------------|  
| Answer the following questions. Be remember your answer should not exceed than 6 lines. | | |  

a) Does composition imply ownership? How is it different from aggregation in terms of lifetime?  
b) What will happen if a subclass does not implement all abstract methods of its abstract superclass?  
c) Can a class be both abstract and concrete at the same time? Justify your answer.  
d) What is abstract class. How many objects of abstract class are instantiated.  
e) What are the two conditions that is necessary to achieve run time polymorphism?  
f) What are the possible solutions for the problem arising due to overloading + operator if we want to add `sum = Clerk + Driver + Secretary` using `double operator+(Employee& emp);`  

---

### CLO2 : Apply OOP concepts to computing problem for related problems.  

| Question 2 | 5*4 = Marks 20 | Estimated time 30 Min |  
|------------|----------------|------------------------|  

| Part A : | Part B : |  
|----------|----------|  

| ```cpp  
int main() {  
    int arr[] = {10, -4, 7, 12, 5, 9, 3, 15, 6};  
    int* ptr;  
    ptr = arr;  
    arr[2] += 20;  
    cout << "First: " << *ptr << endl;  
    *ptr += 5;  
    ptr += 2;  
    cout << "Second: " << ++(*ptr) << endl;  
    ptr++;  
    cout << "Third: " << ptr[1] << endl;  
    ptr -= 2;  
    cout << "Fourth: " << *(ptr + 3) * 2 << endl;  
    return 0;  
}  
``` | ```cpp  
int* calculate(int* ptr) {  
    int a = 12;  
    int** p2 = &ptr;  
    *(*p2) = a - 4;  
    return *p2;  
}  
int main() {  
    int num = 20;  
    int* p = &num;  
    int* q = calculate(p);  
    *q += 3;  
    cout << (*p) + (*q);  
    return 0;  
}  
``` |  

| Part C : | Part D : |  
|----------|----------|  

| ```cpp  
class Base {  
``` | |  

---

FALL 2026  
Department of Computer Science
