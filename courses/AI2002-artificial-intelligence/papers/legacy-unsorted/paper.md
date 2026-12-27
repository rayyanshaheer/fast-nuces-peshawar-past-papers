# legacy-unsorted

**Question # 05:**

[Marks: 4 + 6 + (part C: 4+4+6)]

---

**A.** In sigmoid function $\delta(x)$ the term $e^{-x}$ is sometimes replaced by $e^{-kx}$. What does $k$ represent?

**B.** Backpropagation algorithm for feed forward networks is subject to fall into local minima in the error surface. Describe at least 3 ways to avoid it?

**C.** Consider the artificial neural network in the following diagram. Also, assume that each perceptron $p$ has two functions namely, $\text{net}_p$, which is the linear sum of all inputs & weights, and output $O_p$ which is equal to a sigmoid i.e. $\delta(\text{net}_p)$, used as activation function. Write simplified expressions to:

i. Calculate weight update ($\Delta$) for $W_{\alpha A}$.

ii. Calculate weight update ($\Delta$) for $W_{C\beta}$.

iii. Calculate weight update ($\Delta$) for $W_{\Omega B}$. Let the error terms of each perceptron at the output layer be $\delta_\alpha$ and $\delta_\beta$ respectively.


![Artificial neural network diagram with inputs $\Omega$, $\lambda$, hidden layer nodes A, B, C, and outputs $\alpha$, $\beta$, with labeled weights $W_{\Omega A}, W_{\Omega B}, W_{\Omega C}, W_{\lambda A}, W_{\lambda B}, W_{\lambda C}, W_{A\alpha}, W_{A\beta}, W_{B\alpha}, W_{B\beta}, W_{C\alpha}, W_{C\beta}$](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    subgraph Inputs
        Omega[Ω]
        Lambda[λ]
    end

    subgraph Hidden layer
        A[A]
        B[B]
        C[C]
    end

    subgraph Outputs
        Alpha[α]
        Beta[β]
    end

    Omega -->|W_ΩA| A
    Omega -->|W_ΩB| B
    Omega -->|W_ΩC| C
    Lambda -->|W_λA| A
    Lambda -->|W_λB| B
    Lambda -->|W_λC| C
    A -->|W_Aα| Alpha
    A -->|W_Aβ| Beta
    B -->|W_Bα| Alpha
    B -->|W_Bβ| Beta
    C -->|W_Cα| Alpha
    C -->|W_Cβ| Beta

    Alpha -->|Eα| 
    Beta -->|Eβ| 
```

- The diagram represents a fully connected feedforward neural network with 2 input nodes, 3 hidden nodes, and 2 output nodes.
- All connections between layers are labeled with their respective weight symbols (e.g., W_ΩA, W_Aα).
- Output nodes α and β have outgoing arrows labeled Eα and Eβ, indicating output signals or error terms.

</details>


---

—— Good Luck! ——

Artificial Intelligence

<!-- page 2 -->

# Question # 04:

[ Marks: (1-5)x1, (6-10)x3=20 ]

Give short answers of the following:

1. The Greedy best first search algorithm has asymptotically ________ Space complexity and ________ Time complexity.

2. __________ algorithm combines hill climbing with random walk to achieve completeness and efficiency.

3. The local beam search algorithm suffers lack of diversity among initial k states. A variation called __________ helps alleviate it.

4. Instead of picking a best move, simulated annealing algorithm picks a move at random. (True or False)

5. The A* search is both complete and optimal. (True or False)

6. Given two admissible heuristics h1 and h2. Which one will you prefer for your search algorithm and why?

7. How many unique pairs of 10 items can be made?

8. Explain effective branching factor? Why we use it?

9. In short words, state the problem with RBFS search?

10. In simulated annealing, what is the effect of temperature and worst move ($\Delta E$) on the acceptance probability of locally bad move?

---

Artificial Intelligence  
Scanned by CamScanner
