# 2020-final

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS(CS)  
**Semester:** Spring-2020  
**Time Allowed:** 03 hours  
**Course:** CS218 – Data Structures  
**Examination:** Final  
**Total Marks:** 70  
**Weightage:** 50  
**Date:** 22/06/2020  
**Instructor Name:** Waqas Ali  

---

**NOTE:** Attempt all questions.

---

## 1. Consider a list of persons (names) and their phone numbers. You have to create a contact list (names and the phone numbers). You do not need to add more contacts to the list but frequently search for contacts based on their names in the list.

### a. Among the list data structures you have studied, recommend one data structure that is suitable for this scenario also state your arguments to justify your selection.

### b. Provide definition of the class(es) required for its implementation. You do not need to implement the functions such as insert(), delete(), search() etc. Just list the class(es) and their data members.

(5 + 5 = 10 Points)

---

## 2. Consider the same contact list as in Question 1 but with an added requirement that extra contacts needs to be added to the list regularly. Searching is still a priority and is performed on the names of the contacts.

### a. Suggest any data structure/process apart from the list based data structures for this scenario. Provide arguments to justify your selection.

### b. Using a contact list as an example show how (diagrammatically) would you insert the contacts into the data structure you have chosen.

(5 + 5 = 10 Points)

---

## 3. In a Queue data structure, we have two ends: front (for removal) and rear (for insertion). In array based implementation of Queues, enqueue (insertion) cannot be performed when the rear is at the last index of the array even if there are slots available at the start of the array, example below:


![Array representation of queue with elements 5,2,6,8,9,12 at indices 2 to 7, with front at index 2 and rear at index 7](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    subgraph Array[Array indices 0 to 7]
        A0[ ] -->|0| A1[ ] -->|1| A2[5] -->|2| A3[2] -->|3| A4[6] -->|4| A5[8] -->|5| A6[9] -->|6| A7[12] -->|7|
    end
    style A0 fill:#fff,stroke:#333,stroke-width:1px
    style A1 fill:#fff,stroke:#333,stroke-width:1px
    style A2 fill:#fff,stroke:#333,stroke-width:1px
    style A3 fill:#fff,stroke:#333,stroke-width:1px
    style A4 fill:#fff,stroke:#333,stroke-width:1px
    style A5 fill:#fff,stroke:#333,stroke-width:1px
    style A6 fill:#fff,stroke:#333,stroke-width:1px
    style A7 fill:#fff,stroke:#333,stroke-width:1px
```

- The array represents a queue with elements starting at index 2 (front) and ending at index 7 (rear).
- Indices 0 and 1 are empty, indicating the queue is not full and has unused space at the beginning.
- Elements in order: 5 (index 2), 2 (index 3), 6 (index 4), 8 (index 5), 9 (index 6), 12 (index 7).

</details>


**front**  
**rear**

One way to solve this problem is to picture the array as a circular array i.e. allow the rear and front indexes jump (wrap around) from the end to the start of the array. Consider if the size of the queue (number of elements) is kept fixed. Can the same problem explained above be solved using a Circular Linked List?

<!-- page 2 -->

list? If yes, then provide the queue implementation (in C++) considering you already have the circular linked list class. If you think the problem cannot be solved using a circular linked list then, state your arguments to prove your point.

(10 Points)

4. A barber wants to maintain record of their clients. Each client is represented by a client id, their name, the barber would also like to keep a record of the client’s gender.

a. Suggest a data structure which is suitable for this scenario, keeping in mind the following operations to be performed on the data (justify your selection with arguments):

i. Insert(client_id, name, gender) – Insert a new client.

ii. Update(client_id, name) – Update the name of the client specified by the client id.

iii. ClientDiff(client_id) – Difference between the number of men and women with the id less than client_id

b. Design and implement the class(es) required for this scenario including the operations mentioned above. You do not need to write code of the data structure you choose for this scenario (for example if you choose linked list you do not need to implement its functions like insert etc. If you need them just call them. Consider them to be provided to you)

(5 + 10 = 15 Points)

5. Consider the following list of tasks and their priorities.

| Tasks     | Priority |
|-----------|----------|
| Task 1    | 2        |
| Task 2    | 4        |
| Task 3    | 1        |
| Task 4    | 5        |
| Task 5    | 3        |
| Task 6    | 1        |

Create a class named PriorityTasks with two fields – One for the name of the task and the other one for the priority. Each task is to be performed based on its priority (higher number needs to be performed first).

a. Suggest a data structure such that the task with the highest priority can be accessed easily (i.e. with the lowest number of operations). You are not allowed to sort the list. Justify your selection with arguments.

b. Based on your selection of the data structure show how each of the task will be inserted into the data structures. Show each step diagrammatically.

(5 + 5 = 10 Points)

<!-- page 3 -->

6. Encode the following phrase using Huffman Codes and show each step of the process:  
**The best of both worlds**  
(5 Points)

7. Construct an expression tree of the following postfix expression and show each step of the process:  
**4 2 + 3 5 1 - * +**  
(5 Points)

8. Consider the following graph:  


![Directed graph with nodes A, B, C, D, E, F, G, H and directed edges: A→B, A→D, A→C, D→B, D→E, D→F, C→E, C→F, E→G, E→H, F→H, G→H](assets/fig_p03_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A --> B
    A --> D
    A --> C
    D --> B
    D --> E
    D --> F
    C --> E
    C --> F
    E --> G
    E --> H
    F --> H
    G --> H
```

- Nodes A, B, C, D, E, F, G, H are arranged in a layered structure from left to right.
- All edges are directed, forming a directed acyclic graph (DAG) with A as the source and H as the sink.
- Multiple paths exist from A to H, e.g., A→D→E→H, A→C→F→H, etc.

</details>


a. Provide adjacency list representation of the graph.  

b. Provide the breadth first traversal of the graph.  

c. Provide the breadth first traversal of the graph.  
(1 + 2 + 2 = 5 Points)

---

The End
