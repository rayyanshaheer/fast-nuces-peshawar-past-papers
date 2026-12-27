# 2026-spring-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

B: Consider the following activity network and perform the tasks given below:  


![Activity network diagram with Start and Finish nodes, activities A to G, durations, and early/late times](assets/fig_p01_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    Start --> A
    Start --> B
    Start --> F

    A --> C
    B --> D
    F --> E

    C --> H
    D --> H
    E --> G

    H --> Finish
    G --> Finish

    subgraph Activity A: Hardware selection
        A[0 | 6 weeks | 6]
        A2[2 | 2 | 8]
    end

    subgraph Activity B: Software configuration
        B[0 | 4 weeks | 4]
        B2[3 | 3 | 7]
    end

    subgraph Activity C: Install hardware
        C[6 | 3 weeks | 9]
        C2[8 | 2 | 11]
    end

    subgraph Activity D: Data migration
        D[4 | 4 weeks | 8]
        D2[7 | 3 | 11]
    end

    subgraph Activity E: Write office procedures
        E[4 | 3 weeks | 7]
        E2[7 | 3 | 10]
    end

    subgraph Activity F: Recruit staff
        F[0 | 10 weeks | 10]
        F2[0 | 0 | 10]
    end

    subgraph Activity G: User training
        G[10 | 3 weeks | 13]
        G2[10 | 0 | 13]
    end

    subgraph Activity H: Install and test
        H[9 | 2 weeks | 11]
        H2[11 | 2 | 13]
    end

    style Start fill:#f9f,stroke:#333,stroke-width:2px
    style Finish fill:#f9f,stroke:#333,stroke-width:2px
```

- Nodes represent activities with early start, duration, and early finish times.
- Late start and late finish times are shown in the second row of each activity box.
- The critical path is Start → F → E → G → Finish (total duration 13 weeks).
- Activities A, B, C, D, H have float (non-critical).

</details>
  

a) If activity F gets delayed by 5.5 weeks, how will it impact the project? justify your answer with the help of diagram.  
b) What will be the impact if activity C takes 7 weeks instead of 3?  

Spring 2026  
Department of Computer Science
