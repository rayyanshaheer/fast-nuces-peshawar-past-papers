# 2022-final

# Architectural Design

**Marks: [25]** **Time: [40 mins]**

## Question # 3:

a. Discuss blackboard architectural style. How is it different from the repository architectural style [5].

b. Consider the online shopping system given in Q # 2. The functional requirements are already identified in part c of Q # 2. The Non-Functional Requirements (NFR’s) of the system are *performance*, *scalability*, and *reliability*. Design a system for online shopping with a microservices architectural style. Your architecture should reflect design strategies according to the NFR’s mentioned above. Write a few lines about your design strategy for achieving those above-mentioned quality attributes [10].

c. Describe your architecture with a process view and viewpoint [5].

d. Give me scenarios under which you would test the performance, scalability, and reliability of the system [5].

---

# Quality Engineering

**Marks: [15]** **Time: [20 mins]**

## Question # 4:

### Uber’s Cab Service:

Uber is a location-based convenient, inexpensive and safe cab service where you can hire a private driver to pick you up & take you to your destination with the tap of a button on any smartphone device. To start using Uber as a passenger you must first **signup** to create an account. After registering you can easily see how much any ride will cost by using the **Uber estimate feature**. Once you are logged in, the next step will be to set up your preferred payment methods such as a **valid credit card** or by linking your **PayPal account** or cash on reaching your destination. On booking a ride, a nearby driver-partner accepts your request, your app displays an estimated time of arrival for the driver-partner heading to your **pickup location**. Your app notifies you when the driver-partner is about to arrive.

### Consider the given hypothetical Uber’s Architecture in which user requests are sent to the server through an API gateway. The gateway also acts as a load balancer. A Stateful replication strategy can be observed in an architectural diagram given below. All the features such as passenger management, billing, notification features, payments, trip management, and driver management were composed within a single framework (monolithic way).


![Architectural diagram showing CAR and RIDER (SUPPLY and DEMAND) connecting to API Gateway/Load Balancer, which routes to Server-1 and Server-2. Each server contains Passenger Management, Billing Management, and Trip Management modules. Stateful Replication is indicated between servers. Handwritten note: "Stateful contain info of client" is visible near the load balancer.](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    CAR[CAR] -->|SUPPLY| APIGW
    RIDER[RIDER] -->|DEMAND| APIGW
    APIGW[API Gateway\nLoad Balancer] --> Server1
    APIGW --> Server2
    Server1[Server-1] -->|Stateful Replication| Server2
    Server2 -->|Stateful Replication| Server1
    Server1 --> PM1[Passenger Management]
    Server1 --> BM1[Billing Management]
    Server1 --> TM1[Trip Management]
    Server2 --> PM2[Passenger Management]
    Server2 --> BM2[Billing Management]
    Server2 --> TM2[Trip Management]
```

- The diagram shows a client-facing API Gateway/Load Balancer routing requests from supply (CAR) and demand (RIDER) to two backend servers (Server-1 and Server-2).
- Each server hosts three microservices: Passenger Management, Billing Management, and Trip Management.
- Stateful replication is shown between Server-1 and Server-2, indicating synchronized state across nodes.
- Handwritten note "Stateful contain info of client" is ignored per instructions.

</details>


a. Analyze the architecture of Uber in terms of quality attributes. How do you see the given hypothetical Uber’s architecture in the context of scalability, reliability, and maintainability? [5]

b. Give me a few scenarios under which the system is likely to be failed [5].

c. Suggest some strategies to improve the architecture [5].

---

Software Engineering (CS3009)

<!-- page 2 -->

# Software Testing

**Question #5:**  
**Marks: [20]** **Time: [20 mins]**

a. Differentiate between black box and white box testing [5].  

b. “Some non-functional requirements cannot be tested without using software testing tools”. Comment on this statement and justify with an example [5].  

c. Consider a program to multiply and divide two numbers. The inputs may be two valid integers (say a and b) in the range of zero to hundred [10].  

    - Draw an activity diagram of the program.  
    - Develop the Decision Table and generate Test Cases by using an activity diagram.

---

# Testing with JUnit

**Question #6:**  
**Marks: [20]** **Time: [40 mins]**

## Flight Management System

Consider the scenario of the Flight Management System in which the system has to maintain a policy regarding adding passengers to the flights. Flights may be of different types i.e. **Economy** and **Business flights**. Both VIP passengers and regular customers may be added to economy flights, but only VIP passengers may be added to business flights. Consider the activity diagram given below for your reference.


![Activity diagram for Flight Management System showing decision points: "Is flight economy?" and "Is passenger VIP?", with actions "Approve Request" or "Reject Request" based on conditions](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A([Start]) --> B["Add passengers to the flight"]
    B --> C{Is flight economy?}
    C -->|Yes| D["Approve Request"]
    C -->|No| E{Is passenger VIP?}
    E -->|Yes| F["Approve Request"]
    E -->|No| G["Reject Request"]
    D --> H
    F --> H
    G --> H
    H --> I([End])
```

- The diagram starts with a solid black circle (start node) and ends with a solid black circle inside a circle (end node).
- All decision nodes are diamonds, and action nodes are rounded rectangles.
- The flow merges at a horizontal bar before reaching the end node.

</details>


---

Software Engineering (CS3009)  
3

<!-- page 3 -->

Consider the following code snippet which is developed in java according to the activity diagram of the flight management system:

```java
public class Passenger {
    private String name;
    private boolean vip;
    public Passenger(String name, boolean vip) {
        this.name = name;
        this.vip = vip;
    }
    public String getName() {
        return name;
    }
    public boolean isVip() {
        return vip;
    }
}

public class Flight {
    private String id;
    private Passenger passenger;
    private static String flightType;

    public void setFlight(String id, String flightType) {
        this.id = id;
        this.flightType = flightType;
    }

    // Function
    public String addPassengerToFlight(Passenger passenger) {
        if(flightType.equals("Economy")) {
            // Approve Request
            String result = "Passenger added to Economy Class";
            System.out.println(result);
            return result;
        } else {
            this.passenger = passenger;
            if(passenger.isVip() == true) {
                // Approve Request
                String result = "Passenger added to Business Class";
                System.out.println(result);
                return result;
            } else {
                // Reject Request
                String result = "Flight is reserved for VIP passengers";
                System.out.println(result);
                return result;
            } // end of inner else
        } // end of outer else
    } // end of addPassengerToFlight function
} // end of class Flight

import java.util.Scanner;
public class Airport {
    public static void main(String[] args) {
        // Setting up Flights
        Scanner input = new Scanner(System.in);
        System.out.println("Choose Flight type to proceed with");
        System.out.println("Economy / Business");
        String flighttype = input.nextLine();
        Flight flight = new Flight();
        flight.setFlight("1", flighttype);
        //*******************************
        // Creating Passenger
        System.out.println("Enter Passenger's Name");
        String name = input.nextLine();
        System.out.println("Is Passenger VIP?");
        System.out.println("true / false");
        Boolean status = input.nextBoolean();
        Passenger passenger = new Passenger(name, status);
        //Adding Passenger to the Flight
        Flight add_psngr = new Flight();
        String expected_result = add_psngr.addPassengerToFlight(passenger);
    }
}
```

Software Engineering (CS3009)  
4

<!-- page 4 -->

The output of the program for the following inputs is shown below:

| Choose Flight type to proceed with Economy / Business Economy <-- input Enter Passenger's Name Ali <-- input Is Passenger VIP? true / false true <-- input Passenger added to Economy Class <-- output | Choose Flight type to proceed with Economy / Business Economy <-- input Enter Passenger's Name Ahmad <-- input Is Passenger VIP? true / false false <-- input Passenger added to Economy Class <-- output | Choose Flight type to proceed with Economy / Business Business <-- input Enter Passenger's Name Asad <-- input Is Passenger VIP? true / false false <-- input Flight is reserved for VIP passengers <-- output |
|---|---|---|

a. Your task is to write all possible test cases in JUnit with the following constraints [20].

- Use Parametrized Test
- Apply your test cases by reading them from a CSV file.

GOOD LUCK!

Software Engineering (CS3009) 5
