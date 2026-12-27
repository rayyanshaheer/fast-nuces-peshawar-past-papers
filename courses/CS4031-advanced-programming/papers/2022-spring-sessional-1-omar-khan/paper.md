# sessional-1

National University of Computer & Emerging Sciences

# Advanced Programming
## Mid-Term I

Time Allowed (1 hour), Instructor: Dr. Omar Khan  
Total Marks: 50, Marks Weightage: 15%

---

1) (3 marks, 3 minutes) What is the advantage of a 2-byte char in Java?

2) (4 marks, 3 minutes) What is the difference between "extends" and "implements" when defining your class?

3) (3 marks, 3 minutes) What is an interface class? An interface class XYZ contains a method enterThis(). If you "implement" it in your class ABC and the compiler gives you the following error, how would you solve it?  
   `ABC is not abstract and does not override abstract method enterThis() in XYZ.`

4) (10 marks, 10 minutes) Consider the matrix given below. For each cell in the matrix with a value of "1", compute the average value of its neighbouring cells using a Java program.

```
4 3 6 8 2
4 1 1 1 2
5 1 1 1 2
6 8 2 3 2
```

5) (10 marks, 10 minutes) Draw the shapes of a Diamond and a star as given in the picture below using the Graphics2D API. The co-ordinates in the picture are a guide to help you write your code so you don't need to plot them. The horizontal distance between points a and a', b and b', c and c', d and d' is 250 in all cases.


![Diamond and star diagram with labeled points a(100,100), a'(350,100), b(200,200), b'(300,200), c(300,300), c'(350,300), d(200,200), d'(300,200), and e(250,300)](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    a[100,100] --- b[200,200]
    b --- c[300,300]
    c --- d[200,200]
    d --- a
    a' [350,100] --- e[250,300]
    e --- b' [300,200]
    b' --- c' [350,300]
    c' --- e
    e --- d' [300,200]
    d' --- a'
```

- The left figure is a diamond with vertices labeled a(100,100), b(200,200), c(300,300), and d(200,200) — note that point d coincides with point b in coordinates, suggesting a possible typo or mislabeling in the diagram.
- The right figure is a star-like shape with vertices a'(350,100), b'(300,200), c'(350,300), d'(300,200), and center point e(250,300). The horizontal distance between each original point and its prime (e.g., a to a') is 250, as stated in the text.
- The diagram includes a textual note: "The horizontal distance between points a and a', b and b', c and c', d and d' is 250 in all cases."

</details>


6) (10 marks, 10 minutes) Write a program that places a menu bar in a JFrame. Create a menu called "Insert", and inside the menu create a menu item called "Button". Also create a new menu item called "Text". When the user clicks on Insert>Button, a JButton should be displayed on screen. When the user clicks on Insert>Text, a JTextField should be displayed on screen.

7) (10 marks, 10 minutes) Write a Layout in Java that can display the following GUI interface:


![GUI layout with 5 components: Hello, Hello2, Hello3, Hello4 in a 2x2 grid, and hello5 centered below](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    subgraph Grid [2x2 Grid]
        A[Hello] --> B[Hello2]
        C[Hello3] --> D[Hello4]
    end
    E[hello5] -->|Centered below grid| Grid
```

- The 2x2 grid contains four labeled buttons: Hello, Hello2, Hello3, Hello4.
- The label "hello5" is positioned centrally below the grid.
- All components are arranged in a GUI layout as shown in the image.

</details>


---

**Key**

| java.awt.geom.GeneralPath; java.awt.Graphics2D; java.awt.geom.QuadCurve2D; javax.swing.JMenu; javax.swing.JButton; java.awt.GridLayout; |
| --- |
| java.awt.BorderLayout; javax.swing.JMenuBar; java.awt.event.ActionListener; javax.swing.JTextField; java.awt.event.ActionEvent; javax.swing.JMenuItem; |

| addActionListener(Object); lineTo(int,int); quadTo(int,int,int,int); curveTo(int,int,int,int,int); String compareTo(String); BorderLayout(int,int); add(Object); |
| --- |
| String getActionCommand(); setColor(Color); draw(GeneralPath); moveTo(int,int); setMenuBar(JMenuBar); GridLayout(int,int,int); setLayout(LayoutManager); |

---

// End of Paper //

<!-- page 2 -->

Student Name/Roll Number :

National University of Computer and Emerging Sciences  
**CS4043 Advanced Programming**  
Spring 2022 Sessional I  

Time Allowed: 1 Hour  
Instructor: Dr. Omar Usman Khan  

---

**Q1** In the case of dynamic memory allocations, give examples (via diagrams) of memory leaks that are definitely lost, indirectly lost, possibly lost, and still reachable.  
(4)

**Q2** Explain what is happening in the following compilation?  
```bash
g++ -p -g -O2 -std=c++99 -Wall -D Omar main.cpp sub.o -o hello
```  
(4)

**Q3** Draw the complete build pipeline for C/C++ programs.  
(2)

**Q4** How can the preprocessor be used to prevent multiple library inclusion instances? Show its working with the help of an example.  
(3)

**Q5** What are the advantages and disadvantages of static and dynamic linking?  
(2)

**Q6** Consider the code below. Provide commands for compiling and running it such that `get15.cpp` is used as a static library, and `get20.cpp` is used as a dynamic library.  
(4)

```cpp
// File: get15.cpp
int get15() {
    return 15;
}

// File: get20.cpp
int get20() {
    return 20;
}

// File: main.cpp
int main() {
    return (get15() + get20());
}
```

---

Expected Attempt Time: 54 minutes  
Total Paper Marks: 19  
Paper Weightage: 15%
