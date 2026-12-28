# 2023-fall-sessional-2

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BCS  
**Semester:** Fall-2023  
**Time Allowed:** 01 hour  
**Course:** CS1004-Object Oriented Programming  

**Examination:** Sessional-II  
**Total Marks:** 40 **Weightage:** 15  
**Date:** November 14, 2023  
**Instructor Name:** Dr. Bahar Ali, Mr. Usman Wajid  

---

**NOTE:** Attempt all questions.

---

## [CLO 1] (10 marks)

**Q 1.** Write the short answers to the following:  
**NOTE // Do not write long codes if not asked.**

1. What is the difference between a dynamic array and a static array?  
2. What is a memory leak? What is the best way to avoid a memory leak in object-oriented programming?  
3. What is the difference between shallow copy and deep copy?  
4. What are the conditions in which a copy constructor executes?  
5. Mention the differences between a pointer and a reference in C++.

---

## [CLO 1] (5 marks)

**Q 2.** Consider the following C++ code and provide the output of the program.

```cpp
int main() {
    int num[5] = {400, 50, 200, 300, 800};
    int* ptr1 = num; // address of 0
    int* ptr3 = (int*)(((char*)ptr1) + 4);
    int* ptr2 = ptr1 + 2;
    *(ptr2 - 1) = 99;

    cout << "ptr1: " << *ptr1 << endl;
    cout << "ptr2: " << *ptr2 << endl;
    cout << "ptr3: " << *ptr3 << endl;
    cout << "ptr3+1: " << *(ptr3+1) << endl;
    cout << "ptr2+1: " << *(ptr2+1) << endl;
    return 0;
}
```

---

## [CLO 2] (10 marks)

**Q 3.** Consider an `Employee` class with attributes `emp_id` (auto-incremented), `name` (string), and `subjects` (string dynamic array). Provide the C++ code to implement the `Employee` class with a parameterized constructor and an overloaded copy constructor. Further, both the constructors should ensure that when a new `Employee` object is created, the `emp_id` is automatically incremented. The copy constructor will also ensure that the `name` and `subjects` are copied from the original object.
