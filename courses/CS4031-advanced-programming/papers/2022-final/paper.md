# 2022-final

Student Name/Roll Number :

---

Q10 Compiling the following C based code files using gcc main.cpp leads to a redefinition error. Fix it by using Conditional Pre-Processor compilation directives. (3)

```cpp
// file main.cpp
#include "myHeader1.h"
#include "myHeader2.h"

int main() {
    return 0;
}

// file myHeader1.h
#include "myHeader2.h"

struct MyHeader1Struct {
    int x;
    struct myHeader2Struct y;
};

// file myHeader2.h
struct MyHeader2Struct {
    int x;
};
```

Q11 Many programming languages use certain keywords such as null (case: c/c++/java), nil (case: swift), or none (case: python). Are all these equivalent concepts? Describe. (3)

Q12 In Swift, what is the following code doing? (3)

```swift
var tireSize = car?.tires?.tireSize
```

Q13 Design patterns, although used widely in the industry, also faces some criticism. Describe the reasons. (2)

Q14 What is the Class Explosion problem associated with the Bridge Design Pattern? Describe with the help of an example scenario. (4)

Q15 A software is designed to be compiled using make, unit tested using make tests, and deployed using make install. Fit these commands into the Jenkins pipeline domain specific language. (4)

Q16 The Jenkins architecture is built using the architectural pattern of Model View Controller (MVC). Describe the Jenkins architecture with the help of the MVC pattern. (4)

---

Expected Attempt Time: 142 minutes  
Total Paper Marks: 51  
Paper Weightage: 50%

2
