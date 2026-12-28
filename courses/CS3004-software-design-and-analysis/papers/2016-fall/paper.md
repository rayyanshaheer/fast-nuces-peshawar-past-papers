# 2016-fall

National University  
of Computer & Emerging Sciences, Peshawar Campus  

**Program:** CS  
**Semester:** Fall - 2016  
**Exam:** Lab Exam  
**Course:** Object Oriented Analysis & Design Lab - A  
**Total Marks:** 45  
**Weight:** 40%  
**Time Allowed:** 2 hours  
**Date:** Dec 7, 2016  
**Instructor:** Waqas Ali  

**NOTE:** Attempt all questions.  

---

**Q1: Write java code for the following diagram:**  
**(13 Marks)**  


![Social media UML class diagram showing classes: User, Account, Administrator, Registration, Profile, Announcement, Message, Comment with attributes, methods, and relationships](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
classDiagram
    class User {
        +user_id: String
        +user_name: String
        +user_password: String
        +email: String
        +verify_email_address()
    }

    class Account {
        +account_id: String
        +user_name: String
        +account_id: String
        +set_profile(first_name)
        +upload_profile_picture()
        +post_message(message)
    }

    class Administrator {
        +delete_account(account_id)
        +account(account_id)
    }

    class Registration {
        +first_name: String
        +last_name: String
        +user_name: String
        +password: String
        +email: String
        +verify_email_address()
    }

    class Profile {
        +first_name: String
        +last_name: String
        +dob: String
        +status: String
        +picture: Image
        +send_friend_request(account_id)
    }

    class Announcement {
        +announcement_message: String
        +time_stamp: String
        +edit_announcement()
        +delete_announcement()
    }

    class Message {
        +recipient: String
        +subject: String
        +message_content: String
        +send_message(account_id)
        +delete_message(account_id)
    }

    class Comment {
        +comment_content: String
    }

    User <|-- Account
    Administrator <|-- Account
    Account "1" --> "1" Registration : creates
    Account "1" --> "1" Profile : owns
    Administrator "1" --> "*" Announcement : posts
    Account "1" --> "*" Message : sends
    Account "1" --> "*" Comment : posts
```

- The diagram shows inheritance (`<|--`) from `User` to `Account` and `Administrator` to `Account`.
- Relationships include: `Account` creates `Registration`, owns `Profile`, posts `Announcement` (via Administrator), sends `Message`, and posts `Comment`.
- Multiplicities are shown as `1` to `*` where applicable (e.g., one Administrator posts many Announcements).

</details>
  

**Figure 1: Social media**  

---

**1. Implement each of the classes in java with proper relationships as shown in Figure 1.**  
**(15 Marks)**  

**2. Implement the method `verify_email_address()` present in the class `Registration`, this method should be used to verify the email address to check if it is a valid email address or not. e.g. if a person enters abc123.com as an email address then it should be considered an invalid email address. If the email is incorrect the method should throw an `InvalidEmailException` (a user defined exception written by you). A message should be shown to the user to inform him about the error. Use the following rules to validate the email address.**  
**(18 Marks)**  

a. Alphabets, numbers allowed before @, the only two special characters allowed are . (full stop) and - (minus/dash).  

b. Only gmail.com, hotmail.com, live.com and yahoo.com allowed after @.  

---

Object Oriented Analysis & Design
