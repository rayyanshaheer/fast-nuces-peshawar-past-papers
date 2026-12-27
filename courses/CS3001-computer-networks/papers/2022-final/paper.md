# 2022-final

# Question 5:
[Marks 10 + 5]

a. Consider two primary numbers p=11 and q=3 are used in the RSA algorithm for encryption. Suppose e=3. Calculate the cipher text for the following block ('m' represents the ASCII value of some text) using RSA.  
m=22

b. What is the computationally expensive part of the RSA algorithm due to which it becomes impossible to crack?

# Question 6:
[Marks 10]

Consider the following network diagram where A, B, C, and D are routers. Using ‘Distance Vector Routing’, calculate the routing table for each of the following routers.


![Network diagram with routers A, B, C, D and links with weights: A-D=1, A-B=2, B-D=7, B-C=3, C-D=11](assets/fig_p01_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[A] ---|1| D[D]
    A ---|2| B[B]
    B ---|3| C[C]
    D ---|11| C
    D ---|7| B
```

- Nodes A, B, C, D represent routers.
- Undirected edges with weights indicate link costs between routers.
- All edges are bidirectional as per the diagram.

</details>


# Question 7:
[Marks 10 + 5]

a. Suppose ten packets are to be transmitted using the Go-Back-3 protocol. If every 5th packet is lost, how many transmissions will be required to transmit 10 packets?

b. What will be the efficiency and throughput of a sliding window protocol if:

- Window size = 5
- Transmission time = 2 ms
- Propagation delay = 40 ms
- Bandwidth = 500 Mbps
