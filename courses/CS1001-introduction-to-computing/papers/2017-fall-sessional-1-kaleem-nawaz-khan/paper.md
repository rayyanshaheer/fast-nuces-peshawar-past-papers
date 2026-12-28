# 2017-fall-sessional-1

Program: CS  
Semester: FALL – 2017  
Time Allowed: 2 hours  
Course: Introduction to Computing Lab  
Examination: Mid Exam  
Total Marks: 45 (Weightage: 15%)  
Date: 8th Dec, 2017  
Lab Instructor: Kaleem Nawaz Khan  

---

1. Write a python program to generate N random values between 0 and 100 and get their mean μ and the standard deviation SD using the following formulas. Mean and SD must be calculated separately. [8]  

$$  
\mu = \sum_{i=1}^{N} X_i / N \quad \quad SD = \sum_{i=1}^{N} (X_i - \mu)^2 / N
$$

2. (a) Write a program that generates 100 random integers that are either 0 or 1. Store these numbers in a list. Pass this list to a function that finds the longest run of zeros, the largest number of zeros in a row. For instance, the longest run of zeros in [1,0,1,1,0,0,0,0,1,0,0] is 4. The function should return this value. [8]  

(b) “Sc1.py” file contains a function “RmDup” that takes a list as an argument and removes any repeated items from a list so that each item appears at most once. The function returns this list of unique items. For instance, the list [1,1,2,3,4,3,0,0] would become [1,2,3,4,0]. Another file “Sc2.py” imports “Sc1.py” and passes a list to “RmDup” and prints the return results from “RmDup”. [10]  

3. You are given a file called students.txt. A typical line in the file looks like:  

Walter melon          melon@email.msmary.edu      555-3141  

There is a name, an email address, and a phone number, each separated by tabs. Write a program that reads through the file line-by-line, and for each line, capitalizes the first letter of the first and last name and adds the area code 301 to the phone number. Your program should write this to a new file called students2.txt. Here is what the first line of the new file should look like:  

Walter Melon          melon@email.msmary.edu      301-555-3141  

[8]  

4. A dictionary that contains ten user names and passwords. A program should ask the user to enter their username and password. If the username is not in the dictionary, the program should indicate that the person is not a valid user of the system. If the username is in the dictionary, but the user does not enter the right password, the program should say that the password is invalid. If the password is correct, then the program should tell the user that they are now logged in to the system. [5]  

5. The digital root of a number n is obtained as follows: Add up the digits of n to get a new number. Add up the digits of that to get another new number. Keep doing this until you get a number that has only one digit. That number is the digital root. For example, if n = 45893, we add up the digits to get 4 + 5 + 8 + 9 + 3 = 29. We then add up the digits of 29 to get 2 + 9 = 11. We then add up the digits of 11 to get 1 + 1 = 2. Since 2 has only one digit, 2 is our digital root. Write a function that returns the digital root of an integer n. [6]  

Good Luck ☺!
