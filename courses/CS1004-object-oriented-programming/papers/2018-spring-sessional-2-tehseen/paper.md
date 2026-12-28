# sessional-2

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS-CS  
**Semester:** Spring 2018  
**Time Allowed:** 1:00 hour  
**Course:** Computer Programming  

**Examination:** Sessional II  
**Total Marks:** 30, **Weightage:** 15  
**Date:** 29-3-2018  
**Instructor:** M. Tehseen  

---

**NOTE:** Attempt all questions.

---

## Q1 (A)  
Find out the errors in the following code and write in brief the cause of the errors. Rewrite the code after removing the errors and show the output of the code.  
[10]

```cpp
class Distance{
    private:
        int km, m;
        Distance(int k=0, int met=0) {
            km = k;
            m = met;
        }
    public:
        static int i;
        void getDistance(){
            cout<<"Enter Kilo Meter : ";
            cin>>km;
            cout<<"Enter Meter : ";
            cin>>m;
        }
        void showDistance(){
            cout<<km<<"."<<m<<" Km";
        }
        static int getI(){
            return i;
        }
        static void showI(){
            cout<<i<<" "<<km<<" "<<m;
        }
};

int main(void){
    Distance::i = 10;
    Distance d1, d2(3);
    d1.i = 20;
    d2.i = 30;
    Distance::showI();
    cout<<d1.getI()<<d1.km;
    return 0;
}
```

---

## Q2 (A)  
Make a class by the name of “Search” which will contain a function named “searchItem()”. This method will search a particular item present in a two dimensional array passed as argument and will return both the row and column indexes of the location of the item.  
[5]

## (B)  
Make three classes by the name of Bank, Customer and Account. Your implementation should depict the following relation between the classes.  
**Relation:** Bank has Customers and Customers has Accounts.  
[5]

---

Paper Name: Base

<!-- page 2 -->

Q3 (A) Make a class Fraction, which can store any fraction in the form of Numerator and Denominator after reading it from keyboard and overload the following operators for it.  
[6]  

a. >> (Extraction Operator).  

b. <= (Relational Less Than or Equal).  

c. -- (Decrement Post Fix Form)  

(B) Make a class “Date” that can be used to store date in the form of days, months and years. We wanted to track the number of instances active at a time include this feature in to the class.  
[4]
