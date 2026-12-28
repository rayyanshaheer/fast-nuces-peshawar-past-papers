# quiz

Peshawar Campus

---

**CLO 3: Apply fundamental software design and architecture to develop a structured software solution.**

---

**Q3: A developer is building an online shopping application using MVC architecture.** [Marks 10]

a) Explain the responsibilities of Model, View, and Controller.

b) When a user places an order, explain how these three components interact.

c) Why does MVC separate the user interface from business logic?

---

**Q4: Consider the given case study:** [Marks 20]

The Online Food Ordering System allows customers to order food from restaurants via a web or mobile application. It enables restaurants to manage their menus, track orders, and update order status, while customers can place orders, make payments, and track delivery status.

**Use Cases:**

| Use Case Name       | Actor       | Description                                                                 |
|---------------------|-------------|-----------------------------------------------------------------------------|
| Register Customer   | Admin       | Admin registers a new customer in the system.                               |
| Add Menu Item       | Restaurant  | Restaurant adds a new food item to the menu.                                |
| Place Order         | Customer    | Customer selects items from the menu and places an order.                   |
| Process Payment     | Customer    | Customer pays for the order online.                                         |
| Update Order Status | Restaurant  | Restaurant updates the status of the order (Preparing, Ready, Delivered).   |
| Track Order         | Customer    | Customer tracks the status of their placed order.                           |

**Activity Diagram / Activities**

| Activity           | Activities                                                                                                                               |
|--------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| Place Order        | a) Customer logs into the system.<br>b) Customer browses restaurant menu.<br>c) Customer selects food items and adds them to the cart.<br>d) Customer confirms order.<br>e) System validates availability and generates order record.<br>f) Confirmation message is displayed to the customer. |
| Process Payment    | a) Customer selects payment method.<br>b) System processes payment.<br>c) System updates order status to "Paid."<br>d) Payment receipt is generated and sent to the customer. |

---

Fall 2026  
Department of Computer Science
