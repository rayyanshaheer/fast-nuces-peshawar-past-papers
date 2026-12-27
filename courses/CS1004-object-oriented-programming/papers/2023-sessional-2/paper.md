# 2023-sessional-2

[CLO 2] (15 marks)

Q 4. Look at the given C++ code having classes Base, PublicDerived, ProtectedDerived, and PrivateDerived. The code includes several lines numbered from (1) to (15). For each numbered line, determine and explain whether the access is legal or not based on the type of inheritance and the visibility of the variables. Also, provide a reason for each case (legal/ illegal).

NOTE// Answers without reason will receive 0 marks.

```cpp
class Base {
    public:
        int publicVar = 10;
    protected:
        int protectedVar = 20;
    private:
        int privateVar = 30;
};

class PublicDerived : public Base {
    public:
        void display() {
            cout << "Public Variable: " << publicVar << endl;     // (1)
            cout << "Protected Variable: " << protectedVar << endl; // (2)
            cout << "Private Variable: " << privateVar << endl;   // (3)
        }
};

class ProtectedDerived : protected Base {
    public:
        void display() {
            cout << "Public Variable: " << publicVar << endl;     // (4)
            cout << "Protected Variable: " << protectedVar << endl; // (5)
            cout << "Private Variable: " << privateVar << endl;   // (6)
        }
};

class PrivateDerived : private Base {
    public:
        void display() {
            cout << "Public Variable: " << publicVar << endl;     // (7)
            cout << "Protected Variable: " << protectedVar << endl; // (8)
            cout << "Private Variable: " << privateVar << endl;   // (9)
        }
};

int main() {
    PublicDerived publicObj;
    cout << publicObj.publicVar << endl;                          // (10)
    cout << publicObj.protectedVar << endl;                       // (11)
    ProtectedDerived protectedObj;
    cout << protectedObj.publicVar << endl;                       // (12)
    cout << protectedObj.protectedVar << endl;                    // (13)
    PrivateDerived privateObj;
    cout << privateObj.publicVar << endl;                         // (14)
    cout << privateObj.protectedVar << endl;                      // (15)
    return 0;
}
```

Objectcion Oriented Programming
