# 2023-final

**Sample Output:**

```text
Enter current temperature in Centigrade: 28
Cooling mode activated.
Do you want to enter another temperature? (y/n): y
Enter current temperature in Centigrade: 21
Heating mode activated.
Do you want to enter another temperature? (y/n): y
Enter current temperature in Centigrade: 500
Invalid input. Please enter a temperature between -10 and 50 degrees.
Enter current temperature in Centigrade: 24
Comfort mode, no action needed.
Do you want to enter another temperature? (y/n): n
--------------------------------------------------------------------------------
Fitness Tracker Data Analysis
Weightage [20]
```


Create a program for a fitness tracker that records daily step counts for a week. The user enters their step count for each day of the week into a 1D array. Design functions to calculate the total steps, average daily steps, and to identify the day with the highest step count. All of these functions should take the array as an argument. Include an option to set a weekly goal and a function to check if the goal was met, or not and display messages to user accordingly. Make sure to include the validity checks for the step count.

**Sample Output:**

```text
Enter steps for day 1: 300
Enter steps for day 2: 500
Enter steps for day 3: 400
Enter steps for day 4: 700
Enter steps for day 5: 1000
```


<!-- page 2 -->

Enter steps for day 6: 2000  
Enter steps for day 7: 3000  
Set your weekly step goal: 5000  
Total steps: 7900  
Average daily steps: 1128.57  
Highest step count was on day: 7  
Great job! You've met your goal!  

--------------------------------------------------------------------------------  

## Sum of Boundary Elements  
**Weightage [15]**  

Write a program that takes a 2D array as an input, pass it to a function, and prints the boundary elements, and sum of boundary elements of the array. Note that the dimension of the 2D array will be entered by the user.  

You must take the dimensions and the elements of the array from user and your program must work correct for any dimensions of the array.  

**For example:**  
If the entered matrix was  
1 2 3  
4 5 6  
7 8 9  

Boundary Matrix:  
1 2 3  
4   6  
7 8 9  

Sum of boundary is 40
