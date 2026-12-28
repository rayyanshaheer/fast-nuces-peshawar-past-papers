# sessional-1

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS-CS  
**Semester:** Spring 2018  
**Time Allowed:** 1:00 hour  
**Course:** Computer Programming  

**Examination:** Sessional I  
**Total Marks:** 30  
**Weightage:** 15  
**Date:** 19-2-2018  
**Instructor:** M. Tehseen  

---

**NOTE:** Attempt all questions.

---

## Q1

**(A)** Make a program to calculate the sum of first 10 even numbers using a recursion.  
[5]

**(B)** Write a program that will make 2 dimensional array of size 4 x 3. This array will be passed as an argument to a function named “Average” that will calculate the average of the values present at every row of the array and will return it to the called function.  
[5]

---

## Q2

**(A)** What will be the output of the following code. “strncmp()” compares two strings up to the length given as 3rd argument and returns zero if it matches otherwise returns 1 and “strlen()” returns length of the string.  
[5]

```cpp
int myStrStr(char * str, char * sub) {
    int flag = 0;
    int i=0,len1=0,len2=0;
    len1 = strlen(str);
    len2 = strlen(sub);
    while(str[i] != '\0') {
        if(str[i] == sub[0]) {
            if((i+len2)>len1)
                break;
            if(strncmp(str+i, sub, len2) == 0) {
                flag = 1;
                break;
            }
        }
        i++;
    }
    return flag;
}
```

**(B)** Make a class “Student” whose object can store name of a student (String), roll number (int) and marks percentage (float). Analyze the problem and include the constructors for each and every case of data initialization (which is feasible) in the implementation.  
[5]

---

## Q3

**(A)** Make a class Sorter containing a function named “Bubble_Sort”, which will sort an array of structure named “Customer”. “Customer” object will contain Name of a customer, Customer Id and Business value of the customer. This array will be passed as an argument to the object and object will return the sorted array in ascending order on the basis of business value of the customer.  
[10]

---

Paper Name
