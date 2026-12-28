# 2026-spring-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

Object Oriented Programming (CL1004)  
Date: 12/05/2026  
Course Instructor(s): Mr. Zakiia Bacha  

Final Exam Spring-26  
Total Time (Hrs): 3  
Total Marks: 50  
Total Questions: 5  

Attempt all the questions.

---

**Q1:** Write a C++ program for a Hospital Management System where each patient admission must contain exactly one medical record. Create a `MedicalRecord` class that stores disease name, number of days, room charges per day, and treatment cost, along with a function to calculate the total bill. Then create a `PatientAdmission` class that stores admission ID, patient name, and admission date, and internally contains a `MedicalRecord` object as part of the patient admission details. The program should accept input for three patients and display their complete details along with the calculated total charges.  
[10 marks]

**Note:** You should use the appropriate type of association according to the given scenario.

**Input:**
```
Enter Details for Patient 1
Enter Admission ID: 101
Enter Patient Name: Ali Khan
Enter Admission Date: 12-05-2026
Enter Disease Name: Dengue
Enter Number of Days: 5
Enter Room Charges per Day: 2000
Enter Treatment Cost: 15000
```

**Output:**
```
Patient Records
Admission ID:     101
Patient Name:     Ali Khan
Admission Date:   12-05-2026
Disease Name:     Dengue
Number of Days:   5
Room Charges Per Day: 2000
Treatment Cost:   15000
Total Bill:       25000
```

---

**Q2:** Write a C++ program for a user registration and logout system. Create a class `User` with properties such as user ID, username, and email. Use a static variable to keep track of the total number of registered users. In the constructor, handle user registration and increase the static user count only if the email contains "@gmail.com". If the email is not valid, show an error message and do not register the user or increase the count. Also provide a `logout()` function that decreases the user count when a user logs out. Moreover, include a static function to show the current number of registered users at any time. In the

Department of Computer Science
