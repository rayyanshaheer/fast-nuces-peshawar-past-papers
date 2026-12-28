# 2026-spring

Date: 21st May 2026  
Course Instructor: Engr. Muhammad Umer Haroon  
Total Time (Hr): 3  
Total Marks: 55  
Total Questions: 5  

Don't write irrelevant answers as it will result in negative marks. Follow clause 7 mentioned on answer sheet. Do not write below this line, do rough work separately.

---

**CLO #2**

**Q1:** You are a good software engineer. You have been given a small, unidentified IoT wearable device that was recovered from a suspicious individual. The device has no branding, a single hidden button, a tiny LED, and a microphone. Based on forensic analysis and controlled experiments, you have deduced exactly how the device behaves. The device starts doing nothing. Pressing and holding the button for three seconds wakes it up. Once awake, it begins buffering audio but does not save anything. The LED blinks green slowly. From this state, a single button press makes it start saving audio to internal memory. The LED turns solid red while saving. While saving, if the user double-presses the button, the device stops saving, keeps the recording, and changes to a state where it holds saved files. The LED blinks red slowly in that state. If the memory fills up while saving, the device automatically deletes the oldest recording and continues saving without changing states. From the state where it holds saved files, three things can happen. A three-second hold deletes all files and makes the device go back to doing nothing. A single press makes it play back the most recent recording through a hidden speaker, after which it returns to the same state. When it comes within Bluetooth range of a paired phone, it automatically transfers all files to the phone. During transfer, the LED blinks blue rapidly. After transfer finishes, it deletes all local files and goes back to doing nothing. If Bluetooth disconnects during transfer, it stops transferring, keeps all files, and returns to the state where it holds saved files. From any state except the starting dead state, if the battery drops below five percent, the device immediately enters a low-power state where the LED is off and only the button works. A single press from there turns the device completely off. A double-press from there wakes it back to the buffering state, but only if the battery still has any charge left. Draw exactly one UML state machine diagram that includes all artifacts of state machine diagram. Do not add any behavior that is not explicitly stated here. [10 marks]

---

**CLO #2**

**Q2:** As software analyst working on a system for the Strait of Hormuz. This system needs to monitor ships passing through the strait, measure how many are there and how they are moving, predict if a traffic blockage is about to happen, and then broadcast warning messages to other ships in the area. The software will run continuously, analyzing sensor data every few minutes. The system works in several steps. First, it collects radar and AIS data to detect every ship in the strait, recording each ship's position, speed, direction, length, and type. It keeps a running total count of ships currently present. Next, it analyzes ship movements by comparing consecutive position readings. Any ship moving slower than 2 knots is marked as slow-moving. If at least three ships are found slow-moving within a 500-meter radius, the system marks that area as a potential congestion zone. Then comes the forecasting phase. The system checks whether that congestion zone will turn into a complete blockage within the next two hours. It looks at how many slow-moving ships are in the zone, how much navigable channel width remains, and how many new ships are approaching the zone from either end. If the remaining channel width drops below 150 meters and more than five incoming ships are expected per hour, the system predicts a blockage. Otherwise, it predicts no blockage and simply goes back to collecting data again.

Spring 2026  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**CLO 3: Apply fundamental software design, architecture, and coding principles to develop a structured software solution.**

---

**Q3:** Explain how layered architecture supports separation of concerns, maintainability, and parallel team work.  

[Marks: 05]

**Q4:** Based on your experience with the FLEX system, draw its architecture using the Repository Architecture Style and the Layered Architecture Style.  

[Marks: 05]

**Q5:** An e-commerce application uses MVC. When a customer clicks the “Add to Cart” button, the application processes the request, updates the cart, and displays the updated cart.  

[Marks: 05]  
Describe the sequence of interactions between the Controller, Model, and View.

---

Spring 2026  
Fall  
Department of Computer Science

<!-- page 3 -->

CL03 CP Lab  
Spring 2016  
Exam : Final Examination  
Date: 10/05/2016  
Time Limit: 2.5 Hours  

Instructor Name: Kaleem Nawaz Khan  

Attempt all the given Tasks. First Understand the problem and then go for solution.  
Note: Create a Folder with your Rollnumber. Copy all the .cpp files of your solutions to the folder and submit that folder.

---

**Task # 01**

Attempt the following Problem using Recursion. Zero credit will be for iterative solution.

A word is considered *elfish* if it contains the letters **e**, **l**, and **f** in it, in any order. For example, we would say that the following words are elfish: Whirled, fateful, unfruity, and waffles, because they each contain those letters.

- Write a function called `elfish()` that, given a word, tells us if that word is elfish or not.
- Write a more generalized function called `xish()` that, given two words, returns true if all the letters of the first word are contained in the second.

---

**Task # 02**

A file.txt contains a square matrix. Write a C++ program that first finds the number of columns & rows of the matrix, then create two dimensional array and fill that array with entries in the file.txt. Write a function that sort this two dimensional array. Perform each individual task in separate function.

**Example**

| File.txt (Initial) | File.txt (After Sorting) |
|--------------------|--------------------------|
| 7 0 2 9 1          | 0 0 0 1 1                |
| 6 5 3 2 1          | 1 2 2 2 2                |
| 0 0 2 1 3          | 3 3 3 5 6                |
| 7 6 7 3 2          | 7 7 7 8 9                |

---

**Task # 03**

Implement the array based list and 6 different operations of the list. Add a specific function that will return the kth largest element in the list. The function will take an integer argument i.e. k and will return the kth largest element in the list. You are not allowed to use any sorting algorithm. Let say we pass 5 to the function so the function will return 5th largest element of the list. Moreover since we have an array made list class so overload subscript operator for this class.

**Example:** 7 8 0 2 1 3 0 8 10 so the 5th largest element in the list is 7
