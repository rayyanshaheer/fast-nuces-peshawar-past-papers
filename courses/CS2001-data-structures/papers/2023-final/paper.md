# 2023-final

6. Assume that a Binary Search Tree already exists in memory. Write a function which counts the number of nodes at a given height in the tree. Do not compute the height of the tree. Assume it is computed and stored in a variable named `height`. Height on which number of nodes are to be counted should be passed to the function as a parameter. (CLO 3)  
[10]

7. To balance a binary search tree, we may set the requirement that each node have left and right subtrees of equal height. Every node in this form of tree is perfectly balanced. Discuss why AVL trees are essential if such a tree could be created. You may use a diagram to clarify your answer. (CLO 4)  
[7]

8. If we want a hash table that stores a set of strings, one possible hash function is the string's length i.e., $ h(x) = x.\text{length}() $. Is this a good hash function? Provide your arguments. A correct answer without a valid argument will not be considered. (CLO 4)  
[5]

9. Given an array containing a min-heap. Write a function to construct a tree based min-heap of the elements in the array. For example, the array and its equivalent tree-based min-heap are given below: (CLO 4)  
[10]

| 3 | 5 | 8 | 7 | 6 | 10 | 11 |
|---|---|---|---|---|----|----|


![tree-based min-heap diagram with nodes 3, 5, 8, 7, 6, 10, 11 and edges labeled with levels or indices](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[3] --> B[5]
    A --> C[8]
    B --> D[7]
    B --> E[6]
    C --> F[10]
    C --> G[11]
```

- The diagram represents a min-heap tree structure with root node 3.
- Nodes are arranged in a binary tree: 3 has children 5 and 8; 5 has children 7 and 6; 8 has children 10 and 11.
- All edges are directed downward, consistent with a heap structure.
- The handwritten numbers (e.g., 1, 2, 1', 2', etc.) appear to be annotations or indices unrelated to the heap structure and are ignored per instructions.

</details>


******** The End ********

<!-- page 2 -->



Sample Output:
```text
Start exploring the mansion?
1. Yes
2. No
1
Currently at: The Gateway to Darkness
```

<!-- page 3 -->

# Sample Output:

```text
Start exploring the mansion?
1. Yes
2. No
1
Currently at: The Gateway to Darkness
Did you encounter a ghost or an evil spirit?
1. Yes
2. No
2
Currently at: The Creeping Corridor
Did you encounter a ghost or an evil spirit?
1. Yes
2. No
1
What did you see?
A moving shadow
Currently at: The Abandoned Lounge
Did you encounter a ghost or an evil spirit?
1. Yes
2. No
1
What did you see?
A moving chair
Currently at: The Haunted Gallery
Did you encounter a ghost or an evil spirit?
1. Yes
2. No
2
Currently at: The Shadowed Library
Did you encounter a ghost or an evil spirit?
1. Yes
2. No
1
What did you see?
A falling book
Currently at: The Broken Window
Did you encounter a ghost or an evil spirit?
1. Yes
2. No
2
Yayyy, you escaped safe and sound!
Most recent ghosts/evil spirits encounters:
A falling book at: The Shadowed Library
A moving chair at: The Abandoned Lounge
A moving shadow at: The Creeping Corridor
```

---

# Employee Performance Evaluation Program

**Weightage [20]**

Develop a C++ program that uses a max heap data structure to rank employees based on their performance scores. The program should input employee data, calculate their scores based on predefined criteria, and use a max heap to store them in descending order of performance score.

Implement a structure or class `Employee` with relevant attributes such as `employeeID`, `name`, and performance metrics (e.g., percentage score in sales, `customerSatisfaction`, `projectCompletion`), and the overall performance score. All of these scores represent the values in percentage.

Define a scoring function within the class to calculate the performance score of each employee based on these metrics.

**Performance Score = sales + customer satisfaction + project completion**

The program will be menu driven where the user will have the choice to:

1. Enter a new employee details  
2. Search an employee against a specific performance score.  
3. Get the top-ranking employee  
4. Update an employee score  
5. Exit  

When the user selects the get top ranking employee, the program should display the top-ranking employee among the current employees and after that remove it from the tree. Similar action will be performed when the user wants to get the top-ranking employee again. The program should display the top-ranking employee among the employees that are present in the tree currently.

When the user wants to update an employee score, the program should ask the new values for all of three scores, and update the info and also correctly places the node in the tree.

<!-- page 4 -->

Menu:  
1. Enter a new employee details  
2. Get the top-ranking employee  
3. Update an employee's scores  
4. Display employee rankings  
5. Exit  
1  
Enter Employee ID: 100  
Enter Employee Name: Fariba  
Enter Sales (in percentage): 90  
Enter Customer Satisfaction (in percentage): 80  
Enter Project Completion Efficiency (in percentage): 70  
Employee added successfully!

Menu:  
1. Enter a new employee details  
2. Get the top-ranking employee  
3. Update an employee's scores  
4. Display employee rankings  
5. Exit  
1  
Enter Employee ID: 200
Enter Employee Name: Ali
Enter Sales (in percentage): 60
Enter Customer Satisfaction (in percentage): 70
Enter Project Completion Efficiency (in percentage): 50
Employee added successfully!

Menu:

1. Enter a new employee details
2. Get the top-ranking employee
3. Update an employee's scores
4. Display employee rankings
5. Exit
1
Enter Employee ID: 300
Enter Employee Name: Hina
Enter Sales (in percentage): 40
Enter Customer Satisfaction (in percentage): 60
Enter Project Completion Efficiency (in percentage): 70
Employee added successfully!

Menu:

1. Enter a new employee details
2. Get the top-ranking employee
3. Update an employee's scores
4. Display employee rankings
5. Exit
4
Employee Rankings:
Employee ID: 100, Name: Fariba, Performance Score: 240
Employee ID: 200, Name: Ali, Performance Score: 180
Employee ID: 300, Name: Hina, Performance Score: 170

Menu:

1. Enter a new employee details
2. Get the top-ranking employee
3. Update an employee's scores
4. Display employee rankings
5. Exit
2
Top-ranking employee: Fariba with performance score: 240

Movie Recommendation System
Weightage [15]

Develop a movie recommendation system that combines binary search trees and an array with any sorting algorithm of your choice, to provide personalized movie recommendations to users.

Create a menu-driven program that has the following choices:

1. Add a movie
2. Delete a movie
3. Recommend movies
4. Display Movies

When the user wants to add a movie, the program should ask the following info:

- Movie ID
- Title
- Genre
- Ratings

The movies will be stored in the BST on the basis of the movie ID.

<!-- page 5 -->

4. Display employee rankings  
5. Exit  
2  
Top-ranking employee: Fariba with performance score: 240

# Movie Recommendation System
**Weightage [15]**

Develop a movie recommendation system that combines binary search trees and an array with any sorting algorithm of your choice, to provide personalized movie recommendations to users.

Create a menu-driven program that has the following choices:  
1. Add a movie  
2. Delete a movie  
3. Recommend movies  
4. Display Movies

When the user wants to add a movie, the program should ask the following info:

- Movie ID
- Title
- Genre
- Ratings

The movies will be stored in the BST on the basis of the movie ID.

The movies will also get stored in an array (make a fixed size array of 5 elements). When the user selected display movies, the program actually displays the sorted array and show movie names along with their ratings in descending order.

When the user selects recommend movies, the program should ask the user, about his favorite genre, the program will display all the movies of that genre.

When a user selects delete a movie, the program should delete the movie by ID or name from the tree.

**Note:** In this task, you will be given a template that has partially implemented code, but has some errors too, you are supposed to fix the errors and adjust to code to the requirements, and complete the template by implementing the unimplemented methods.

**Sample Output:**
Imagine it yourself this time! 😊

**BEST OF LUCK!**
