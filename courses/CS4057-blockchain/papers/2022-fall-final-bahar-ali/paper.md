# 2022-fall-final

# National University
of Computer & Emerging Sciences Peshawar Campus

**Program:**  
**Semester:** Fall-2022  
**Time Allowed:** 03 hour  
**Course:** 4049-Blockchain and Cryptocurrency  

**Examination:** Final  
**Total Marks:** 80 **Weightage:** 50  
**Date:**  
**Instructor Name:** Dr. Bahar Ali  

---

**NOTE:** Attempt all questions.

---

## Q 1.  
Explain, how the consensus protocol used in a blockchain network helps to resolve the **Competing Chain Problem** and ensures that only one valid version of the blockchain is accepted by all participants.  
[CLO1] (06 Marks)

## Q 2.  
Discuss UTXOs, how do UTXOs enable the transfer of cryptocurrency from one wallet to another in a blockchain network, and why UTXOs are an important component of the transaction process.  
[CLO1] (06 Marks)

## Q 3.  
Write a Solidity contract that includes **four variables**: one private, one internal, one public, and one external. Then, demonstrate the visibility of all four attributes in Solidity using code to declare an attribute as private, internal, external, or public. For example, to declare the visibility of a public variable, use solidity code and access the variable within the contract, from a derived contract, and from another contract.  
[CLO2] (12 Marks)

## Q 4.  
Write a contract in Solidity that stores a mapping of teachers to their subjects, and each subject are further mapped to students registered in it. The contract has one setter function with the name `setValues()` used to store the records in the form given below. Further, the contact has two getter functions `getRegisteredStudents()` and `getRegisteredStudentAtIndex()`. The method `getRegisteredStudents()` returns a list of students registered in a particular subject of a given teacher. The `getRegisteredStudentAtIndex()` method returns a student at a given index registered in a particular subject of a given teacher.  
[CLO2] (15 Marks)

```json
{
  "TeacherAddress1": {
    "SubjectID1": ["Alice", "Marry", "Bob"],
    "SubjectID2": ["Ali", "Qasim", "Hayat"]
  },
  "TeacherAddress2": {
    "SubjectID1": ["Ali", "Marry", "Bob"],
    "SubjectID2": ["Ali", "Qasim", "Alice"]
  }
}
```
