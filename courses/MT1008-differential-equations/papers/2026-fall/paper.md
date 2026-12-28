# 2026-fall

# National University of Computer and Emerging Sciences
Peshawar Campus

```cpp
int size;
public:
ElectricityBill() {
    // complete the required code
}
ElectricityBill(int s) {
    // complete the required code
}
// overload the required operators
};
int main() {
    ElectricityBill b1(3); // creates object with integer array of size 3 and initializes with 0
    ElectricityBill b2;    // creates object with integer array of size 0
    b1[0] = 120;           // assigns 120 units at index 0
    b1[2] = 300;           // assigns 300 units at index 2
}
```

## Part B

You are given the following `main()` function: Complete the code by writing the class definition of this code. The class contains only one integer data member named as “value” and requires certain operators to be overloaded.

```cpp
int main() {
    Score s1, s2;
    cin >> s1 >> s2;
    Score s3 = s1 + s2;
    ++s3;
    cout << s3 << endl;
    if (!s3) {
        cout << "Score is zero." << endl;
    } else {
        cout << "Non zero score." << endl;
    }
    return 0;
}
```

| Question 6 | 12 Marks | Estimated time 25 Min |
|------------|----------|-----------------------|
| An automated University Library Management System is being implemented at a campus. You are required to design three classes for this system: **Library**, **Book**, and **Student**. Students borrow books from the university library using their student ID cards. The **Book** class maintains information about books available in the library, while the **Student** class stores student information, including their name and student ID. The **Library** class maintains a record of all books issued to students. Each time a student borrows a book, the `issueBook()` function of the **Library** class is called to store the record of the issued book along with the student's information. Identify the relationship between all three classes and implement them accordingly. You may define appropriate data members and functions as needed. | | |

FALL 2026 Department of Computer Science Page 4 of 4
