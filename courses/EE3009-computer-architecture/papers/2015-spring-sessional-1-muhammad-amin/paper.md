# 2015-spring

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Name:**  
**Program:** BS (CS)  
**Semester:** Spring – 2015  
**Time Allowed:** 1:00 hour  
**Course:** Computer Architecture  

**Examination:** Sessional - I  
**Total Marks:** 60  
**Weightage:** 15  
**Date:** 03-2015  
**Instructor:** Muhammad Amin  

---

**NOTE:** Attempt all questions.

---

**Q 1.** Given the scenario in figure below elaborate the following  
1) which concepts are depicted in the illustration given above?  
2) what drawbacks such scenario can produce  
3) briefly explain how: if any problem occurs in such a scenario can be dealt with.


![Diagram showing a user program with interrupt service routines for Printer, Communication, and Disk, with time points t=10, t=15, t=25, t=35, t=40 marked on arrows connecting the user program to the service routines](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[User program] -->|t = 10| B[Printer interrupt service routine]
    A -->|t = 15| C[Communication interrupt service routine]
    A -->|t = 25| D[Disk interrupt service routine]
    B -->|t = 25| C
    B -->|t = 25| D
    C -->|t = 35| A
    D -->|t = 40| A
```

- The diagram shows a user program being interrupted at various time points (t=10, t=15, t=25, t=35, t=40) by three different interrupt service routines: Printer, Communication, and Disk.
- Arrows indicate the flow of control between the user program and the interrupt routines, with time stamps marking when each interrupt occurs or returns.
- The Communication and Disk interrupt routines are shown to be called from the Printer interrupt service routine at t=25, indicating nested interrupts.
- The diagram illustrates the timing and nesting of interrupt handling in a system.

</details>


---

**Q 2.** The example program execution is shown in figure titled “Example of Program Execution”. Using six steps expand this description in “writing text” to show the use of the MAR and MBR.

---

Computer Architecture  

Scanned by CamScanner

<!-- page 2 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Name:** _________________________  
**Program:** BS (CS)  
**Semester:** Spring – 2015  
**Time Allowed:** 1:00 hour  
**Course:** Computer Architecture  

**Examination:** Sessional - I  
**Total Marks:** 60  
**Weightage:** 15  
**Date:** 03-2015  
**Instructor:** Muhammad Amin  

---

**NOTE:** Attempt all questions.

---

**Q 1.** Given the scenario in figure below elaborate the following:  
1) which concepts are depicted in the illustration given above?  
2) what drawbacks such scenario can produce  
3) briefly explain how: if any problem occurs in such a scenario can be dealt with.


![Diagram showing a user program and three interrupt service routines (Printer, Communication, Disk) with time points t=10, t=15, t=25, t=35, t=40 marked on arrows indicating interrupt handling sequence](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[User program] -->|t = 10| B[Printer interrupt service routine]
    B -->|t = 15| C[Communication interrupt service routine]
    C -->|t = 25| D[Disk interrupt service routine]
    D -->|t = 35| B
    B -->|t = 40| A
```

- The diagram shows a sequence of interrupt handling: User program → Printer ISR → Communication ISR → Disk ISR → back to Printer ISR → back to User program.
- Time points (t=10, t=15, t=25, t=35, t=40) mark transitions between routines.
- The flow indicates nested or preemptive interrupt handling, with Disk ISR interrupting Printer ISR, and Printer ISR resuming after Disk ISR completes.

</details>


---

**Q 2.** The example program execution is shown in figure titled “Example of Program Execution”. Using six steps expand this description in “writing text” to show the use of the MAR and MBR.

---

Computer Architecture  

Scanned by CamScanner
