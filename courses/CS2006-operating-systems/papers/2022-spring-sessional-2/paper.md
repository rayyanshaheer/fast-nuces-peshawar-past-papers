# 2022-spring-sessional-2

5. The instructions counter++ and counter-- are performed by two concurrent processes P and C. The machine language implementations of these two instructions are shown below and these two instructions are not atomic:

```text
// Implementation of "counter++"
1. register1 = counter
2. register1 = register1 + 1
3. counter = register1

// Implementation of "counter--"
4. register2 = counter
5. register2 = register2 - 1
6. counter = register2
```

Assume 'counter' is initially 12. Using the numbers on the left-hand side, show a sequence of instruction that will cause the counter's value to become 13.

6. We consider a system consisting of two processes, P0 and P1, each accessing two semaphores, S and Q. S is initialized with 0 and Q with 1.

```text
P0                  P1
Wait(Q)             Wait(Q)
Wait(S)             -
-                   -
-                   -
-                   -
Signal(Q)           Signal(Q)
Signal(S)           Signal(S)
```

Suppose that some of the initial statements are to be executed in the following sequence

P0: wait(Q), P0:Wait(S), P1: Wait(Q), P1:Signal(Q), ...

Discuss and explain whether a deadlock will occur.

CS2006 Operating Systems (Spring 2022 - Sessional II)
