# 2023-spring

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Name:**  

**Program:** BS (CS)  
**Semester:** Spring - 2023  
**Time Allowed:** 1:00 hour  
**Course:** Parallel & Distributed Computing  

**Examination:** Sessional-I  
**Total Marks:** 30  
**Weightage:** 15%  
**Date:** March 2023  
**Instructor:** Muhammad Amin  

---

**NOTE:** Attempt all questions. All questions carry equal marks.

---

**Q1.** What is Azure CDN (Content Delivery Network) and why to use it? Explain why CDN (in)availability may be a problem for using WebSocket? [CLO:1]

---

**Q2.** The client makes a request to execute a procedure on the remote server. Like a synchronous local call, the client is suspended until the procedure results are back. The procedure’s parameters are passed over the network to the server-side. The procedure executes on the server and, finally, the results are transferred back to the client. Should you use **RPC** or a client/server architecture to solve the problem as shown in figure. [CLO:2]


![Sequence diagram showing Client calling remote procedure, sending request message with specified procedure and parameters, client waiting (suspended), server waiting for request, procedure executes, response sent back with procedure results, client resumes execution, server waiting for next request](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    subgraph Client
        A[Call remote procedure] -->|Client waiting (suspended)| B
        B -->|Client resumes execution| C
    end

    subgraph Server
        D[Waiting for request] -->|Procedure executes| E
        E -->|Waiting for next request| F
    end

    A -->|Request message (specified procedure and parameters)| D
    E -->|Response (procedure results)| B
```

- The diagram shows a synchronous remote procedure call (RPC) sequence between a client and a server.
- The client sends a request, suspends execution, waits for the response, then resumes.
- The server waits for a request, executes the procedure, sends back the response, and waits for the next request.
- Arrows represent message flow and state transitions.

</details>


---

**Q3.** Global Position System (GPS) satellites use the Network Time Protocol (NTP) to keep their clocks synchronized. Justify with a critical answer. [CLO:2]

---

**Paper Name:** Parallel & Distributed Computing
