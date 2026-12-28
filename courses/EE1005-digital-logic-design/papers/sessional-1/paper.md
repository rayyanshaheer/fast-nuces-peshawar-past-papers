# sessional-1

Section 3: Draw the truth table for the following logical Gates.  
(Marks: 1+1+1+2)

1)  

![AND gate with inputs A and B, output X](assets/fig_p01_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

- Gate: AND
- Inputs: A, B
- Output: X
- Wiring: A and B connect to the left side of the AND gate; X connects to the right side.

```markdown
AND gate with inputs A and B, output X
```

</details>


2)  

![OR gate with inputs A and B, output X](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A --> OR
    B --> OR
    OR --> X
```

- The diagram shows a 2-input OR gate with inputs labeled A and B, and output labeled X.
- The gate symbol is a curved shape with two input lines entering from the left and one output line exiting to the right.
- Input lines are labeled A (top) and B (bottom); output line is labeled X.

</details>


3)  


4)  

![Complex logic circuit with inputs A and B, consisting of an OR gate, an AND gate, a NOT gate, and a final OR gate with a small circle at its output, producing output X](assets/fig_p01_04.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[A] --> OR1
    B[B] --> OR1
    A[A] --> AND1
    B[B] --> AND1
    OR1 --> NOT1
    AND1 --> OR2
    NOT1 --> OR2
    OR2 --> X[X]
```

- OR1: OR gate with inputs A and B
- AND1: AND gate with inputs A and B
- NOT1: NOT gate (inverter) with input from OR1
- OR2: OR gate with inputs from NOT1 and AND1
- X: Final output of OR2

Note: The small circle at the output of the final OR gate in the diagram is likely a misrepresentation or artifact; in standard logic symbols, a circle denotes inversion (NOT), but here it appears to be a non-functional mark. The circuit is interpreted as a standard OR gate producing output X.

</details>


Page 2

<!-- page 2 -->

Digital Logic Design (EE227)

Sessional-1 Question Paper Fall 2015, Time: 1 hour

Shoaib Muhammad Khan

Note: Attempt All Questions

---

1. If we have 1 KB of RAM and 64 bit data bus then what will be the width of address bus? (5 points)

2. Differentiate between analog and digital quantities with the help of example. (5 points)

3. Draw the timing diagram for the following data: (5 points)  

   a. 10001001  

   b. 10011001  

   c. 10101011

4. Convert the decimal number 3.248 * 10^4 to a single precision floating point binary number. (8 points)

5. Divide -120 by 30 in signed binary number system. (5 points)

6. Add the BCD of 999 with BCD of 777. (5 points)

7. An odd parity system receives the following code groups: 10110, 11010, 110011, 110101110100, and 1100010101010. Determine which groups, if any, are in error. (6 points)
