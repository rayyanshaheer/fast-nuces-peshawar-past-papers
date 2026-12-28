# 2026-spring-final

# National University of Computer and Emerging Sciences
Peshawar Campus

If a blockage is predicted, the system moves to broadcasting. It creates a message that includes the predicted blockage location, how long it might last and any alternative route recommendations. This message is sent to all ships within 20 nautical miles of the strait using VHF and satellite links. If no blockage is predicted, no broadcast is sent, but the system still logs an "all clear" status internally. After finishing either action, the system waits for the next five-minute sensor cycle and repeats everything from the beginning. Return question paper. Your task is to draw exactly one UML activity diagram that represents the complete workflow described above to help your team understand the activities in a system. Do not add anything that is not explicitly stated in this description.  
[10 marks]

---

**CLO # 3**

**Q3:** As a software designer you are designing a vehicle manufacturing system that currently supports Car and Truck. Each vehicle must be able to provide its own way of calculating how far it can travel on a full tank or charge. For example, a Car calculates its distance as fuel tank capacity multiplied by 15 km per liter, while a Truck calculates its distance as fuel tank capacity multiplied by 8 km per liter. The company now plans to introduce ElectricCar and HybridTruck, each with a completely different calculation method. The existing system uses a single utility method with if-else or instanceof checks to determine the range, but this approach is no longer allowed. The requirement is that every vehicle type must define its own calculation method, and the client code should simply call vehicle.calculateRange() without needing to know the specific type. Adding new vehicle types should not require changing any of the existing code. Write the complete Java code for the refactored solution, also write name of approach that you used in code.  
[10 marks]

---

**CLO # 3**

**Q4:** As a software engineer are developing a Corruption Detection System for a government purchase committee. The committee is responsible for approving large-scale procurement contracts. Multiple departments (Finance, Technical, Audit, and Legal) can raise flags when they suspect irregularities such as overpricing, bid rigging, favoritism, or missing documentation. The system must maintain a single, centralized Suspicion Log that records every corruption flag raised by any department. This log is critical because: It ensures all suspicion records are stored in one place for the anti-corruption agency to review. It prevents different departments from creating separate logs that could be tampered with or hidden. It provides a unified timeline of all flags raised, sorted by timestamp. The system has the following requirements: 1. Only one instance of the Suspicion Log can exist throughout the application's lifecycle. If any department tries to create a new log, they must receive the existing instance. 2. The log must support the following operations: `raiseFlag(departmentName, contractId, suspicionReason)`; adds a new entry with current timestamp, `getAllFlags()`; returns all recorded flags, `clearLog()`; clears all entries (used when investigation is complete). 3. The log should be created only when the first flag is raised, not at the start of the application. Write the complete Java code for the SuspicionLog class following the singleton design pattern. Include all three methods described above. Also write a short example showing how the Finance department and Audit department would each get access to the same log instance. Do not explain the pattern or you're reasoning in words; only provide the code.  
[10 marks]

---

**CLO # 3**

**Q5:** Give relevant answers to the following questions.  
[15 marks]

A) Why do we need to describe alternate flow in use case specification?  
B) Differentiate between concrete class and non-concrete classes in java? Name non concrete classes in java?  
C) How do we achieve multiple inheritance in Java?  
D) The Russian doll analogy is related to which design pattern.  
E) Why it is emphasized to use standard notations in UML diagram while representing software design

---

Spring 2026  
Department of Computer Science
