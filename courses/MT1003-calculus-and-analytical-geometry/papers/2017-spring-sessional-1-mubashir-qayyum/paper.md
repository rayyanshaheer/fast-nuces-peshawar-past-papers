# 2017-spring-sessional-1

# National University
of Computer & Emerging Sciences Peshawar Campus

**Name:** _________________________  
**Program:** BS (CS)  
**Semester:** Spring – 2017  
**Time Allowed:** 1:00 hour  
**Course:** Calculus - I  

**Examination:** Sessional - I  
**Total Marks:** 20, Weightage: 15%  
**Date:** 21st February; 2017  
**Instructor:** Mubashir Qayyum  

---

**NOTE:** Attempt all questions.

---

## Q1. (A)  
Starting with the graph of $ y = e^x $, write the equation of the graph that results from  

(a) shifting 2 units downward  

(b) shifting 2 units to the right  

(c) reflecting about the x-axis  

(d) reflecting about the y-axis  

(e) reflecting about the x-axis and then about the y-axis  

**(B)**  
Use the given graph of $ f $ and $ g $ to evaluate each of the following expressions.  

(a) $ f(g(2)) $  

(b) $ g(f(2)) $  

(c) $ g \circ g(-2) $  


![Graph of two functions f and g on a grid with x and y axes labeled, showing a parabola-like curve for f and a V-shaped curve for g, intersecting at various points](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```markdown
- Grid: 10x10 grid with x-axis and y-axis labeled, origin at (0,0), grid lines every 1 unit.
- Function f (parabola-like curve): 
  - Starts at top-left, curves downward to a minimum around x=-2, y=1.
  - Then curves upward, passing through (0,3), (2,5), and (4,5), then curves downward again.
  - Ends at top-right, around (6,3).
- Function g (V-shaped curve):
  - Starts at top-left, decreases to a minimum at (2,-3), then increases.
  - Passes through (0,0), (2,-3), (4,0), and (6,3).
- Intersection points: 
  - At (0,0), (2,5) is not an intersection (f is at 5, g is at -3), so likely intersections at (0,0), (4,0), and possibly (6,3).
  - At x=0: f(0)=3, g(0)=0 → not intersection.
  - At x=4: f(4)=5, g(4)=0 → not intersection.
  - At x=6: f(6)≈3, g(6)=3 → intersection at (6,3).
  - At x=2: f(2)=5, g(2)=-3 → not intersection.
  - Re-examining: f appears to pass through (0,3), (1,4), (2,5), (3,5), (4,4), (5,3), (6,2) — so it's a downward-opening parabola with vertex at (2,5).
  - g: V-shape with vertex at (2,-3), passing through (0,0), (4,0), (6,3).
  - So intersections: 
    - At (0,0): f(0)=3 ≠ 0 → not intersection.
    - At (4,0): f(4)=4 ≠ 0 → not intersection.
    - At (6,3): f(6)=2 ≠ 3 → not intersection.
    - But visually, f and g intersect near (1,4) and (5,3)? Not clear.
  - Actually, from the graph, f and g intersect at approximately:
    - (0,3) — but g(0)=0, so no.
    - Let's read coordinates carefully:
      - f: (0,3), (1,4), (2,5), (3,5), (4,4), (5,3), (6,2)
      - g: (0,0), (1,-2), (2,-3), (3,-2), (4,0), (5,2), (6,3)
    - So intersections: 
      - At x=0: f=3, g=0 → no
      - x=1: f=4, g=-2 → no
      - x=2: f=5, g=-3 → no
      - x=3: f=5, g=-2 → no
      - x=4: f=4, g=0 → no
      - x=5: f=3, g=2 → no
      - x=6: f=2, g=3 → no
    - No exact intersections on grid points. But visually, they intersect near x=0.5 and x=5.5? Not clear.
    - The graph shows them crossing near (0,0) and (6,3), but values don't match.
    - Perhaps the graph is approximate. For the purpose of this problem, we focus on the question: (b) g(f(2))

- Key point for (b) g(f(2)):
  - f(2) = 5 (from graph: at x=2, f is at y=5)
  - g(5) = 2 (from graph: at x=5, g is at y=2)
  - So g(f(2)) = g(5) = 2

- Therefore, the graph provides:
  - f(2) = 5
  - g(5) = 2
  - Hence, g(f(2)) = 2
```

**Key Coordinates from Graph:**
- f(x): (0,3), (1,4), (2,5), (3,5), (4,4), (5,3), (6,2)
- g(x): (0,0), (1,-2), (2,-3), (3,-2), (4,0), (5,2), (6,3)

**Answer for (b) g(f(2)):**
- f(2) = 5
- g(5) = 2
- So, g(f(2)) = 2

</details>


**(C)**  
Find the functions $ f $, $ g $ and $ h $ such that $ f \circ g \circ h = H(x) $  
$ H(x) = \sqrt[3]{\sqrt{x} - 1} $

---

## Q2. (A)  
For the function $ f(t) $ graphed here, find the following limits or explain why they do not exist.  

a. $ \lim_{t \to -2} f(t) $  

b. $ \lim_{t \to -1} f(t) $  

c. $ \lim_{t \to 0} f(t) $  


![Graph of a piecewise function f(t) with a V-shape from t=-3 to t=-1, a horizontal line at y=-1 from t=-1 to t=0 (open circle at t=0), and a horizontal line at y=1 for t>0 (open circle at t=0). The graph has open circles at t=-2, t=-1, and t=0, and a filled circle at t=-1, y=-1. Axes labeled s = f(t) and t.](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    subgraph "Piecewise Function f(t)"
        A[t=-3] --> B[t=-2]
        B --> C[t=-1]
        C --> D[t=0]
        D --> E[t=1]
    end

    style A fill:#fff,stroke:#000,stroke-width:1px
    style B fill:#fff,stroke:#000,stroke-width:1px
    style C fill:#fff,stroke:#000,stroke-width:1px
    style D fill:#fff,stroke:#000,stroke-width:1px
    style E fill:#fff,stroke:#000,stroke-width:1px

    linkStyle default stroke:#000,stroke-width:1px

    note right of A: V-shape from t=-3 to t=-1, open circle at t=-2
    note right of C: Horizontal line at y=-1 from t=-1 to t=0, open circle at t=0, filled circle at t=-1, y=-1
    note right of D: Horizontal line at y=1 for t>0, open circle at t=0
```

- The graph has open circles at t=-2, t=-1, and t=0, indicating discontinuities or endpoints.
- A filled circle at (t=-1, s=-1) indicates the function value at t=-1 is -1.
- The vertical axis is labeled `s = f(t)`, horizontal axis is `t`.
- The function is piecewise: V-shaped from t=-3 to t=-1, then constant at s=-1 from t=-1 to t=0 (excluding t=0), and constant at s=1 for t>0.

</details>


**Hint:** Use concept of left and right hand limit to find the required limits.

---

Calculus - I
