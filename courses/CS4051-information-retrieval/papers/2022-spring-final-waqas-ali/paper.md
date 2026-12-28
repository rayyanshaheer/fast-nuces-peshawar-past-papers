# 2022-spring-final

National University  
of Computer & Emerging Sciences  

Program: BS (CS)  
Semester: Spring 2022  
Time Allowed: 3 hours  
Course: CS4051 - Information Retrieval  

Examination: Final  
Marks: 70, Weightage: 50  
Date: 16-06-2022  
Instructor: Waqas Ali  

---

**NOTE:** Attempt all questions.

---

**1.** In an inverted index of over 0.5 million documents, the following term-frequency statistics were observed:

| Term         | Document frequency |
|--------------|--------------------|
| eyes         | 213312             |
| kaleidoscope | 87009              |
| marmalade    | 107913             |
| skies        | 271658             |
| tangerine    | 46653              |
| trees        | 316812             |

Recommend a query processing order for the following queries:

a. (tangerine OR trees) AND (marmalade OR skies) AND (kaleidoscope OR eyes)  

b. tangerine AND (NOT marmalade) AND (NOT trees)

**Note:** Write the specific reason for selection of the order you listed. The answer will be considered incorrect without a valid reason.

---

**2.** This question is regarding the positional index. The index is listed in the following format: [3+4 = 7]  
term: doc1: < position1, position2, . . . > ; doc2: < position1, position2, . . . >; etc.

a. Given the following fragment from an inverted index (augmented with positional information), state how often the phrase “The undiscovered country” appears in each document.

```
the:           3: < 34,38,55 > ; 5: < 12,16,25,44 > ; 7: < 67,87,90,101 >;
               10: < 33,39,45,62 >;

undiscovered:  3: < 12,15,19 > ; 5: < 3,5,17,41,45,96 > ; 6: < 21,25,55,62 >;
               7: < 4,68,70,85,110 > ; 10: < 15,34,40,65,81 >;

country:       3: < 22,26 > ; 5: < 18,46,52,65 > ; 7: < 5,69,91,105 >;
               8: < 32,42,65,93 > ; 10: < 32,44,75,83 >;
```

b. Consider the following positional index:
