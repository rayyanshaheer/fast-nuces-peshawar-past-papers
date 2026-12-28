# 2022-final

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS-CS  
**Semester:** Fall-2022  
**Time Allowed:** 03 hours  
**Course:** Data Science  

**Examination:** Final  
**Total Marks:** 74 Weightage: 50  
**Date:** 30th December, 2022  
**Instructor Name:** Dr. Musadaq  

---

**NOTE:** Attempt all questions.

---

**Q1:** Explain steps of ETL life cycle with example? (CLO-II, Marks: 10)

**Q2:** List six data source selection criteria? (CLO-II, Marks: 3)

**Q3:** What is the purpose of data transformation? List three data transformation techniques (other than Log transformation)? Which data can be transformed using Log transformation? (CLO-I, Marks: 7)

**Q4:** In what cases, Accuracy is not a good evaluation measure? Explain with example (CLO-III, Marks: 5)

**Q5:** Explain the role of data scientist? (CLO-I, Marks: 3)

---

**Employee.csv**

| Employee | Title             | Department | Age | Salary | Experience |
|----------|-------------------|------------|-----|--------|------------|
| John     | Software Engineer | IT         | 25  | 45000  | 5          |
| Ali      | Project Manager   | IT         | 40  | 50000  | 4          |
| Khan     | HR Manager        | HR         | 28  | 60000  | 5          |
| Aslam    | QA                | IT         | 25  | 75000  | 3          |
| Amin     | Accountant        | Finance    | 46  | 65000  | 2          |
| Sarah    | Marketing Analyst | Marketing  | 47  | 70000  | 2          |
| Kinza    | HR Intern         | HR         | 20  | 40000  | 1          |

---

**Q6:** For the dataset "Employee.csv", write PETL/Pandas Visualisation code for the following questions keeping the below constraints in mind (CLO-IV, Marks: 11)

**Constraints:**
1. Questions are not linked with one another, you can use original data for each question

**Questions:**
a) Add a new column color, assign red color to IT, green color to HR, blue color to finance and orange color to Marketing. Write maximum 2 line code for this not more. (4)  
b) Draw histogram of Department (1)  
c) Make Lineplot of Age and Experience for different department on one chart. (2)  
d) Create histogram of Age of IT and HR department in one figure (2)  
e) Delete Salary column (2)

---

**Q7:** For the dataset "Employee.csv", write/draw the output of following code snippets: (CLO-IV, Marks: 9)

```python
import seaborn as sns
import pandas
data = pandas.read_csv("Employee.csv")
```

<!-- page 2 -->

a) data["Title"].value_counts() (2)  
b) data["Department"].describe() (2.5)  
c) sns.countplot(data["Department"]) (2)  
d) sns.boxplot(data["Age"], data["Department"]) (2.5)  

---

**Q8: For the following given Transaction Data-set, Generate Rules using Apriori Algorithm. Consider the values as Minimum Support=50% and Minimum Confidence=75% (CLO-V, Marks: 8)**

| Transaction ID | Items Purchased          |
|----------------|--------------------------|
| 1              | Bread, Cheese, Egg, Juice |
| 2              | Bread, Cheese, Juice     |
| 3              | Bread, Milk, Yogurt      |
| 4              | Bread, Juice, Milk       |
| 5              | Cheese, Juice, Milk      |

---

**Q9: Briefly explain the following: (CLO-V, Marks: 12)**  
a) Limitations of Apriori Algorithm (3)  
b) Limitations of Hierarchical Clustering (3)  
c) Formula for making candidate set combinations in Apriori Algorithm (3)  
d) Q0 and Q4 for Age column of "Employee.csv" (3)  

---

**Q10: Find the clusters using HAC (Complete)? Draw the Dendrogram as well? (CLO-V, Marks: 6)**

|       | P1 | P2 | P3 | P4 | P5 |
|-------|----|----|----|----|----|
| P1    | 0  |    |    |    |    |
| P2    | 9  | 0  |    |    |    |
| P3    | 3  | 7  | 0  |    |    |
| P4    | 6  | 5  | 9  | 0  |    |
| P5    | 11 | 10 | 2  | 8  | 0  |
