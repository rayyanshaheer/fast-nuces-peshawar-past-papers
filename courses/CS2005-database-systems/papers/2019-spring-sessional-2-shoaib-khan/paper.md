# sessional-2

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Program:** BS (CS)  
**Semester:** Spring – 2019  
**Time Allowed:** 1:00 hour  
**Course:** Database Systems  

**Examination:** Sessional-II  
**Total Marks:** 26  
**Weightage:** 15  
**Date:** 5th April, 2019  
**Instructor:** Shoaib M. Khan  

---

**NOTE:** Attempt all questions.

---

## ERD (10 marks)

A video store rents movies to members. Each movie in the store has a title and is identified by a unique movie number. A movie can be in VHS, VCD, or DVD format. Each movie belongs to one of a given set of categories (action, adventure, comedy, ...). The store has a name and a (unique) phone number for each member. Each member may provide a favorite movie category (used for marketing purposes).

---

## Identify Update anomalies (6 marks)

| Ename     | Pnum | Bdate       | Dnumber | Department         | Dhomepage     |
|-----------|------|-------------|---------|--------------------|---------------|
| John B    | 100  | 1965-01-03  | 2       | Computing Science  | www.witlcos   |
| Smith L   | 105  | 1955-10-12  | 2       | Computing Science  | www.witlcos   |
| James P   | 110  | 1962-03-03  | 1       | Computer Systems   | www.witlrys   |
| Anna R    | 111  | 1976-11-23  | 4       | Scientific Computing | www.it/sci  |
| Pia S     | 112  | 1964-10-10  | 4       | Scientific Computing | www.it/sci  |

---

## Normalization (10 marks)

| PROJ NUM | PROJECT NAME | EMPLOYEE NUMBER | EMPLOYEE NAME       | JOB CLASS        | CHG/HOUR | HOURS BILLED | TOTAL CHARGE |
|----------|--------------|------------------|----------------------|------------------|----------|--------------|--------------|
| 15       | Evergreen    | 103              | June E. Arbaugh      | Elec. Engineer   | $84.50   | 23.8         | $2,011.10    |
|          |              | 101              | John G. News         | Database Designer| $105.00  | 19.4         | $2,037.00    |
|          |              | 105              | Alice K. Johnson *   | Database Designer| $105.00  | 35.7         | $3,748.50    |
|          |              | 106              | William Smithfield   | Programmer       | $35.75   | 12.6         | $450.45      |
|          |              | 102              | David H. Senior      | Systems Analyst  | $96.75   | 22.8         | $2,207.40    |
|          |              |                  |                      | **Subtotal**     |          |              | **$10,549.75** |
| 18       | Amber Wave   | 114              | Annelise Jones       | Applications Designer | $48.10 | 24.6         | $1,183.26    |
|          |              | 118              | James J. Frommer     | General Support  | $18.36   | 48.3         | $881.77      |
|          |              | 104              | Anne K. Ramonos *    | Systems Analyst  | $96.75   | 32.4         | $3,134.70    |
|          |              | 112              | Darlene M. Smithson  | DSS Analyst      | $45.95   | 44.8         | $2,051.80    |
|          |              |                  |                      | **Subtotal**     |          |              | **$7,171.47** |
| 22       |              | 105              | Alice K. Johnson     | Database Designer| $105.00  | 54.7         | $5,793.50    |
|          |              | 104              | Anne K. Ramonos      | Systems Analyst  | $96.75   | 48.4         | $4,682.70    |
|          |              | 113              | Gilbert K. Jpeelmsod*| Applications Designer | $48.10 | 23.6         | $1,135.16    |
|          |              | 111              | Geoff B. Whitish     | Clerical Support | $26.27   | 22.8         | $597.16      |
|          |              | 117              | William Smithfield   | Programmer       | $35.75   | 12.8         | $455.40      |
|          |              |                  |                      | **Subtotal**     |          |              | **$13,666.10** |
| 25       |              | 107              | Maria D. Alonzo      | Programmer       | $35.75   | 24.6         | $874.40      |
|          |              | 115              | Travis B. Bawong     | Systems Analyst  | $96.75   | 45.8         | $4,421.15    |
|          |              | 101              | John G. News *       | Database Designer| $105.00  | 56.3         | $5,911.50    |
|          |              | 114              | Annelise Jones       | Applications Designer | $48.10 | 35.7         | $1,572.17    |
|          |              | 108              | Ralph B. Washington  | Systems Analyst  | $96.75   | 23.6         | $2,283.30    |
|          |              | 118              | James J. Frommer     | General Support  | $18.36   | 38.5         | $693.98      |
|          |              | 112              | Darlene M. Smithson  | DSS Analyst      | $45.95   | 41.8         | $1,902.33    |
|          |              |                  |                      | **Subtotal**     |          |              | **$17,519.32** |
|          |              |                  |                      | **Total**        |          |              | **48,341.59** |

*Note: * indicates project leader*
