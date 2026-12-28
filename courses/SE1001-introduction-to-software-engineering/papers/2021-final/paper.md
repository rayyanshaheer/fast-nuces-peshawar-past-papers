# 2021-final

Q2 Analyze the following code in terms of reusability and maintainability. [10]

- Note: You’ll be awarded 3 points for the identification of the problem in the code (in terms of reusability and maintainability), 3 points for providing a solution, and 4 points for code reconstruction.

- Specification: Suppose an insurance company offers different plans (i.e. domestic, commercial, and institutional) to their customers. Each plan has a different interest rate.

```text
public abstract class Plan {
    protected double interest_rate;
    abstract void getRate();
    public void calculateInterest(int units) {
        System.out.println(units * interest_rate);
    }
}
//*******************************
public class CommercialPlan extends Plan {
    public void getRate() {
        interest_rate = 5.50;
    }
}
//*******************************
public class DomesticPlan extends Plan {
    public void getRate() {
        interest_rate = 2.50;
    }
}
//*******************************
public class InstitutionalPlan extends Plan {
    public void getRate() {
        interest_rate = 3.50;
    }
}
//*******************************
import java.util.Scanner;
public class Insurance {
    public static void main(String[] args) {
        int choice, amount;
        Scanner input = new Scanner(System.in);
        System.out.println("Please Enter your choice: ");
        System.out.println("Enter 1 for Commercial-Plan ");
        System.out.println("Enter 2 for Domestic-Plan ");
        System.out.println("Enter 3 for Institutional-Plan ");
        choice = input.nextInt();
        System.out.println("Enter Amount to invest ");
        amount = input.nextInt();
        if (choice == 1) {
            CommercialPlan Cobj = new CommercialPlan();
            Cobj.getRate();
            Cobj.calculateInterest(amount);
        } else if (choice == 2) {
            DomesticPlan Dobj = new DomesticPlan();
            Dobj.getRate();
            Dobj.calculateInterest(amount);
        } else if (choice == 3) {
            InstitutionalPlan Iobj = new InstitutionalPlan();
            Iobj.getRate();
            Iobj.calculateInterest(amount);
        } else {
            System.out.print("Invalid Choice ");
        }
    }
}
```

Q3: What do you understand by the term software complexity? Suppose an online shopping system has 5 components A, B, C, D, and E with the following data given below in the table. What would be the total complexity factor in a system and how many components can be considered complex components? [8]

| # of components | # of operations | Direct Consumer Calls to this Component | Indirect Consumer Calls to this Component | Consumer Calls to other Components by this Component |
|-----------------|-----------------|-----------------------------------------|-------------------------------------------|------------------------------------------------------|
| A               | 3               | 1                                       | 1                                         | 0                                                    |
| B               | 2               | 0                                       | 0                                         | 1                                                    |
| C               | 3               | 1                                       | 0                                         | 2                                                    |
| D               | 2               | 1                                       | 0                                         | 0                                                    |
| E               | 3               | 1                                       | 0                                         | 1                                                    |

<!-- page 2 -->

Q4: Specification: The basic cost of an insurance premium for drivers is $500, however, this premium can increase or decrease depending on four factors i.e (age, gender, marital status, and a number of penalty points). Drivers that are below the age of 25, male and single face an additional premium increase of $1500. If a driver outside of this bracket is married or female, their premium reduces by $200, and if they are aged between 46 and 65 then their premium goes down by $100. Regardless of their status, a driver will be charged an extra $20 for each penalty point they have up to a maximum of 5. An entry of 0 is made for drivers with no penalty points.

```text
1. int CarIns (int age, char gender, Boolean married, int points)
   {
2.     Premium = 500;
3.     If ( (age<25) && (gender == 'M') && (!married) ) 
   {
4.         Premium += 1500;
   }
5.     else {
6.         if ( married || gender == 'F' )
   {
7.             Premium -= 200;
   }
8.         if ( (age >45) && (age<65) )
   {
9.             Premium -= 100;
   }
   }
10.    If (points > 5)
   {
11.        Points=5;
   }
12.    Premium = Premium + points *20;
13.    return Premium;
   }
```

For a car insurance premium process program, draw a Control Flow Graph (CFG). By using this, justify how you would derive test cases for the following White Box Testing methods. [10]

- Branch Testing
- Statement Testing

Q5 Scenario: Let’s consider an n-tier architecture, in which the User Interface (UI) uses the BusinessLogic layer to apply business rules to the data such as data validation. The UI class depends on the DataAccess class which retrieves or saves the data to the underlying database. This is a simple n-tier architecture design.


![Diagram showing three boxes: UI → BusinessLogic → DataAccess, with arrows indicating dependencies](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    UI --> BusinessLogic
    BusinessLogic --> DataAccess
    UI --> DataAccess
    DataAccess --> BusinessLogic
    BusinessLogic --> UI
```

- The diagram shows a three-tier architecture with bidirectional dependencies between UI and BusinessLogic, and between BusinessLogic and DataAccess.
- Additionally, there is a direct dependency from UI to DataAccess, bypassing BusinessLogic.
- All components are represented as rectangular boxes with textured fill.

</details>

<!-- page 3 -->

In the given scenario, it can be observed that the classes are tightly coupled. By using Factory Design Pattern we can delegate the control to a class named "FactoryClass" to achieve loose coupling between Data Access and other classes as shown in the code given below. This is the first step towards achieving a loosely coupled design.

```java
public class DataAccess {
    private int d_Account, d_Amount;
    public void saveData(int d_acc, int d_amnt) {
        d_Account = d_acc;
        d_Amount = d_amnt;
    }
    public int getData() {
        return d_Amount;
    }
}

//*******************************
public class FactoryClass {
    public DataAccess GetDataAccessObj() {
        return new DataAccess();
    }
}

//*******************************
public class BusinessLogic {
    private int account_no, amount;
    public boolean validate(int account, int unit) {
        account_no = account;
        amount = unit;
        // Amount should be greater than 500
        if (amount > 500) {
            return true;
        } else {
            return false;
        }
    }
}
```

```java
import java.util.Scanner;
public class UserApplication {
    public static void main(String[] args) {
        int acc_no, deposit;
        Scanner input = new Scanner(System.in);
        System.out.println("Enter your account # ");
        acc_no = input.nextInt();
        System.out.println("Enter amount to deposit: ");
        deposit = input.nextInt();

        // Creating Object of BusinessLogic class for Validation
        //*******************************
        BusinessLogic obj1 = new BusinessLogic();
        boolean rez = obj1.validate(acc_no, deposit);
        if (rez == true) {
            // Delegation
            // Calling FactoryClass to return an object of DataAccess class.
            //*******************************
            FactoryClass fact = new FactoryClass();
            DataAccess dataaccess = fact.GetDataAccessObj();
            dataaccess.saveData(acc_no, deposit);
            System.out.println(dataaccess.getData());
        } else {
            System.out.println("Please Deposit Amount greater than 500");
        }
    }
}
```

- However, we still can improve the code by using the Dependency Inversion Principle. Here in the Factory Class, we can inject dependencies so that in the future we can add more classes in the Data Access layer. Your task is to apply DIP to improve the quality of a code [6].
