# 2023-fall-final

# National University of Computer & Emerging Sciences

**Program:** BS (SE/AI)  
**Semester:** Fall 2023  
**Time Allowed:** 3 hour  
**Course:** CS2001 - Data Structures  
**Examination:** Final  
**Marks:** 90, Weightage: 50  
**Date:** 16-12-2023  
**Instructor:** Waqas Ali  

---

**NOTE:** Attempt all questions.

---

## 1. Assume that a Binary Tree exists in memory. Write a Recursive function for finding whether this tree is a Strictly Binary Tree or not. (CLO 1)  
[8]

## 2. Given an array named `arr` containing N integers (Total Size of array is stored in `SIZE`). Write a function to delete a specified number (passed to the function) from the array after searching for it using pointers. Only pointer notations are allowed to be used. Zero credit for indexed based solution. Similarly, any type of counter is not allowed to be used. (CLO 1)  
[10]

## 3. Consider the following graph: (CLO 2)  
[4 + 4 + 3 + 4 = 15]  


![Graph with nodes A, B, C, D, E, F, G, H and weighted edges](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A -->|1| B
    A -->|1| D
    A -->|1| C
    B -->|2| E
    B -->|3| D
    D -->|3| G
    D -->|3| H
    C -->|6| H
    E -->|1| G
    E -->|5| F
    G -->|5| F
    H -->|7| F
```

- Nodes: A, B, C, D, E, F, G, H
- All edges are directed (arrows indicate direction)
- Edge weights are labeled above or beside the edges (e.g., 1, 2, 3, 5, 6, 7)
- The shaded region in the image does not affect the graph structure and is ignored as per instruction.

</details>


a. Provide adjacency matrix representation of the graph.  

b. Provide adjacency list representation of the graph.  

c. State which of the above representation is better and why.  

d. Mention how the in-degree and out-degree can be calculated for each representation.

## 4. The following questions are regarding linked lists:  
[7 + 8 = 15]  

a. Write a recursive function to print all the values in a circular linked list. ZERO credit for non-recursive solution.  

b. Consider a doubly linked list. A pointer named `current` is pointing to a node in the linked list which is not the last node. Do the following:  
   i. Insert a new node after `current`  
   ii. Swap the head node with the node to which `current` is pointing  

## 5. Write a function that takes a postfix expression as a parameter, then evaluates the expression and returns the answer. (CLO 3)  
[10]

---

SHOT ON OPPO

<!-- page 2 -->

Program: CS+SE+AI                    Examination: Final  
Semester: Fall 2023                  Total Marks/Weightage: 55  
Time Allowed: 02 hours 30 minutes    Instructor: Fariba Laiq  
Course: Data Structures              Date: 12th Dec 2023

**NOTE:**
- Attempt all questions.
- Don’t rush, carefully understand the problem and then go for solution.
- Understanding the question is the part of Exam.
- An individual may be assigned a straight-forward 0 if the submitted assessed task is copied/cheated from another individual/internet/found using internet or chatGPT.
- Create a folder named as Roll number, name and section, copy all the files (Q1.cpp, Q2.cpp, ….), in that folder and submit the folder.

--------------------------------------------------------------------------------

**Note:**
You will only be given marks for filling the unimplemented part. As the rest of the code is already provided to you.

You are given the template codes that contains the partially implemented structure of the program. So, you are not required to write the code from scratch. Simply implement the unimplemented parts in the template provided in the same folder.

## Haunted Mansion Exploration
### Implement Queue using array and Stack using linked list
**Weightage [20]**

In the heart of a mysterious forest, hidden away from the city, there exists a Haunted Mansion, having restless spirits and lost treasures. Brave paranormal investigators choose to explore this mansion, guided by the glow of their lanterns. The exploration of this mansion is fraught with supernatural challenges, and both queues and stacks are essential for their survival.

The queue contains the order of the places to explore in the mansion, that leads from the entrance till the exit. That will be already stored in the queue when program starts.

The stack will store the records of the most recent ghost encounters.

Otherwise, the explorer might get trapped in the dead end of the mansion.

The queue contains the order in the following way.

- The Gateway to Darkness (the entrance)
- The Creeping Corridor
- The abandoned lounge
- The haunted gallery
- The shadowed library
- The broken window (the exit)

Now while exploring any place, there is a chance that you will encounter a ghost, or an evil spirit if so, keep the record of that encounter in the stack, so that when you exit from the mansion, you can tell your head about the most recent ghost encounters, along with their place.

The program should be menu driven, when the program starts, the user can start exploring the mansion places one by one, after that he will explore the places in order according to the queue (note that the queue is already filled with the names of the places when program starts, user will not be going to enter the places names, the program will dequeue and display it on the screen). When he explores all the places of the mansion and left from it, simply print a message “You left safe and sound!” and display all the places where he encounters an evil spirit.

Implement the un-implemented methods and the main function. Make sure to write all the checks with each data structure.

Use your mind when to call which method of each data structure.

Below is a depiction of the places of the mansion for a better imagination (generated by GPT-4).
