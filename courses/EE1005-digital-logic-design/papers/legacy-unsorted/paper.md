# legacy-unsorted

Digital Logic Design (EE227)  
Sessional-II Question Paper Spring 2016, Time: 1hour  
Shoaib Muhammad Khan
Note: Attempt All Questions

1. Design a Ten bit subtractor using 4 bit parallel adder. (5 points)
2. Design a two bit inequality comparator. (5 points)
3. Design a full Adder using universal NAND and XOR Gate. (10 points)
4. Design a circuit for two digit BCD Addition. (10 points)
5. Design a Voting System for five voters and three options for selection using full adders, 4 bit parallel adder IC, 4 to 7 decoder, and 7 segment display. (20 points)

<!-- page 2 -->

3. A T flip-flop has one input T. If T=0, then the next state will be the same as the current state. If T=1, then the next state is the complement of the current state. (Points 2 * 5 = 10)

A. Obtain the characteristic table T flip-flop.

B. Obtain the excitation table of the T flip-flop.

4. A state diagram has 5 states and 4 input variables and one output. (Points 6*2 = 12)

A. If we are using binary codes, how many bits will be needed to represent the states.

B. How many states (or binary codes) will be unused.

C. When constructing the corresponding state table, how many don’t cares will be there.

D. When using the hot codes, how many bits will be needed.

E. When constructing the corresponding state table based on hot codes now, how many don’t cares will be there. When using the hot codes, how many bits will be needed.

F. When constructing the corresponding state table based on hot codes now, how many don’t cares will be there.

5. Consider the state diagram (Moore) below. (Points 3 * 5 = 15)


![State diagram with 4 states: 00/1, 01/0, 10/0, 11/0, with transitions labeled 0 or 1](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> 00/1
    00/1 --> 00/1: 1
    00/1 --> 01/0: 0
    01/0 --> 01/0: 0
    01/0 --> 11/0: 1
    11/0 --> 11/0: 1
    11/0 --> 10/0: 0
    10/0 --> 10/0: 0
    10/0 --> 00/1: 1
```

- States are labeled with binary state values and output (e.g., `00/1` means state 00 with output 1).
- Transitions are directed edges labeled with input (0 or 1).
- All states are reachable and form a fully connected cycle with self-loops.

</details>


A. Obtain the state table corresponding to the diagram.
Assume the variables A, B for present state/next state, X for input and Z for output.

B. Obtain the mealy state diagram from the circuit.

C. Obtain the state table corresponding to the JK Flip flops.
Hint: Use excitation table
