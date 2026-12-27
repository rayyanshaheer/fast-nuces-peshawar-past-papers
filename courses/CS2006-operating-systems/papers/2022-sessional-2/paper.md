# 2022-sessional-2

# NATIONAL UNIVERSITY
## OF COMPUTER & EMERGING SCIENCES
### PESHAWAR CAMPUS

---

**Semester:** Spring 2022  
**Time allowed:** 60 mins  
**Course:** CS2006 Operating Systems  
**Examination:** Sessional II  
**Total marks:** 15  
**Date:** May, 2022  
**Instructor:** Dr. Nauman  

---

| Q. No.: | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | Sum | Sign |
|---------|---|---|---|---|---|---|---|---|---|-----|------|
| Scored: |   |   |   |   |   |   |   |   |   |     |      |
| Total:  | 2 | 2 | 1 | 2 | 2 | 3 | 3 | 0 | 0 |     |      |

---

Attempt all questions on the question sheet. Answer the questions as concisely as possible. Keep your text within the provided space.

---

1. Which of the following is not a prerequisite for a deadlock to occur? Explain your answer.  
   □ Mutual exclusion  
   ☑ Bounded waiting  
   □ No-preemption  
   □ Hold and wait  

   Bounded waiting is to give specific time to the process after which other process will executed so there is no chance for any deadlock.

   Score: 2/2

2. True or false: In a preemptive kernel, it is possible for the scheduler to be called when a process goes from waiting to ready state. Explain why.  
   ☑ True  
   ☑ False  

   No there is no need to Yes scheduler will be called to schedule the next process which will goes to the waiting state and wait for its turn.

   Score: 2/2

3. How does a hardware test-and-set instruction enable a bug-free locking mechanism when a software-based solution cannot?

   Because the lock is set "1" then P1 will execute and process P2 will wait and when P2 will execute P1 will wait and there is ? race condition.

   Score: 0/1

4. Explain a case where a switch between two threads is equivalent to context switch.

   When on a high privilege process is be to run then it equivalent to the context switch.

   Score: 0/2

---

CS2006 Operating Systems (Spring 2022 - Sessional II)

<!-- page 2 -->

7. Busy waiting wastes CPU cycles for both the waiting process and the process in the critical section. Explain this statement with the help of an example involving two processes.

```text
lock = 0

P1
while(lock != 0);
critical section;
lock = 0;

P2
while(lock != 1);
critical section;
lock = 1;
```

CS2006 Operating Systems (Spring 2022 - Sessional II)
