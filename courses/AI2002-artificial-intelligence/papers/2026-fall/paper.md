# 2026-fall

National University of Computer and Emerging Sciences  
Peshawar Campus  


![Directed graph of cities with edges: Peshawar → Islamabad, Peshawar → Lahore, Peshawar → Quetta; Islamabad → Gilgit, Islamabad → Lahore; Quetta → Lahore, Quetta → Sukkur; Gilgit → Skardu, Gilgit → Lahore; Lahore → Sukkur; Sukkur → Multan, Sukkur → Karachi; Multan → Gilgit, Multan → Skardu, Multan → Lahore; Karachi → Skardu](assets/fig_p01_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    Peshawar --> Islamabad
    Peshawar --> Lahore
    Peshawar --> Quetta
    Islamabad --> Gilgit
    Islamabad --> Lahore
    Quetta --> Lahore
    Quetta --> Sukkur
    Gilgit --> Skardu
    Gilgit --> Lahore
    Lahore --> Sukkur
    Sukkur --> Multan
    Sukkur --> Karachi
    Multan --> Gilgit
    Multan --> Skardu
    Multan --> Lahore
    Karachi --> Skardu
```

- Nodes represent cities: Islamabad, Lahore, Quetta, Gilgit, Sukkur, Multan, Karachi, Skardu, Peshawar.
- All edges are directed, indicating one-way connections (e.g., Peshawar → Islamabad).
- The graph is a directed network of cities with no edge weights or labels.

</details>
  

A route planner needs the fewest flights (hops) from Peshawar to every other city it can reach. Do the following:  

a. Choose Breadth-First Search (BFS) or Depth-First Search (DFS) to find the fewest flights from Peshawar to every other city. Explain why your choice always gives the shortest path in this unweighted graph and the other does not. [3]  

b. Perform your search from Peshawar using the right data structure (Queue or Stack). At each step, show the data structure, the visited cities, and each city’s parent (the city it was reached from). Break ties alphabetically by city name. [7]  

c. Redraw the graph with only the cities and directed edges that your search used from Peshawar. [2]  

d. The graph you obtained from part c, which other data structure does it resemble? Give at least two properties that confirm that this graph is that data structure and check each one on your graph. Also state whether your graph includes every city from the original graph. [3]  

CLO 2: Evaluate different data structures in terms of memory complexity and time.  

Q3: A food delivery app stores the IDs of active orders in a hash table, so the support team can find any order instantly. All order IDs end in 0 or 5. The developers made these choices: [20]  

- Table size 25, with $h(x) = x \bmod 25$  
- Collisions are handled with linear probing  
- When an order is delivered, its slot is set back to -1 (empty)  
- The table is rehashed only when an insert fails  

Do the following:  

a. Evaluate $h(x) = x \bmod 25$ for these IDs. Explain what went wrong and how many different slots can an ID hash to? Suggest a better table size and explain why it helps. [4]  

b. Using three order IDs of your own, show that after one order is delivered, searching for an order that is still in the table can wrongly report "not found". Explain why this happens, and suggest a fix that still uses linear probing. [5]  

c. As the table fills up, searches for IDs that are not in the table slow down much faster than searches for IDs that are. Explain why. [4]  

d. Is "rehash only when an insert fails" a good rule? Compare it with rehashing when the table is 70% full. Then explain why one rehash is slow but inserts are still fast on average. [4]  

e. The manager wants a screen that always shows the 10 lowest order IDs. Is the hash table a good fit for this? Explain, and suggest a better structure from the course. [3]  

CLO 3: Design appropriate data structures to solve real world problems related to the program.  

Q4: Ali has a deck of n cards. He repeats the following two steps, in order: (i) Put the top card of the deck on top of a pile on the table, (ii) Move the top card of the deck to the bottom of the deck. He stops as soon as the deck is empty. Design and implement the following function to find the [15]  

Fall 2026  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

However, technological advancement also introduces challenges that require careful attention and responsible decision-making. Artificial Intelligence, for example, can (6) analyze enormous amounts of information within seconds, (7) but its results are not always (8) reliable. Therefore, professionals must examine generated information critically (9) before using it to make important decisions. (10) They should also understand how digital applications collect, process, and store personal data. (11) Although technology offers remarkable opportunities, its misuse can create serious consequences for individuals and organizations.  

Furthermore, technological progress has changed the expectations of modern workplaces. Employees are now required to develop technical knowledge while maintaining effective interpersonal and communication skills. (12) Oh! How significantly the professional environment has changed over the past decade! Nevertheless, human judgment, (13) creativity, and responsibility continue to play an important role in achieving meaningful progress. Technology may simplify complicated processes, yet it cannot independently replace the thoughtful decisions required to address every professional challenge. Its benefits can be realized through responsible use and continuous learning.  

---

**CLO #2:** Comprehend academic texts by identifying main ideas and supporting details, interpreting key information, and producing concise, coherent summaries using appropriate language and logical organization.  

---

**QUESTION-2 (Marks: 10+10=20)**  

**Part A:** Read the following paragraph carefully to develop your reading comprehension skills. Analyze the information presented, identify the main idea and supporting details, and answer the questions that follow in complete sentences. Use your own words to express your understanding of the passage rather than copying sentences directly from the text.  
**(10 Marks)**  

Computers have become an essential part of modern civilization, influencing almost every aspect of human life. Their importance extends far beyond performing calculations or storing information. In the field of education, computers provide access to digital libraries, online courses, virtual classrooms, and international research resources, allowing students to learn beyond the boundaries of traditional classrooms. In healthcare, computer systems assist medical professionals in maintaining patient records, analyzing medical reports, and operating advanced diagnostic equipment. Similarly, businesses depend on computers to manage financial transactions, communicate with customers, organize data, and improve productivity. In scientific research, computers enable researchers to process enormous amounts of information, conduct complex simulations, and explore solutions to challenging problems. Furthermore, developments in robotics, cybersecurity, cloud computing, and communication technologies continue to create new career opportunities for skilled professionals. Computers have also made daily activities more convenient by supporting online banking, digital payments, transportation systems, and international communication. However, the growing use of computers also requires responsible practices, particularly regarding data security, privacy, and the accuracy of digital information. Individuals must develop appropriate technological skills to participate effectively in an increasingly digital society. As technology continues to advance, the scope of computers will expand further, making computer literacy an essential requirement for education, employment, innovation, and future development.  

**All questions carry equal marks.**  

1) How have computers transformed the fields of education and healthcare?  
2) Why is computer literacy becoming increasingly important for future employment and professional development?  
3) Identify the main idea of the passage.  
4) Identify TWO supporting details that demonstrate the importance of computers in different professional fields.  
5) Suggest an appropriate title for the passage.  

---

17th December (Thursday) Fall-2026  
Department of Computer Science
