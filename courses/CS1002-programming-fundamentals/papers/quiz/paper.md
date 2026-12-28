# quiz

Q.2  
Show the output of the following programs: (15 points)

a)  
```cpp
#include<iostream>
class Base {
public:
    Base(){cout<<"Base"<<endl;}
    Base(int i){cout<<"Base"<<i<<endl;}
    ~Base(){cout<<"Destruct Base"<<endl;}
};
class Der: public Base{
public:
    Der(){cout<<"Der"<<endl;}
    Der(int i): Base(i){cout<<"Der"<<i<<endl;}
    ~Der(){cout<<"Destruct Der"<<endl;}
};
int main(){
    Base a;
    Der d(2);
    return 0;
}
```

b)  
```cpp
int main()
{
    int a = 123;
    int b = 456;
    int* c[2];
    int** d;

    c[0] = &a;
    c[1] = &b;
    d = &c[0];

    cout << *c[1] << endl;
    cout << **d << endl;

    return 0;
}
```

c)  
```cpp
int *p;
int *q;
p=new int;
*p=43;
q=p;
*q=52;
p=new int;
*p=78;
q=new int;
*q=*p;
cout<<*p<<" "<<*q<<endl;
```

<!-- page 2 -->

# Quiz # 2  
Section B  

Name: ________________  

Write a function that takes $a$, $b$, $c$ and $N$ as arguments and then apply the $\sum$ from 1 to $N$ (means addition from 1 to $N$) on the given quadratic formula.

$$  
\sum_{i=1}^{N} \frac{-b + \sqrt{b^2 - 4ac}}{2a}  
$$
