# 2026-spring-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

| Part C: | Part D: |
|---------|---------|

| ```cpp
int* process(int* arr, int size) {
    int count = 0;
    for(int i = 0; i < size; i++) {
        if(arr[i] % 2 == 0)
            count++;
    }
    int* result = new int[count];
    int index = 0;
    for(int i = 0; i < size; i++) {
        if(arr[i] % 2 == 0)
            result[index++] = arr[i];
    }
    return result;
}
int main() {
    int data[] = {5, 8, 11, 14, 17, 20, 23, 26};
    int* filtered = process(data, 8);

    for(int i = 0; i < 4; i++)
        cout << filtered[i] << " ";
    return 0;
}
``` | ```cpp
void flip(int* x, int* y, int* &z) {
    z = y;
    y = x;
    *x = 200;
}
int main() {
    int i = 10;
    int j = 20;
    int* p = &j;
    flip(&i, &j, p);
    cout << "i is =" << i << endl;
    cout << "j is =" << j << endl;
    cout << "p is =" << --(*p) << endl;
}
``` |

| Question 2 | 2.5 + 5 + 2.5 = 10 Marks | Estimated time 15 Min |
|------------|----------------------------|-------------------------|
| Write a C++ program that dynamically allocates a 2D boolean array based on user-provided dimensions (rows and columns), initializes all elements to false, and presents a menu with three options using a switch statement: option 1 allows the user to toggle a value (0 to 1 and 1 to 0) at specified row and column indices, option 2 displays the current array contents as 0s and 1s, and option 3 exits the program after properly deallocating all dynamically allocated memory and preventing dangling pointers. Here is the sample user interaction with the program: Enter number of rows: 2 Enter number of columns: 3 === MENU === 1. Toggle a value 2. Display array 3. Exit Choice: 2 Current Array: 0 0 0 0 0 0 Choice: 1 Enter row (1-2): 1 Enter column (1-3): 2 Value toggled successfully! Choice: 3 Exiting program... | | |

| Question 3 | 5 + 2.5 + 2.5 + 2.5 + 2.5 = 15 Marks | Estimated time 20 Min |
|------------|------------------------------------------|-------------------------|
| A software company wants to develop a system to maintain the employment records of its staff members, including their personal information and residential details. For this purpose, you are required to use structures only. The main structure, named Employee, should contain Employee ID, Name, Age, and Salary. Each employee also has an Address, which includes Country and Region information, where Region further contains Region Name and City. 1) The company management requires that the program dynamically allocate memory to store the records of 200 employees in the form of an array. 2) The system should take input for all employee records from the user, 3) then count and display how many employees belong to the city "Karachi." 4) Finally, the program must ensure that all dynamically allocated memory is properly released before termination. Only structures are allowed; | | |

Spring 2026 Department of Computer Science Page 2 of 2
