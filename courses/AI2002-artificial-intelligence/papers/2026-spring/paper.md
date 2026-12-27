# 2026-spring

National University of Computer and Emerging Sciences  
Peshawar Campus  

b. Execute a standard, Depth-First Backtracking Search to find the first valid deployment assignment. You must assign variables strictly in numerical order: M1, M2, M3, M4, M5 and must attempt to assign values strictly in alphabetical order: E, N, S. Trace your search: Draw the search tree or write out the step-by-step variable assignments. Clearly indicate where a constraint violation occurs, which specific constraint was violated. Continue the search until the first complete valid assignment is found. [9]  

Q7: An autonomous expert system analyzes network telemetry to decide whether to trigger Isolate Subnet [Z]. Rules are evaluated in strict order (R1 to R9). During conflict resolution, all matching rules in a pass fire before the next pass begins. Consider the following table of symbols and their meaning, among these the following is the set of known facts: { A, B, C, D, E, F }.  

| Symbol | Meaning                  | Symbol | Meaning                  |
|--------|--------------------------|--------|--------------------------|
| A      | Signature Match Found    | H      | Malware Detected         |
| B      | Executable Downloaded    | I      | Lateral Movement Detected|
| C      | High Network Traffic     | J      | Compromised Credentials  |
| D      | Admin Privileges Escalated| K     | Defense Evasion Tactics  |
| E      | Critical DB Accessed     | L      | Ransomware Note Found    |
| F      | Antivirus Disabled       | M      | Severe Breach Confirmed  |
| G      | Unauthorized Encryption  | Z      | Isolate Subnet (GOAL)    |

The rules are given as:  

| Rule | Logic                  | Rule | Logic                  |
|------|------------------------|------|------------------------|
| R1   | IF L THEN Z            | R6   | IF I AND D THEN K      |
| R2   | IF M AND E THEN Z      | R7   | IF D THEN J            |
| R3   | IF G THEN L            | R8   | IF H AND C THEN I      |
| R4   | IF K AND F THEN M      | R9   | IF A AND B THEN H      |
| R5   | IF I AND J THEN M      | -    | -                      |

a. Apply forward chaining. Trace the algorithm pass by pass. For each pass, state: which rules fired and what new facts were added to the knowledge base. Stop as soon as Z is derived. [7]  

b. Apply backward chaining. Map the full sequence of sub-goals generated during the proof attempt. Describe the system's behavior when evaluating Rule R1. Trace this branch until a proof failure occurs, identifying the exact point of backtracking.  

1. Trace the R1 branch, identify exactly where and why it fails, and explain how the system backtracks.  
2. Continue the backward chaining trace through R2, showing how each sub-goal is broken down step by step until every required fact is confirmed in the knowledge base. [8]  

CLO 5: Program AI applications by implementing the concepts learnt in the course.  

Q8: Consider that you are asked to build a neural network to classify grayscale images of clothing items into 10 categories (e.g., T-shirt, trousers, shoes, etc.), i.e., it is a multiclass classification problem. Each image is 28 x 28 pixels, resulting in a 784-dimensional input vector. Suppose you create a 2-hidden layer neural network for this task. Let Hidden Layer 1 has 128 neurons and Hidden Layer 2 has 64 neurons.  

a. Assuming a fully connected network with biases included for every neuron, calculate the total number of trainable parameters (weights + biases) in this network. Show step by step calculation for each layer. [5]  

Spring 2026  
Department of Computer Science
