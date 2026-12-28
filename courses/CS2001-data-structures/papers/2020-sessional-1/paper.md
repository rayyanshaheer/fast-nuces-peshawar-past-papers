# 2020-sessional-1

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS(CS)  
**Semester:** Spring-2020  
**Time Allowed:** 01 hour  
**Course:** CS218– Data Structures  
**Examination:** Sessional-I  
**Total Marks:** 20  
**Weightage:** 15  
**Date:** 24/02/2020  
**Instructor Name:** Waqas Ali  

---

**NOTE:** Attempt all questions.

---

**1.** Given a singly linked list, write a `SplitList()` function that splits the linked list into two sublists. One for the front half, and one for the back half. If the number of elements is odd, the extra element should go in the front list.

For Example: Splitting the list {2, 3, 5, 7, 11} should yield the two lists {2, 3, 5} and {7, 11}.  
(5)

**2.** Write a `Reverse()` function that reverses a doubly linked list by rearranging all the previous and next pointers and the head pointer. Ideally, `Reverse()` should only need to make one pass of the list. (Note: You need to change the position of the entire node in the list not only the data portion).  
(5)

**3.** Write a `RemoveDuplicates()` function which takes a doubly linked list sorted in increasing order and deletes any duplicate nodes from the list. Ideally, the list should only be traversed once. (Note: You do not have to sort the list yourself, consider the list is sorted beforehand).  
(5)

**4.** A function that deletes all the nodes in a circular linked list is given below:

```cpp
void deleteList()
{
    if(head == NULL)
        return;

    node* temp = head;
    do
    {
        temp = temp->next;
        delete temp;
    }while(temp != head);

    head = NULL;
    len = 0;
}
```

What is the problem in the code? Identify the problem, mention it, and then fix it. Write the correct code.  
(5)
