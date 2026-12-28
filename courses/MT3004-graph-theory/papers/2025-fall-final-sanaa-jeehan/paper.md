# 2025-fall-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Graph Theory (MT3001)  
**Final Exam**  

Date: December 18th, 2025  
Course Instructor: Sanaa Jeehan  
Total Time (Hrs): 3  
Total Marks: 100  
Total Questions: 8  

---



Attempt all the questions.  

---

## CLO #1: Introduce the fundamental concepts of Graph Theory.

### 1. Give brief answers to the following questions:

a. A graph has a large number of vertices but relatively few edges. Which matrix representation — adjacency or incidence — would be more efficient? Justify your answer.

b. In a connected graph, all vertices have the same eccentricity. What can you infer about the structure of such a graph? Explain your reasoning.

c. Can a graph be both regular and bipartite? Explain your answer with appropriate reasoning or examples.

d. Explain why a regular graph $3_5$ does exist but $5_3$ doesn’t.

[Time: 20 Min, Marks: 4 + 4 + 4 + 4]

---

### 2. Construct graphs for the following situations:

a. A city having 5 intersections and 7 two-way roads connecting them. Is it possible for this graph to be a tree? Justify your answer.

b. A 3-regular graph with 8 vertices. Verify that your construction satisfies the regularity condition.

c. A connected graph in which all vertices have the same eccentricity. State the eccentricity value.

[Time: 20 Min, Marks: 3 + 3 + 3]

---

## CLO #2: Understand and prove central theorems about trees, matching, connectivity, colouring and planar graphs.

### 3. Answer the following questions:

a. There once was a king who had five sons. In his will, he stated that on his death his kingdom should be divided into five regions for his sons so that each region should

Department of Computer Science  
Fall 2025

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

have a common boundary with the other four. Comment on the possibility of this wish.

✓ Given a graph (or a tree (with no designated root)), briefly describe how a root can be chosen so that the tree has maximum height. Similarly, describe how a root can be chosen so that the tree has minimum height. (Note that path length is described as the number of edges that need to be traversed between two vertices.)  
[Time: 20 Min, Marks: 4 + 4]

4. An engineer is designing the circuitry for a computer, such that 'n' number of terminals (Tn) should essentially always be at the same voltage. To do this, wires need to be soldered between any pair of terminals. The idea would be to make enough wire connections so that there exists only one path from any terminal to any other.

a. How many wires would be required for this soldering process?

b. If the cost of connecting two terminals is the wire length, what would be the minimal cost of wiring for the entire computer? The length of one side of a square is shown as 1, i.e. the length of a wire from T5 to T6 will be 1 unit. Wiring can be diagonal also, and for that, you can use the relation for a triangle, $a^2 + b^2 = c^2$, where 'a' and 'b' are the sides of the square.


![Grid diagram with terminals T11 to T19 at integer coordinates, labeled with numbers 11, 12, 13, 14, 15, 16, 17, 18, 19, and axes labeled 0 to 5](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    T11[11] --> T12[12]
    T12 --> T14[14]
    T13[13] --> T15[15]
    T15 --> T16[16]
    T16 --> T14
    T17[17] --> T15
    T18[18] --> T19[19]
    T19 --> T16
```

- Nodes T11 to T19 are positioned on a 5x5 grid with integer coordinates (x, y) as follows:
  - T11: (1,5)
  - T12: (3,5)
  - T13: (0,4)
  - T14: (5,4)
  - T15: (2,3)
  - T16: (3,3)
  - T17: (0,2)
  - T18: (4,1)
  - T19: (3,0)
- Edges connect terminals as shown in the diagram, forming a network of connections.
- The grid axes are labeled 0 to 5 along both x and y directions.

</details>


[Time: 25 Min, Marks: 12]

5. Answer the following:

a. Given a connected graph with four vertices, all of them having odd degrees, describe and justify the minimum number of edges that must be added to make the graph Eulerian.

b. A municipal corporation is planning a street inspection route in a small neighborhood. The neighborhood consists of six intersections connected by streets as follows:

- Intersection A is connected to B, C, and D  
- Intersection B is connected to A, C, and E  
- Intersection C is connected to A, B, D, and F  
- Intersection D is connected to A, C, and E  
- Intersection E is connected to B, D, and F  
- Intersection F is connected to C and E  

Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

All streets are two-way, and the inspection vehicle wants to traverse each street exactly once.  

i. Model the given situation as a graph by clearly identifying the vertices and edges, and draw the graph.  
ii. Determine whether the graph has:  
    a. an Euler circuit  
    b. an Euler path  
Justify your answer using the degrees of vertices and connectivity of the graph.  

[Time: 20 Min, Marks: 5 + (5 + 5)]  

6. A transportation network is modeled as a graph where vertices represent locations and edges represent roads. A planner proposes two different requirements for routing:  
    Route A: A vehicle must travel through every road exactly once and may or may not return to the starting point.  
    Route B: A vehicle must visit every location exactly once and must return to the starting point.  

Answer the following:  

a. Identify which route corresponds to an Eulerian problem and which corresponds to a Hamiltonian problem. Explain your reasoning.  

b. Explain why Route A can be determined using vertex degree conditions, while no such simple condition exists for Route B.  

c. Give one reason why solving Route B is generally considered more difficult than solving Route A.  

[Time: 20 Min, Marks: 4 + 6 + 5]  

7. An evacuation map of a large building must ensure that all rooms are reachable, but no unnecessary corridors are included to avoid confusion. Identify the graph structure that best models this requirement. Explain why this structure satisfies both reachability and minimality.  

[Time: 15 Min, Marks: 10]  

8. A system administrator must schedule seven processes so that no two processes using a common resource are executed simultaneously. The following conflicts are observed:  
    • Process A conflicts with B, C, D  
    • Process B conflicts with A, C, E  
    • Process C conflicts with A, B, D, F  

Department of Computer Science

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

- Process $D$ conflicts with $A, C, G$  
- Process $E$ conflicts with $B, F$  
- Process $F$ conflicts with $C, E, G$  
- Process $G$ conflicts with $D, F$  

Represent this situation using a graph and find the minimum number of time slots needed.  
Explain your reasoning.  

[Time: 20 Min, Marks: 10]  

Department of Computer Science
