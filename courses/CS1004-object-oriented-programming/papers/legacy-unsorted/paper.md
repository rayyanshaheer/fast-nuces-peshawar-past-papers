# legacy-unsorted

Q4. a. Elaborate polymorphism with the help of proper example. [5]  

b. What will be printed on the output screen if we execute this code. [5]  

```cpp
void showdata1(int i) {
    int counter = 1;
    cout<<"\n counter in showdata1()is "<<counter;
    counter++;
}

void showdata2() {
    static int counter = 1;
    cout<<"\n counter in showdata2()is "<<counter;
    counter++;
}

void main() {
    showdata1();
    showdata1();
    showdata1();
    cout<<"\n ------------ \n ";
    showdata2();
    showdata2();
    showdata2();
    showdata2();
    getch();
}
```

Q5. a. Write a program to make an abstract class, which can store the distance in Kilometer and Meters [5]  
with the following functions in it.  

a. To read the distance at run time and to show it.  

b. Mutator and Accessor functions to change and return both the data members.  
Write the full code to utilize this class functionality.  

b. Explain function overloading with the help of proper example. [5]  

Computer Programming  
Page 2 of

<!-- page 2 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Name:** _________________________  
**Program:** CS  
**Semester:** Spring – 2018  
**Time Allowed:** 2.5 hrs.  
**Course:** Computer Programming Lab (CL103)  

**Examination:** Lab Exam  
**Total Marks:** 40  
**Date:** 5th May, 2018  
**Lab Instructor:** Muhammad Yousaf  

---

## Q 1.
Write a recursive function `sortString` having one parameter of string type that will sort all the alphabets in ascending order and return the updated string.

## Q 2.
Create an **abstract class** `list` with two private members, a pointer to double (`ptr`), size of integer type, `initialize` and `print` function as pure virtual. Create default, parameterized constructors and destructor. Make a derived class `newList` inherited from `list` with following five overloaded member operators:

```
+, !=, ++ (post-inc), >>, <<
```

Create an object of `newList` class in main program and call all of the above functions.

## Q 3.
A point on three dimensional space has three values i.e. x,y,z etc. Create a class `point1` with private members as `x1, y1, z1` of int type and another class `point2` with private members as `x2, y2, z2` of int type. Make the following common friend functions of both classes:

- `int euclid_distance(point1 obj1, point2 obj2);`
- We can constitute another point by multiplying the corresponding `x1, y1, z1` with `x2, y2, z2`. Overload multiply (`*`) operator as non-member function having two parameters of `point1`, `point2` classes that will return the resultant point.

## Q 4.
Implement the following relationships using inheritance & composition. Must create constructors, destructors and print functions of each base and derived classes. `Item` is an abstract class with `play()` as pure virtual function. Create an object `player` class in main function and call the `play` function.

- Show the concept of polymorphism using pointers of base and derived classes?
- Think if there is diamond problem or not in above diagram, if yes then resolve it.


![UML class diagram showing inheritance hierarchy: Item (abstract) with subclasses CD, DVD, Game; DVD and Game further inherit to Player and VideoGame, BoardGame respectively; Player has composition with DVD; Player has a play() method; attributes like title, playingTime, sport, comment, artist, numberOfTracks, director, numberOfPlayers, platform, price are shown](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    Item[Item] --> CD[CD]
    Item --> DVD[DVD]
    Item --> Game[Game]
    DVD --> Player[Player]
    Game --> VideoGame[VideoGame]
    Game --> BoardGame[BoardGame]
    Player -->|composition| DVD
    Player -->|play()| Player
    DVD -->|director| DVD
    Game -->|numberOfPlayers| Game
    VideoGame -->|platform| VideoGame
    BoardGame --> BoardGame

    style Item fill:#f9f9f9,stroke:#333,stroke-width:1px
    style CD fill:#f9f9f9,stroke:#333,stroke-width:1px
    style DVD fill:#f9f9f9,stroke:#333,stroke-width:1px
    style Game fill:#f9f9f9,stroke:#333,stroke-width:1px
    style Player fill:#f9f9f9,stroke:#333,stroke-width:1px
    style VideoGame fill:#f9f9f9,stroke:#333,stroke-width:1px
    style BoardGame fill:#f9f9f9,stroke:#333,stroke-width:1px
```

- The diagram shows an inheritance hierarchy where `Item` is the base class, with `CD`, `DVD`, and `Game` as direct subclasses.
- `DVD` and `Game` further subclass to `Player`, `VideoGame`, and `BoardGame` respectively.
- `Player` has a composition relationship with `DVD` and includes a `play()` method.
- Attributes such as `title`, `playingTime`, `sport`, `comment`, `artist`, `numberOfTracks`, `director`, `numberOfPlayers`, `platform`, and `price` are implied in the original description but not visually present in the cropped image.
- The diagram includes a note: "* methods not shown".

</details>


---

Computer Programming

<!-- page 3 -->

Q 5. Create a class `matrix` with following members, a double pointer (`**ptr`) of integer type, `row` & `col` as integer variables. Create default constructor to declare 2D dynamic array, constructor with parameters and destructor to destroy the dynamic array. Implement the following functions;

- Initialize function to input values from file.
- Print function using recursion. Zero credit for using any loop!
- Multiply function to calculate matrix multiplication of two objects of `matrix` type.
- Symmetric function to tell whether a matrix is symmetric or not.
- Rotate function to copy each row values into corresponding column.

First line of input file contains the size of 2D array following values of it. `3 2` is the size of first matrix and `2 3` is the size of 2nd matrix following its values.

**Input.txt**
```
3 2
1 4
2 5
3 6
2 3
7 8 9
10 11 12
```

**Output.txt**
```
47 52 57
64 71 78
81 90 99
```
