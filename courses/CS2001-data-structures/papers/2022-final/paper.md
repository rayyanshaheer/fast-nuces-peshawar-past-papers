# 2022-final

National University  
of Computer & Emerging Sciences Peshawar Campus  

Program: CS 20 (Section A, B & C)  
Semester: FALL – 2021  
Time Allowed: 3 hours  
Course: Data Structures  
Examination: Final Exam  
Total Marks: 75  
Date: 10th January, 2022  
Instructor: Mr. Fazl-e-Basit  

---

**NOTE:** Attempt all questions. You may ask for Rough sheet but it should be attached with this paper.  

---

**Q. 1)** Assume Singly Link List (SLL) exists in memory. Find the middle node of singly linked list recursively. *Note: Only Recursive Solution is acceptable.*  
[8]  

```text
int count(node *temp)
{
    if(head == NULL)
    {
        return;
    }
    if(temp->next != NULL)
    {
        node_count++;
        count(temp->next);
    }
    T_count = (node_count-1)/2;
    return node T_count;
}

node *check(node *temp)
{
    count(temp);
    temp = head;
    if(count != T_count)
    {
        count++;
        check(temp->next);
    }
    return temp;
}
```


<!-- page 2 -->

Q. 2) Declare 2D integer array which should take input one binary number in one row. Print & count all N-bit binary numbers having more 1's than 0's in all rows. [10]

<!-- page 3 -->

Q. 3) Palindrome is a word, reading the same backward as forward. These words that are read from left to right or from right to left reflects the same word such as MADAM, POP and DAD etc. write a program in C/C++ that uses Recursion to Check whether a doubly linked list, having single character in every node as info, is palindrome or not.

Note: Only Recursive Solution is acceptable. [7]

<!-- page 4 -->

Q. 4) Assume Singly Link List (SLL) with integer info exists in memory. Write code that counts how many combinations of adding two numbers of two nodes generate even numbers. [8]

<!-- page 5 -->

Q. 5) Assume Singly Ring (SR) with integer info exists in memory. User gives key to be searched. The code should tell whether the given key is present in the first half of the SR or present in the second half of the ring starting from Head node. You are not allowed to use any kind of counter inside code. [10]

<!-- page 6 -->

Q. 6) Assume that Binary Tree of integers exists in memory. Write down a Recursive (Non-Iterative) function definition which finds that every node except leaves has one child or not. [7]

<!-- page 7 -->

Q. 7) Write down a code for Bubble Sort Algorithm. Extra credit for Recursive Solution. [7]

<!-- page 8 -->

Q. 8) Write an Insert() function which adds a node in Threaded Binary Tree. Mention your structure definition as well. Code should have all necessary checks as well. [8]

```cpp
struct node
{
    int info;
    node *right, *left;
    int Lbit;
    int Rbit;
};

insert(node *temp, int key)
{
    if (dummy->left == dummy)
    {
        root = new node;
        root->info = key;
        dummy->left = root;
        dummy->Lbit = 1;
        root->left = root->right = dummy;
        root->Lbit = dummy->Lbit;
        root->Rbit = 0;
        return;
    }

    if (temp->info > key)
    {
        if (temp != NULL)
        {
            if (temp->info > key)
            {
                temp2 = new node;
                temp2->info = key;
                temp2->left = dummy;
                temp2->Lbit = temp->Lbit;
                temp->left = temp2;
                temp->Lbit = 1;
                temp2->right = dummy;
                temp2->Rbit = temp->Rbit;
                return;
            }
        }
    }

    if (temp->info < key)
    {
        temp2 = new node;
        temp2->info = key;
        temp2->right = dummy;
        temp2->Rbit = temp->Rbit;
        temp->right = temp2;
        temp->Rbit = 1;
        temp2->left = dummy;
        temp2->Lbit = temp->Lbit;
        return;
    }
}
```



Q. 9) One implementation of Insert() function & Inorder traversal function can call any function from your code.

<!-- page 9 -->

Q. 9) One implementation of Graph ADT is Adjacency List representation. Write down Insert_Node() function & Insert_Edge() function separately to insert new node and new edge in Graph respectively. User can call any function based on the user requirements. Declare all kinds of user defined data types used in your code. [10]

<!-- page 10 -->

b. Given an AVL tree, if the deleted node has one subtree, that subtree contains only one node (why?) Give arguments and prove it using an example AVL tree.

7. Consider an array based implementation of heap. Do the following:  
[7 + 7 = 14]  

a. Write a function isHeap, that determines whether a given binary tree is a heap or not by returning true or false respectively.  

b. Write a function named updateValue that takes two parameters, one is the position of a node in the heap and the other is the value to be placed at that position. Once the value of a node is updated in a heap, it might result in violation of the heap order (min or max heap), the heap must be re-organized. Write code in the same function to re-organize the values to make it a heap. Write the entire code yourself, do not assume that some of the functions are already present.

8. Consider the following graph:  
[2 + 4 + 4 = 10]  

![Graph with vertices A, B, C, D, E, F, G, H and weighted edges. Edges: A-B (2), A-D (1), A-C (7), B-E (3), B-D (4), D-G (5), G-F (6), G-H (8), C-H (7), F-H (6).](assets/fig_p10_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A -->|1| B
    A -->|1| D
    A -->|7| C
    B -->|3| E
    B <--|4| D
    D -->|5| G
    G -->|6| F
    G <--|8| H
    C -->|7| H
    F <--|6| H
```

- Nodes: A, B, C, D, E, F, G, H
- All edges are directed with weights as labeled in the diagram.
- Edge from B to D is labeled 4, and edge from D to B is not present — only B→D is shown. The diagram shows B←D (i.e., D→B) with weight 4. Corrected: D → B with weight 4.
- Edge from G to H is labeled 8, and H → G is not shown — only G→H is present.
- Edge from F to H is labeled 6, and H → F is not shown — only F→H is present.

**Correction to Mermaid:**

```mermaid
graph TD
    A -->|1| B
    A -->|1| D
    A -->|7| C
    B -->|3| E
    D -->|4| B
    D -->|5| G
    G -->|6| F
    G -->|8| H
    C -->|7| H
    F -->|6| H
```

- All directed edges and weights as per the diagram.
- Edge from D to B is labeled 4 (not B to D).
- Edge from F to H is labeled 6 (not H to F).
- Edge from G to H is labeled 8 (not H to G).

</details>


a. Provide adjacency list representation of the graph.  

b. Perform a breadth-first traversal of the graph shown above, starting with vertex A. Select the smallest edge (going to the smallest alphabet) first when appropriate. Show the queue and finished nodes at each step of the traversal.  

c. Perform a depth-first traversal of the graph shown above, starting with vertex A. Select the smallest edge (going to the smallest alphabet) first when appropriate. Show the stack and finished nodes at each step of the traversal.

The End
