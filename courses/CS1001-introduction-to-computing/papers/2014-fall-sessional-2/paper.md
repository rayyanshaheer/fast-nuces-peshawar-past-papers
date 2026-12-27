# sessional-2

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** CS-14  
**Semester:** FALL – 2014  
**Time Allowed:** 1:00 hour  
**Course:** Introduction to Computing [REDACTED]  

**Examination:** Sessional - 2  
**Total Marks:** 170  
**Weightage:** 15  
**Date:** 01/11/2014  

---

**NOTE:** Attempt all questions. (Total Marks: 170)

---

## Section 1: Mark the following statements as true or false. Please write True and False in your answers. (Marks: 20)

1) An identifier can be any sequence of digits and letters.  
2) If a=4; and b=3; then after the statement a=b; the value of b is still 3.  
3) In the statement cin>>x; x must be a variable.  
4) In the statement cin>>y; y can only be an int or a double variable.  
5) The statement cin>> num; is equivalent to the statement num>>cin;  
6) The result of logical expression cannot be assigned to an int variable.  
7) Every if statement must have a corresponding else.  
8) It is possible that the body of a while loop may not execute at all.  
9) The expression in the following if statement:  
   ```cpp
   if (score = 30)
       Grade = 'A';
   ```
   Always evaluates to true.  

10) In C++, both ! and != are logical operators.

---

## Section 2: Please note that due to MicroSoft Office format, all the first letters in beginning of the code or variable may appear in CAPITAL so do not confuse it with an error (eg. Cin>> appears instead of cin>>, or Int appears instead of int, variable Alpha appears instead of alpha etc., i.e. Variable = variable)

**(Q1 → Q12 = 05x12 = 120 points)**  
**(Q13 = 10 points, Q14 = 20 points)**

1) Declare int variable x and y. Initialize x to 25 and y to 18.  
2) Update the value of variable x (in question 1) by adding 5 to it.  
3) Swap the contents of variable x and y, from the above given questions.  
4) Suppose X, Y, Z and W are int variables. What value is assigned to each of these variables after the last statement executes?  
   ```cpp
   x=5; Z=3; Y=X-Z;
   Z=Z*Y+3;
   W=X-Z*Z;
   Z=W-X;
   W++;
   ```

5) Given the input: 46, A, 49 and the C++ code:  
   ```cpp
   Int x=10, y=18;
   Char z= 'A';
   Cin>>x<<y<<z;
   Cout<<x<<" "<<y<<" "<<z;
   ```
   What is the Output?

6) Correct the following code so that it prints the correct message.  
   ```cpp
   If (score > = 60)
       Cout<<"You pass." << endl;
   Else;
       Cout<<"You fail." << endl;
   ```

---

ITC

<!-- page 2 -->

7) Suppose the input is 5. What is the value of alpha after the following C++ code executes?

```cpp
cin>> alpha;
switch (alpha)
{
    Case 1:
    Case 2:
        Alpha = alpha +2;
        Break;
    Case 4:
        Alpha++;
    Case 5:
        Alpha=2*alpha;  (O
    Case 6:
        Alpha= alpha +5;  (S
        Break;
    Default:
        Alpha--;
}
```

8) What is the output of the following code? Assume all variables are properly declared.

```cpp
Int age=20;
If (age > 16)
{
    Cout<<"Did you get the Driving License? "<<endl;
}
```

9) Suppose the user input choice =1. What is the output of the following code? Assume all variables are properly declared.

```cpp
cin >> choice;
// switch Statement //-------------------
switch (choice)
{
    case 1 : cout << "You chose choice 1" << endl;
    case 2 : cout << "You chose choice 2" << endl;
    default :
        cout << "You entered a wrong selection" << endl;
}
```

10) What is the output of the following code?

```cpp
for (int i = 0; i <= 10; i+=2)
{
    cout << i << endl;
}
```

11) What is the output of the following code?

```cpp
for(i = 1; i <= 3; i++)
{
    cout<<"Output a line of stars."<<endl;
    cout<<"*"<<endl;
}
```

12) What is the output of the following C++ code?

```cpp
Num= 1;
While (num < 10)
{
    Cout<< num << " ";
    Num= num +2;
}
Cout<<endl;
```

(For Question 13 and 14, please do begin your code from inside the main() function, no need to write the header statements.)

13) Write a program, which ask the user to input any number less 100 and the program would tell whether the number is even or odd.

14) Write a program using Nested for loops, which outputs Hours, Minutes and Seconds, like in a digital clock format i.e. HH:MM:SS. Declare three variables HH, MM and SS, each for Hours, Minutes and Seconds respectively. The outputs must be like the following:

```
00:00:00
00:01:01
.
.
.
23:59:59
```

ITC
