# 2023-sessional-2

Student Name/Roll Number :

National University of Computer and Emerging Sciences  
CS4063 Natural Language Processing  
Sessional II  
Time Allowed: 1 Hour  
Instructor: Dr. Omar Khan  

---

**Q1** Consider the sentence *I promise to back the bill and the tables back* and determine the probability of *back* as a verb versus *back* as a noun using the Viterbi algorithm. The column values corresponding to word *to* in the viterbi table are:  
VB: 0, TO: 0.00000018, NN: 0, PPSS: 0.  

(4) (CLO: 2)  

**Transition Probabilities**  

|       | VB    | TO     | NN     | PPSS   |
|-------|-------|--------|--------|--------|
| `<s>` | .019  | .0043  | .041   | .067   |
| VB    | .0038 | .035   | .047   | .0070  |
| TO    | .81   | 0      | .00047 | 0      |
| NN    | .004  | .016   | .687   | .0045  |
| PPSS  | .23   | .00079 | .0012  | .90014 |

**Emission Probabilities**  

|       | I     | promise | to     | back   |
|-------|-------|---------|--------|--------|
| VB    | 0     | .0093   | 0      | .00008 |
| TO    | 0     | 0       | 0.99   | 0      |
| NN    | 0     | .0085   | 0      | .0008  |
| PPSS  | .37   | 0       | 0      | 0      |

---

**Q2** Explain how porter stemmer algorithm can be used to arrive at a suitable stem for words like tree, trees, trouble, troubles, troubling, and troublesome.  

(4) (CLO: 2)

---

**Q3** Design a CFG in Chomsky Normal Form which is valid for the sentences:  

(6) (CLO: 4)  
**میں نے ایک اچھی کتاب پڑھی ہے**  
**وہ ایک اچھا بچہ ہے**  

**Precedence:**  
- Preposition: نے  
- Adjective: اچھا, اچھی  
- Noun: کتاب, بچہ  
- Verb: پڑھی, ہے  

**Post Position:**  
- Auxiliary Verb: ہے  

---

**Q4** Provide the Chomsky normal form of the grammar below.  

(6) (CLO: 4)  
S → AaBb  
A → Aβa | a  
B → BαA | b  

---

**Q5** Considering the PCFG below, present your top-ranked parse tree using the CKY parser for the sentence *whole report on mars*.  

(4) (CLO: 4)  
VP → V N 0.25 | V NP 0.25  
VP → V PP 0.25 | VP PP 0.25  
NP → N NP 1.0  
PP → P N 1.0  
N → reports 0.5 | mars 0.5  
P → on 1.0  
V → whole 0.5 | reports 0.5  

---

Expected Attempt Time: 36 minutes  
Total Paper Marks: 24  
Paper Weightage: 15%
