# 2025-fall

National University  
of Computer & Emerging Sciences Peshawar Campus  

Semester: Fall 2025  
Marks: 50  
Time Allowed: 2 hrs  
2025  
Course: OOP LAB (Sec A)  

Roll Number: [REDACTED]  
Exam: Mid  
Weightage: 15  
Date: Thursday, 16th October  
Instructor: Hamza Raziq  

Note:  

- Attempt all questions.  
- Write complete, compilable C++ programs  
- Use meaningful variable names and include comments  
- Test your programs with the provided sample inputs  
- Programs must handle invalid input appropriately  
- Submit well-organized, readable code  
- Create a folder with the format (RollNo_yourname). Include all the CPP files (Q1.cpp) in that folder. Use the following format for naming the files (QuestionNo.cpp).  
- An individual may be assigned a straight-forward 0 if the submitted assessed task is copied/cheated from friend or internet/LLM.  

Before you start BEST OF LUCK!!! (I know people usually write it at the end but what's the point of that?)  

Question 1: The GameObject Class  

- Difficulty: Easy  
- Marks: 5  
- Estimated Time: 20 minutes

<!-- page 2 -->

Task: Write a C++ class named `GameObject` to represent a basic object in a 2D video game.

Requirements:

1. The class should have three **private** member variables:
   - `name` (a string)
   - `xPosition` (an integer)
   - `yPosition` (an integer)

2. Implement a **default constructor** that sets the `name` to `"Unnamed"` and both positions to `0`.

3. Implement a **parameterized constructor** that takes a `string` for the name and two integers for the x and y positions.

4. Implement a public method `void move(int deltaX, int deltaY)` that updates the object's position by adding `deltaX` to `xPosition` and `deltaY` to `yPosition`.

5. Implement a public method `void displayInfo()` that prints the object's name and current position in the format: `"Object: [name] is at (x, y)"`.

---

Question 2: The Inventory Class

- Difficulty: Medium
- Marks: 10
- Estimated Time: 30 minutes

Task: Write a C++ class named `Inventory` that stores a list of items a character is carrying. The list of items will be stored in dynamically allocated memory.

Requirements:

1. The class should have two **private** member variables:
   - `items` (a pointer to a string, i.e., `string*`)
   - `capacity` (an integer)

<!-- page 3 -->

2. Implement a parameterized constructor that takes an integer size. It should:
   - Set the capacity.
   - Dynamically allocate an array of strings of the given size and assign it to the items pointer.

3. Implement a public method void addItem(int index, string itemName) that places the itemName at the specified index in the items array. You can assume the index is always valid.

4. Implement a public method void showInventory() that prints all the items in the array.

5. Implement a destructor (~Inventory()) that deallocates the memory used by the items array.

---

**Question 3: The GameCharacter Class**

- **Difficulty:** Medium-Hard
- **Marks:** 15
- **Estimated Time:** 35 minutes

**Task:** Write a C++ class named GameCharacter. A character needs a name and its own unique inventory. This class must be able to be copied correctly to create a "clone" of the character.

**Requirements:**

1. The class should have two private member variables:
   - characterName (a char* pointer)
   - health (an integer)

2. Implement a parameterized constructor that takes a string for the name and an integer for health. The constructor should:
   - Set the health.

<!-- page 4 -->

- Dynamically allocate memory for `characterName` and copy the input string into it.

3. Implement a destructor that deallocates the memory for `characterName`.

4. Implement a copy constructor (`GameCharacter(const GameCharacter& other)`). This must perform a deep copy:
   - Copy the `health` from the `other` object.
   - Allocate *new* memory for its own `characterName`.
   - Copy the string from the `other` object's `characterName` into its own newly allocated memory.

5. Implement a public method `void takeDamage(int amount)` which reduces the character's health.

6. In a comment below your class definition, explain why a deep copy is necessary for the `characterName` member.

---

**Question 4: The GameLevel Class**

- Difficulty: Hard
- Marks: 20
- Estimated Time: 35 minutes

**Task:** Write a C++ class named `GameLevel`. A game level contains multiple `GameObjects` (from Question 1). You will create these objects dynamically and manage them.

**Requirements:**

1. The class should have two private member variables:
   - `levelName` (a string)
   - `objects` (a pointer to a GameObject, i.e., `GameObject*`)

2. Implement a parameterized constructor that takes a string for the level name and an integer `numObjects`. It should:

<!-- page 5 -->

- Set the levelName.
- Dynamically allocate an array of GameObject objects of size numObjects and assign it to the objects pointer.

3. Implement a destructor (~GameLevel()) that deallocates the memory for the objects array.

4. Implement a public method void initializeObject(int index, string name, int x, int y) which sets the properties of the GameObject at the given index in the array.

5. Implement a public method void displayAllObjects() that loops through the objects array and calls the displayInfo() method for each object.

6. (For your own testing, not submission) In a main function, create a GameLevel with 3 objects, initialize them using the initializeObject method, and then call displayAllObjects(). Finally, ensure the GameLevel object is destroyed to test the destructor.
