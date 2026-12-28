# final

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Name:** _________________________  
**Program:** BS (CS)  
**Semester:** Spring – 2021  
**Time Allowed:** 3: 00 hour  
**Course:** Parallel & Distributed Computing  
**Examination:** Final  
**Total Marks:** 80 Weightage: 50  
**Date:** June __, 2021  
**Instructor:** Muhammad Amin  

---

**NOTE:** Attempt all questions. *All questions carry equal marks*

---

## Question 1. Lamport Logical clock: Consider the following event diagram where messages are exchanged among a set of three processes.


![Event diagram with three horizontal timelines labeled a, c, e; events labeled a, b, c, d, e, f, g, h, i, k with timestamps and max calculations shown](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    a1["a\n1"] --> b2["b\n2"]
    b2 --> c3["c\nmax(0,2)+1=3"]
    c3 --> d4["d\n4"]
    d4 --> f5["f\nmax(3,4)+1=5"]
    d4 --> g3["g\n3"]
    g3 --> f5
    e1["e\n1"] --> i2["i\n2"]
    i2 --> g3
    i2 --> k5["k\nmax(2,4)+1=5"]
    k5 --> h4["h\nmax(2,3)+1=4"]
    h4 --> f5
```

- Three horizontal timelines represent three processes.
- Events are labeled with letters and timestamps (e.g., `a` at time 1, `b` at time 2).
- Arrows indicate message or event causality between processes.
- Timestamps are computed using `max(previous_timestamp, received_timestamp) + 1` for events receiving messages.

</details>


1. Verify the labels of all events with Lamport scalar clocks. Assume that the clocks are all set to zero at the beginning.
2. Name 2 causally connected events correctly identified by Lamport scalar clocks.
3. Can we prove that b and i to be concurrent with Lamport’s scalar clock? a. Yes b. No Explain?

---

## Question 2. Contention occurs when both the Instruction Prefetcher and the Execution Unit simultaneously require access to the cache. In that case, the Prefetcher is stalled while the Execution Unit’s data access takes place. Suggest a logical solution to avoid this problem.

---

## Question 3. Define and explain the following concepts with appropriate examples:

a) Instruction Level Parallelism and Machine Parallelism  
b) Register Renaming Technique

---

## Question 4. Given the diagram of Instruction execution below. Elaborate what steps are taken in execute and interrupt steps.


![Flowchart showing START → Fetch Next Instruction → Execute Instruction → HALT, with branches to Interrupt Cycle (Check for Interrupt; Process Interrupt) and back to Fetch Cycle, with Interrupts Disabled during Execute and Enabled after Execute](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[START] --> B[Fetch Next Instruction]
    B --> C[Execute Instruction]
    C --> D[HALT]
    C -->|Interrupts Enabled| E[Check for Interrupt; Process Interrupt]
    E --> B
    C -->|Interrupts Disabled| B
```

- The flowchart depicts a CPU instruction cycle with three main phases: Fetch, Execute, and Interrupt.
- After executing an instruction, interrupts are enabled, allowing a transition to the Interrupt Cycle if needed.
- If no interrupt is pending, the cycle loops back to Fetch Next Instruction.
- The "Interrupts Disabled" label indicates that interrupts are masked during the Execute phase, preventing interruption mid-instruction.

</details>


---

Paper Name: Parallel & Distributed Computing

<!-- page 2 -->

**Paper Name: Parallel & Distributed Computing**

---

**Question 5.** Assume the use of a four-stage pipeline: fetch, decode/issue, execute, write back. Assume that all pipeline stages take one clock cycle except for the execute stage. For simple integer arithmetic and logical instructions, the execute stage takes one cycle, but for a LOAD from memory, five cycles are consumed in the execute stage. If we have a simple scalar pipeline but allow out-of-order execution, we can construct the following table for the execution of the first seven instructions:

| Instruction | Fetch | Decode | Execute | Writeback |
|-------------|-------|--------|---------|-----------|
| 0 ADD r3, r1, r2 | 0 | 1 | 2 | 3 |
| 1 LOAD r6, [r3] | 1 | 2 | 4 | 9 |
| 2 AND r7, r5, 3 | 2 | 3 | 5 | 10 |
| 3 ADD r1, r6, r0 | 3 | 4 | 11 | 12 |
| 4 SRL r7, r0, 8 | 4 | 5 | 12 | 13 |
| 5 OR r2, r4, r7 | 5 | 6 | 14 | 15 |
| 6 SUB r5, r3, r4 | 6 | 7 | 15 | 16 |

The entries under the four pipeline stages indicate the clock cycle at which each instruction begins each phase. In this program, the second ADD instruction (instruction 3) depends on the LOAD instruction (instruction 1) for one of its operands, r6. Because the LOAD instruction takes five clock cycles, and the issue logic encounters the dependent ADD instruction after two clocks, the issue logic must delay the ADD instruction for three clock cycles. With an out-of-order capability, the processor can stall instruction 3 at clock cycle 4, and then move on to issue the following three independent instructions, which enter execution at clocks 6, 8, and 9. The LOAD finishes execution at clock 9, and so the dependent ADD can be launched into execution on clock 10. Complete the preceding table assuming no out-of-order capability. What are the savings using the capability?

---

**Question 6.** Under what scenario can two threads be assigned the same token in the bakery algorithm? How can this issue be resolved?

---

**Question 7.** You must have heard about the problem where two threads have to print out PING and PONG one after each other. How can this be done using the techniques you have studied (code also).

---

**Question 8.** Write the Peterson’s solution code for process synchronization?

<!-- page 3 -->

Student Name/Roll Number :

---

**National University of Computer & Emerging Sciences**  
**Conc. & Distributed Systems**  
**Final Exam**  
**Note: You are not to write Host Code for any OpenCL related question.**

---

**Time Allowed (3 hour)**  
**Instructor: Dr. Omar Khan**  
**Total Marks: 80**  
**Marks Weightage: 50%**

---

Q1 (3 marks) What is Moore’s Law?

Q2 (3 marks) What is the behaviour of program speed-up vis-a-vis processor counts? Identify five factors that affect this behaviour.

Q3 (3 marks) Consider two software; one written for a general purpose application, the other for a scientific purpose. What kind of parallel programming is applicable to each case? Explain briefly.

Q4 (6 marks) Present the Flynn and Johnson’s classification for computer architectures. To which classification would vector processors, multi-processors, distributed processors, and systolic arrays belong?

Q5 (6 marks) Define synchronization and its types (both high-level and low-level). How can they be used in Posix, OpenMP, MPI, and OpenCL?

Q6 (6 marks) Write a multi-threaded program using POSIX threading library. The program should be able to create “10” threads. Each thread should display a hello message. The master thread should wait for all these threads to execute, and then display a message saying “all threads are finished”.

Q7 (6 marks) In OpenCL, what host side objects need to be in place before the device kernel can be executed? Draw them on the representation given below, and describe each of the objects in a line or two.


![Two boxes labeled "HOST" and "OPENCL DEVICE" with space between them for drawing connections](assets/fig_p03_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[HOST]
```

- Only one box labeled "HOST" is visible in the cropped image.
- The second box labeled "OPENCL DEVICE" is not present in this crop.
- No connections or additional elements are visible.

</details>


Q8 (9 marks) This question has three parts:

a) Explain the difference between a warp and a work group.

b) A performance problem is associated with the following code. Identify it, and explain:

```c
int x = get_global_id(0);
if (x % 2 == 0) a[x]++;
else a[x]--;
```

c) A performance problem is associated with the following code. Identify it, and write an alternative code to FIX it:

```c
int x = get_global_id(0);
if (x < get_global_size(0)) A[x+1]++;
if (x == get_global_size(0)-1) A[0]++;
```

Q9 (5 marks) For this question, use the following kernel skeleton. You would then need to use OpenCL built-in functions for assigning thread indices to the global array a in each part of this question.

```c
__kernel dummyKernel(__global int *a) { }
```

---

1 of 3

<!-- page 4 -->

Student Name/Roll Number :

---

a) (1 mark) What code should go into the kernel skeleton if the host side print of a is as such:  
0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16

b) (3 marks) Modify part (a) so it displays the following on host side (Hint: Use mod)  
0 1 2 3 2 1 0 0 1 2 3 3 2 1 0

c) (1 mark) What values of NDRange size and work group size would you use to make part (a) and (b) work?

---

Q10 (5 marks) Use the same skeleton specified in the last question. Manipulate the OpenCL built-in functions for assigning thread indices to the global array a in each part of this question:

a) (4 marks) What code should go into the kernel skeleton if the host side print of a is as such:  
3 2 1 0 0 1 2 3  
0 1 2 3 3 2 1 0

b) (1 mark) What values of NDRange and work-group size would you use to make part (a) work?

---

Q11 (3 marks) Consider the vectors A, B, C, and D of datatype int4. The initialization of A is given below. Write a three-line code for assigning the odd indices of A to vector B, the even indices of A to vector C, and the sum of A, B, and C to vector D.  
int4 A = (int4)(0, 1, 2, 3);

---

Q12 (6 marks) Copying memory from CPU host memory to a GPU device memory is performed via a PCI bus (which follows a fixed bandwidth). Discuss two techniques in which this transfer can be improved.

---

Q13 (3 marks) Consider a matrix A having elements at positions $a_{i,j}$ where i, and j are the index points of the rows and columns respectively. Then, its corresponding transpose $A^T$ will involve a reversed index where the elements are at positions $a_{j,i}$. Write a program in OpenMP for this 2D transpose.

**Note:** The transpose must be in-place, i.e., $A = A^T$. This means that you are not allowed to store the transpose in another matrix. In other words, $B = A^T$ or $A = B = A^T$ will not be allowed. For simplicity, assume an $N \times N$ matrix.

---

Q14 (6 marks) Consider the C code on the right. How would you parallelize it using OpenCL? (Hint: You will need to call the kernel log₂8 times for it. Write only the kernel code and the corresponding global/local sizes for each call. 1 extra mark will be given if the kernel is the SAME for each call.)

```text
for (i=0; i<8; i++)
    sum += a[i];
```

---

Q15 (6 marks) Write an MPI code where the contents of a random sized array is sent from one process to another, however, the receiving process does not know the size of the data that is being sent.

---

Q16 (4 marks) Given before you are four sample C codes (which are not parallelized at all). Which of these will give the fastest performance? Why would the others be slower? Explain briefly.

a)  
```text
for (i = 0; i < n; i++)
    for (j = 0; j < n; j++)
        sum += a[i][j];
```

b)  
```text
for (j = 0; j < n; j++)
    for (i = 0; i < n; i++)
        sum += a[i][j];
```

c)  
```text
for (i = 0; i < n; i++)
    for (j = 0; j < n; j++)
        sum += a[j*SIZE+i];
```

d)  
```text
for (j = 0; j < n; j++)
    for (i = 0; i < n; i++)
        sum += a[j*SIZE+i];
```

---

. ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ . ⊙ .

<!-- page 5 -->

Student Name/Roll Number :

---

## List of Signatures

```c
int pthread_create(pthread_t *t, pthread_attr_t *a, void*(*function), void *arg);
int pthread_join(pthread_t t, void **retvalue);
void pthread_exit(void *retval);

int MPI_Test(MPI_Request *req, int *flag, MPI_Status *status)
int MPI_Probe(int source, int tag, MPI_Comm comm, MPI_Status *status)
int MPI_Get_count(MPI_Status *status, MPI_Datatype datatype, int *count)
int MPI_Send(void *buffer, int count, int destination, int tag, MPI_DATATYPE datatype, MPI_Comm comm);
int MPI_Isend(void *buf, int count, MPI_Datatype datatype, int dest, int tag, MPI_Comm comm, MPI_Request *request)
int MPI_Recv(void *buffer, int count, MPI_DATATYPE datatype, int source, int tag, MPI_Comm comm, MPI_Status *status);
int MPI_Irecv(void *buf, int count, MPI_Datatype datatype, int src, int tag, MPI_Comm comm, MPI_Request *request)
int MPI_Wait(MPI_Request *req, MPI_Status *status)
int MPI_Waitall(int x, MPI_Request *req, MPI_Status *stat)
int MPI_Barrier(MPI_Comm comm)
int MPI_Bcast(void *buffer, int count, MPI_Datatype datatype, int root, MPI_Comm comm)
int MPI_Scatter(void *sendbuf, int sendcount, MPI_Datatype sendtype, void *recvbuf, int recvcount, MPI_Datatype recvtype, int root, MPI_Comm comm)
int MPI_Gather(void *sendbuf, int sendcount, MPI_Datatype sendtype, void *recvbuf, int recvcount, MPI_Datatype recvtype, int root, MPI_Comm comm)
int MPI_Reduce(void *sendbuf, void *recvbuf, int count, MPI_Datatype datatype, MPI_Op op, int root, MPI_Comm comm)
int MPI_Comm_split(MPI_Comm comm, int color, int key, MPI_Comm *newcomm)
```

---

3 of 3
