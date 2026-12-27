# final

# Computer Networks lab Exam (Fall 2019)

Final exam Weightage: 50  
Instructor: Usman Wajid  
Total time: 3 hours  

---

## 1. Consider the following network design.


![Network topology diagram with routers (R1-R6), switches, PCs, VLANs, and IP network labels](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    subgraph "Network 192.168.3.0/26 (13 PCs)"
        A[Server] --> B[Switch]
        C[PC] --> B
        D[PC] --> B
        E[PC] --> B
        F[PC] --> B
        G[PC] --> B
        H[PC] --> B
        I[PC] --> B
        J[PC] --> B
        K[PC] --> B
        L[PC] --> B
        M[PC] --> B
        N[PC] --> B
        B --> R1
    end

    subgraph "Network 192.168.1.0/27 (15 PCs)"
        O[Server] --> P[Switch]
        Q[PC] --> P
        R[PC] --> P
        S[PC] --> P
        T[PC] --> P
        U[PC] --> P
        V[PC] --> P
        W[PC] --> P
        X[PC] --> P
        Y[PC] --> P
        Z[PC] --> P
        AA[PC] --> P
        AB[PC] --> P
        AC[PC] --> P
        AD[PC] --> P
        AE[PC] --> P
        P --> R8
    end

    subgraph "Network 192.168.2.0/27 (22 PCs)"
        AF[Server] --> AG[Switch]
        AH[PC] --> AG
        AI[PC] --> AG
        AJ[PC] --> AG
        AK[PC] --> AG
        AL[PC] --> AG
        AM[PC] --> AG
        AN[PC] --> AG
        AO[PC] --> AG
        AP[PC] --> AG
        AQ[PC] --> AG
        AR[PC] --> AG
        AS[PC] --> AG
        AT[PC] --> AG
        AU[PC] --> AG
        AV[PC] --> AG
        AW[PC] --> AG
        AX[PC] --> AG
        AY[PC] --> AG
        AZ[PC] --> AG
        BA[PC] --> AG
        BB[PC] --> AG
        BC[PC] --> AG
        AG --> R2
    end

    subgraph "Network 192.168.5.0/26 (11 PCs)"
        BD[Server] --> BE[Switch]
        BF[PC] --> BE
        BG[PC] --> BE
        BH[PC] --> BE
        BI[PC] --> BE
        BJ[PC] --> BE
        BK[PC] --> BE
        BL[PC] --> BE
        BM[PC] --> BE
        BN[PC] --> BE
        BO[PC] --> BE
        BP[PC] --> BE
        BE --> R3
    end

    subgraph "Network 192.168.4.0/26 (33 PCs)"
        BQ[Server] --> BR[Switch]
        BS[PC] --> BR
        BT[PC] --> BR
        BU[PC] --> BR
        BV[PC] --> BR
        BW[PC] --> BR
        BX[PC] --> BR
        BY[PC] --> BR
        BZ[PC] --> BR
        CA[PC] --> BR
        CB[PC] --> BR
        CC[PC] --> BR
        CD[PC] --> BR
        CE[PC] --> BR
        CF[PC] --> BR
        CG[PC] --> BR
        CH[PC] --> BR
        CI[PC] --> BR
        CJ[PC] --> BR
        CK[PC] --> BR
        CL[PC] --> BR
        CM[PC] --> BR
        CN[PC] --> BR
        CO[PC] --> BR
        CP[PC] --> BR
        CQ[PC] --> BR
        CR[PC] --> BR
        CS[PC] --> BR
        CT[PC] --> BR
        CU[PC] --> BR
        CV[PC] --> BR
        CW[PC] --> BR
        CX[PC] --> BR
        CY[PC] --> BR
        CZ[PC] --> BR
        BR --> R4
    end

    subgraph "VLAN10 - Students 192.168.6.0/27 (20 PCs)"
        DA[PC] --> DB[Switch]
        DC[PC] --> DB
        DD[PC] --> DB
        DE[PC] --> DB
        DF[PC] --> DB
        DG[PC] --> DB
        DH[PC] --> DB
        DI[PC] --> DB
        DJ[PC] --> DB
        DK[PC] --> DB
        DL[PC] --> DB
        DM[PC] --> DB
        DN[PC] --> DB
        DO[PC] --> DB
        DP[PC] --> DB
        DQ[PC] --> DB
        DR[PC] --> DB
        DS[PC] --> DB
        DT[PC] --> DB
        DU[PC] --> DB
        DB --> R6
    end

    subgraph "VLAN1 - Teachers 192.168.7.0/27 (15 PCs)"
        DV[PC] --> DW[Switch]
        DX[PC] --> DW
        DY[PC] --> DW
        DZ[PC] --> DW
        EA[PC] --> DW
        EB[PC] --> DW
        EC[PC] --> DW
        ED[PC] --> DW
        EE[PC] --> DW
        EF[PC] --> DW
        EG[PC] --> DW
        EH[PC] --> DW
        EI[PC] --> DW
        EJ[PC] --> DW
        EK[PC] --> DW
        DW --> R6
    end

    subgraph "VLAN1"
        EL[PC] --> EM[Switch]
        EM --> R6
    end

    subgraph "VLAN5"
        EN[PC] --> EO[Switch]
        EO --> R6
    end

    subgraph "VLAN10"
        EP[PC] --> EQ[Switch]
        EQ --> R6
    end

    R1 -->|Network 1.0.0.0| R4
    R1 -->|Network 172.16.0.0| R8
    R4 -->|Network 172.18.0.0| R6
    R8 -->|Network 7.0.0.0| R3
    R8 -->|Network 172.17.0.0| R2
    R3 -->|Network 6.0.0.0| R6
    R2 -->|Network 3.0.0.0| R3
    R4 -->|Network 2.0.0.0| R3
    R6 -->|Network 172.19.0.0| R5
    R5 -->|Network 8.0.0.0| R3
    R5 -->|Network 4.0.0.0| R8
    R5 -->|Network 5.0.0.0| R2
    R5 -->|Network 9.0.0.0| R4
    R5 -->|Network 10.0.0.0| R6
    R5 -->|Network 11.0.0.0| R1
    R5 -->|Network 12.0.0.0| R8
    R5 -->|Network 13.0.0.0| R2
    R5 -->|Network 14.0.0.0| R3
    R5 -->|Network 15.0.0.0| R4
    R5 -->|Network 16.0.0.0| R6
    R5 -->|Network 17.0.0.0| R1
    R5 -->|Network 18.0.0.0| R8
    R5 -->|Network 19.0.0.0| R2
    R5 -->|Network 20.0.0.0| R3
    R5 -->|Network 21.0.0.0| R4
    R5 -->|Network 22.0.0.0| R6
    R5 -->|Network 23.0.0.0| R1
    R5 -->|Network 24.0.0.0| R8
    R5 -->|Network 25.0.0.0| R2
    R5 -->|Network 26.0.0.0| R3
    R5 -->|Network 27.0.0.0| R4
    R5 -->|Network 28.0.0.0| R6
    R5 -->|Network 29.0.0.0| R1
    R5 -->|Network 30.0.0.0| R8
    R5 -->|Network 31.0.0.0| R2
    R5 -->|Network 32.0.0.0| R3
    R5 -->|Network 33.0.0.0| R4
    R5 -->|Network 34.0.0.0| R6
    R5 -->|Network 35.0.0.0| R1
    R5 -->|Network 36.0.0.0| R8
    R5 -->|Network 37.0.0.0| R2
    R5 -->|Network 38.0.0.0| R3
    R5 -->|Network 39.0.0.0| R4
    R5 -->|Network 40.0.0.0| R6
    R5 -->|Network 41.0.0.0| R1
    R5 -->|Network 42.0.0.0| R8
    R5 -->|Network 43.0.0.0| R2
    R5 -->|Network 44.0.0.0| R3
    R5 -->|Network 45.0.0.0| R4
    R5 -->|Network 46.0.0.0| R6
    R5 -->|Network 47.0.0.0| R1
    R5 -->|Network 48.0.0.0| R8
    R5 -->|Network 49.0.0.0| R2
    R5 -->|Network 50.0.0.0| R3
    R5 -->|Network 51.0.0.0| R4
    R5 -->|Network 52.0.0.0| R6
    R5 -->|Network 53.0.0.0| R1
    R5 -->|Network 54.0.0.0| R8
    R5 -->|Network 55.0.0.0| R2
    R5 -->|Network 56.0.0.0| R3
    R5 -->|Network 57.0.0.0| R4
    R5 -->|Network 58.0.0.0| R6
    R5 -->|Network 59.0.0.0| R1
    R5 -->|Network 60.0.0.0| R8
    R5 -->|Network 61.0.0.0| R2
    R5 -->|Network 62.0.0.0| R3
    R5 -->|Network 63.0.0.0| R4
    R5 -->|Network 64.0.0.0| R6
    R5 -->|Network 65.0.0.0| R1
    R5 -->|Network 66.0.0.0| R8
    R5 -->|Network 67.0.0.0| R2
    R5 -->|Network 68.0.0.0| R3
    R5 -->|Network 69.0.0.0| R4
    R5 -->|Network 70.0.0.0| R6
    R5 -->|Network 71.0.0.0| R1
    R5 -->|Network 72.0.0.0| R8
    R5 -->|Network 73.0.0.0| R2
    R5 -->|Network 74.0.0.0| R3
    R5 -->|Network 75.0.0.0| R4
    R5 -->|Network 76.0.0.0| R6
    R5 -->|Network 77.0.0.0| R1
    R5 -->|Network 78.0.0.0| R8
    R5 -->|Network 79.0.0.0| R2
    R5 -->|Network 80.0.0.0| R3
    R5 -->|Network 81.0.0.0| R4
    R5 -->|Network 82.0.0.0| R6
    R5 -->|Network 83.0.0.0| R1
    R5 -->|Network 84.0.0.0| R8
    R5 -->|Network 85.0.0.0| R2
    R5 -->|Network 86.0.0.0| R3
    R5 -->|Network 87.0.0.0| R4
    R5 -->|Network 88.0.0.0| R6
    R5 -->|Network 89.0.0.0| R1
    R5 -->|Network 90.0.0.0| R8
    R5 -->|Network 91.0.0.0| R2
    R5 -->|Network 92.0.0.0| R3
    R5 -->|Network 93.0.0.0| R4
    R5 -->|Network 94.0.0.0| R6
    R5 -->|Network 95.0.0.0| R1
    R5 -->|Network 96.0.0.0| R8
    R5 -->|Network 97.0.0.0| R2
    R5 -->|Network 98.0.0.0| R3
    R5 -->|Network 99.0.0.0| R4
    R5 -->|Network 100.0.0.0| R6
    R5 -->|Network 101.0.0.0| R1
    R5 -->|Network 102.0.0.0| R8
    R5 -->|Network 103.0.0.0| R2
    R5 -->|Network 104.0.0.0| R3
    R5 -->|Network 105.0.0.0| R4
    R5 -->|Network 106.0.0.0| R6
    R5 -->|Network 107.0.0.0| R1
    R5 -->|Network 108.0.0.0| R8
    R5 -->|Network 109.0.0.0| R2
    R5 -->|Network 110.0.0.0| R3
    R5 -->|Network 111.0.0.0| R4
    R5 -->|Network 112.0.0.0| R6
    R5 -->|Network 113.0.0.0| R1
    R5 -->|Network 114.0.0.0| R8
    R5 -->|Network 115.0.0.0| R2
    R5 -->|Network 116.0.0.0| R3
    R5 -->|Network 117.0.0.0| R4
    R5 -->|Network 118.0.0.0| R6
    R5 -->|Network 119.0.0.0| R1
    R5 -->|Network 120.0.0.0| R8
    R5 -->|Network 121.0.0.0| R2
    R5 -->|Network 122.0.0.0| R3
    R5 -->|Network 123.0.0.0| R4
    R5 -->|Network 124.0.0.0| R6
    R5 -->|Network 125.0.0.0| R1
    R5 -->|Network 126.0.0.0| R8
    R5 -->|Network 127.0.0.0| R2
    R5 -->|Network 128.0.0.0| R3
    R5 -->|Network 129.0.0.0| R4
    R5 -->|Network 130.0.0.0| R6
    R5 -->|Network 131.0.0.0| R1
    R5 -->|Network 132.0.0.0| R8
    R5 -->|Network 133.0.0.0| R2
    R5 -->|Network 134.0.0.0| R3
    R5 -->|Network 135

</details>


### a. LANS Configuration:
If there is a server in a LAN, then assign IP addresses to the PCs dynamically using the server; else assign IP addresses to the PCs statically.  
[5 marks]

### b. Subnetting:
Use subnetting in all the networks to save as much IP addresses as possible.  
**NOTE:** For simplicity you have to specify the subnetting only by making the use of the Subnet mask for each of the IP address.  
[10 marks]

### c. Router Basic Configuration:
To perform the basic configuration of all routers  
[10 marks]

### d. Routing Protocol:
Based on the above network design, select only one appropriate dynamic routing protocol (RIP or EIGRP) and implement its configuration on all the routers.  
[10 marks]

### e. VLANs:
Configure the R6 router and the corresponding two switches to configure VLAN 1, 2 and 3 according to the number of specified PCs  
[10 marks]

### f. PING:
Check connection from any two end devices in the whole network design using the PING command  
[5 marks]
