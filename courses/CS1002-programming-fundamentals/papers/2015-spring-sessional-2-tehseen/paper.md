# sessional-2

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS-CS  
**Semester:** SPRING – 2015  
**Time Allowed:** 1:00 hour  
**Course:** Computer Programming  

**Examination:** Sessional - II  
**Total Marks:** 30  
**Weightage:** 15  
**Date:** 16-04-2015  
**Instructor:** M. Tehseen  

---

**NOTE:** Attempt all questions.

---

## Q1. Explain the difference between call by value and call by reference with the help of proper example, also comment which method is better and in which situation.  
**(10)**

---

## Q2.  
**a.** Make an object which can store time in the 12 hour format and contain two functions one to take the time at run time and second to show it.  
**(5)**

**b.** Make a class customer whose object can store name of a customer, customer id and age of a customer, object should be able to take the data and show it. Apart from it object should be able to modify the data and can return any data item in main. Use encapsulation to implement the object.  
**(5)**

---

## Q3.  
**a.** Find out the errors in the following code and write in brief the cause of the errors. Rewrite the code after removing the errors and show the output of the code.  
**(10)**

```cpp
class Distance {
private:
    int km, m;
    Distance(int k=0, int met=0)
    {
        km = k;
        m = met;
    }
public:
    static int i;
    void getDistance()
    {
        cout<<"Enter Kilo Meter :";
        cin>>km;
        cout<<"Enter Meter :";
        cin>>m;
    }
    void showDistance()
    {
        cout<<km<<"."<<m<<" Km";
    }
    static int getI()
    {
        return i;
    }
};
```

---

Page 1 of

<!-- page 2 -->

static void showl()  
{  
    cout<<i<<" "<<km<<" "<<m;  
}

int main(void)  
{  
    Distance::i = 10;  
    Distance d1, d2(3);  
    d1.i = 20;  
    d2.i = 30;  
    Distance::showl();  
    cout<<d1.get()<<d1.km;  
    return 0;  
}

**Output:**

```text
30
30
0
```
