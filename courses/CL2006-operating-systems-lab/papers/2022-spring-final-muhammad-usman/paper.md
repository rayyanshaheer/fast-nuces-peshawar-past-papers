# 2022

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** CS & SE  
**Semester:** Spring-2022  
**Time Allowed:** 02 hours 30 minutes  
**Course:** Operating Systems Lab  
**Date:** 6th June, 2022  

**Examination:** Final  
**Total Marks:** 50 Weightage: 50  
**Instructors:**  
Muhammad Usman  
Muhammad Hamza  

---

## NOTE:
- Attempt all questions.
- Don’t rush, carefully understand the problem and then go for solution.
- Understanding the question is the part of Exam.
- An individual may be assigned a straight-forward 0 if the submitted assessed task is copied/cheated from another individual/internet/found using internet.
- Create a folder named as Roll number, name and section i.e (21P-8721_Zain_4B), copy all the files (Q1.c,Q2.c), in that folder and submit the folder.

---

## Q # 1 [Marks 10]

In a C program, create an array of type int and size 10. Store 10 random integers (ranging from 20 - 70) in the array (the array must not be sorted). Create a new process, this process (child) should find the mean (average) of array elements by going through each index (i.e. 0 - 9). The process (child) should wait 1 second at each index of the array. After finding the mean the child process should send the mean number to the parent process by using any IPC mechanism. The parent process should wait for 5 seconds after creating the child process and then send an interrupt to the child process. The child process should respond by not getting interrupted and printing the following message:

> [Child] Let me finish my work first.

The parent process will then wait for 7 seconds and print the mean value sent by the child process.

<!-- page 2 -->

Q # 2 [Marks 10]. Model a fork() call in C/C++ so that your program can create a total of EXACTLY 7 processes (including the parent). Each Process should print its own Process ID.


![Process tree diagram showing Parent with three children (Child 1, Child 2, Child 3), Child 1 with two children (Child 4, Child 5), and Child 3 with one child (Child 6)](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    Parent --> Child 1
    Parent --> Child 2
    Parent --> Child 3
    Child 1 --> Child 4
    Child 1 --> Child 5
    Child 3 --> Child 6
```

- Tree structure represents a process hierarchy with Parent at root.
- Child 1 and Child 3 have children; Child 2 is a leaf.
- All nodes are labeled with text inside ovals; edges are undirected lines (but imply parent-to-child direction).

</details>


Q # 3 [Marks 10]. Write a shell script to backup a directory and its contents. The user will pass the path of the directory to the shell script as a parameter, the script will then create a new directory at the same path as the original one and naming it in the manner: directoryname_bak (where directoryname is the name of the original directory). After that the script will back up all the files and directories to the newly created directory.

Example:
Here data is the original directory and
data_bak is created by the script to backup the
contents of the data directory.

Hint: (String Concatenation)
```text
var1="Grades"
myvar2="$var1_backup"
```

<!-- page 3 -->


![Diagram showing two labeled boxes: "data" and "data_bak"](assets/fig_p03_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[data] 
    B[data_bak]
```

- Two distinct folder icons labeled "data" and "data_bak" are shown side-by-side.
- No connections or relationships are depicted between the two nodes.
- The diagram appears to represent a file system structure with two directories.

</details>


---

**Q # 4 [Marks 20].** Consider a cricket match of six overs (36 balls) and only two batsmen (called double wicket in the old days). 10 runs are deducted from the total score each time a batsman gets out, both the batsmen remain at the crease until the overs are complete. You are required to write a program to simulate a single innings of a double wicket cricket match by using threads.

Start out by declaring two global variables of type int, name them score and no_of_deliveries. The variable score will contain the current score of the team and no_of_deliveries will contain the number of balls bowled by all the bowlers combined. You can calculate the number of overs bowled by using the variable no_of_deliveries.

Create a structure as shown below. Each variable of the structure player will represent a single batsman. The variable p_score and p_out represent the player’s score and the number of times he got out respectively. In main create two variables of the struct player since we have two batsmen playing the game. Initialize p_score and p_out to zero for both batsmen.

```c
struct player {
    int p_score;
    int p_out;
};
```

Make your program so that there is one thread for each batsman. Each batsman will record his score and the number of times he got out by using the member variables of the structure player. One batsman will start out by facing the first delivery. You can generate the score for each delivery by using the rand() function (example given at the end). The random numbers must be between 0 – 6 (including 0 and 6). If a batsman scores 2, 4 or 6 on a single delivery (single ball) he will remain at the striker’s end. If he scores 1, 3 or 5 the strike will rotate (i.e. if player 1 was on strike then the strike will rotate and now player 2 will be at the striker’s end). If a batsman scores zero at a delivery, he will be considered out and 10 runs will be deducted from the total score and p_out variable for the batsman will be incremented. The name of the batsman who played the ball, the runs he scored on that particular delivery, the overs and balls bowled in that over should be displayed each time a ball is bowled. Each time a batsman scores his personal score will increase and the runs will be added to the total score as well. After the 6 overs (36 deliveries) are bowled the innings will end and the program should print the total score, each batsman’s individual score, the number of times he got out and the overs bowled. Since the score and no_of_deliveries are global variables and both the threads have access to these variables there is a chance of that a race condition may occur.

<!-- page 4 -->

You must write your program in such a way that only one thread can access the shared variables at a time. (hint: Mutual Exclusion). You can use any technique to avoid the race condition.

Your output should look like the one shown in below Figure (A sample of just one over (i.e. 6 balls), your output must have 6 overs (i.e. 36 balls)):

```
[Player 1] 5 run(s) in 0.1 overs
[Player 2] 3 run(s) in 0.2 overs
[Player 1] 0 run(s) - OUT! in 0.3 overs
[Player 1] 0 run(s) - OUT! in 0.4 overs
[Player 1] 2 run(s) in 0.5 overs
[Player 1] 0 run(s) - OUT! in 1.0 overs
-------------------------------
Total Score: -20 in 1.0 overs
[Batsman 1] Score: 7 Got out 3 times
[Batsman 2] Score: 3 Got out 0 times
```

Using the following line of code will return a random number between 0 – 6 (0 and 6 included):

```cpp
rand() % 7
```

Note: Use `srand(time(NULL))` in main before calling the `rand()` function. You will require the `stdlib.h` and `time.h` header files for this to work.

`srand` will generate different sequence of numbers each time your program runs.
