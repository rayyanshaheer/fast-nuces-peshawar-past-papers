# 2020-spring-final

# National University
of Computer & Emerging Sciences Peshawar Campus

Program: BS (CS)  
Semester: Spring-2020  
Time Allowed: **03 hours**  
Course: Software Engineering (CS-303)  

Examination: Final Exam  
Total Marks: 55 Weightage: 55  
Date: **27th June, 2020**  
Instructor Name: Sara Rehmat  

---

**NOTE:** Attempt all questions.

---

## Marks Distribution:

| Q. No | 1  | 2  | 3  | 4  | 5  | 6  | 7  |
|-------|----|----|----|----|----|----|----|
| Total Marks | 10 | 11 | 6  | 6  | 5  | 7  | 10 |

---

## Q.1 For five out of the following six Java API, mention the design pattern, which you think, has been used in their designs. Give brief reasons for your answer. No marks will be given for just naming the pattern.

### i. JDBC (Java Database Connectivity) is the Java Application Programming Interface (API) that manages connecting to a database, issuing queries and commands, and handling result sets obtained from the database. Classes that implement the API are JDBC drivers, and the applications that rely on these drivers are abstractions that can work with any database for which a JDBC driver exists. The code accessing the data in a database, using JDBC, only needs to depend on the API interfaces such as Connection, Statement or ResultSet, instead of caring about the actual database system the application is connected to. For this reason, you can run the same code (using JDBC abstractions) against different RDBMS, and only the JDBC driver (implementation) needs to change. [2]

### ii. Consider the class `java.lang.Runtime`. Every Java application has a single instance of class Runtime that allows the application to interface with the environment in which the application is running. The current runtime can be obtained from the `getRuntime` method. An application cannot create its own instance of this class. [2]

### iii. Consider the interface `Enumeration<E>`. An object that implements the Enumeration interface generates a series of elements, one at a time. Successive calls to the `nextElement` method return successive elements of the series. Methods are provided to enumerate through the elements of a vector, the keys of a hashtable, and the values in a hashtable. [2]

For example the following code snippet prints all elements of a `Vector<E> v`:

```text
for (Enumeration<E> e = v.elements(); e.hasMoreElements();)
    System.out.println(e.nextElement());
```

### iv. The `InputStreamReader` class wraps an `InputStream`, thereby turning the byte based `InputStream` into a character based `Reader`. In other words, the `InputStreamReader` interprets the bytes of an `InputStream` as text instead of numerical data. [2]
