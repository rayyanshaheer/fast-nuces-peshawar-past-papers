# rescued-fb

National University of Computer and Emerging Sciences  
Peshawar Campus  

**CLO 3: Apply the basic concepts of Object Oriented Programming (class, object, attributes, data hiding, constructors, destructor, static, constant, object as argument, array of objects) to write C++ programs**  

| Question 2 | 10 Marks | Estimated time 20 Min |  
|------------|----------|-----------------------|  

A software company wants to develop a performance monitoring system in which a manager can check the progress of employees working on different projects. Each employee has private information, including employee ID, name, project name, and percentage of tasks completed. For security reasons, this information cannot be accessed directly by other classes. Create a class to store and initialize the employee's information. Write a C++ program that creates an EmployeeManager class with a member function viewEmployeeProgress() that displays all the employee details and reports whether the employee has completed at least 75% of the assigned tasks. In the main() function, create an employee object with employee ID 101, project name "Website Development", and progress 80%, then use a manager object to display the employee's information and progress status. You are not allowed to use inheritance.  

**CLO4: Use the concepts of operator overloading, inheritance, aggregation, friend function, virtual function and polymorphism to write C++ programs.**  

| Question 3 | 5+5+5+5=20 Marks | Estimated time 20 Min |  
|------------|------------------|-----------------------|  

A university is developing a system to manage faculty members and research students working on research projects. The system stores common information about each person, including their ID and name. Faculty members have additional information, including their designation and monthly salary, while students have a degree program and research progress percentage. A research assistant performs both faculty-related and student-related roles and also has a research project title and weekly working hours.  

Write a C++ program to implement this system using an appropriate inheritance structure. Use parameterized constructors to initialize all data members. Implement a member function displayDetails() to display the person's ID, name, designation, monthly salary, degree program, research progress, project title, and weekly working hours. Also, implement a member function checkProgress() that displays "Research Progress Satisfactory" if the research progress is at least 80%; otherwise, it displays "Research Progress Needs Improvement". Ensure that the common information of a person is not duplicated when creating an object of the ResearchAssistant class.
