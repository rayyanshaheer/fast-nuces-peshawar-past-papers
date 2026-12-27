# 2022-sessional-1

Student Name/Roll Number :

National University of Computer and Emerging Sciences  
**CS4043 Advanced Programming**  
Spring 2022 Final Examination  
Time Allowed: 3 Hours  
Instructor: Dr. Omar Usman Khan  

---

**Q1** What is the role of the LD_LIBRARY_PATH environment variable for dynamically linked libraries? At which stage is it used and how is it used?  
(3)

**Q2** Provide one liner answers to these commands of git:  

(a) git commit,  

(b) git branch dev,  

(c) git checkout dev,  

(d) git push,  

(e) git pull,  

(f) git merge dev  
(3)

**Q3** Suppose we have a class called Game whose object is created as `var myGame = Game()`, and scores are later updated as `myGame.score += 10`, `myGame.score -= 3`, etc. etc. Modify the class such that it is able to display a message `updated score is now 10`, or `updated score is now 7`, etc. etc. everytime the value of score changes.  
(4)

```swift
class Game {
    var Score: Int = 0
}
```

**Q4** Consider the following two protocol definitions for a computer and a laptop. Since there is plenty of visual duplication, you can imagine the difficulty it would create when including phones, tablets, etc. to the set of products. Convert the protocol definitions into a single inheritance based protocol scheme comprising of at least two layers. Use this protocol in a class/struct as well.  
(4)

```swift
protocol Computer {
    var price: Double { get set }
    var weight: Int { get set }
    var cpu: String { get set }
    var memory: Int { get set }
    var storage: Int { get set }
}

protocol Laptop {
    var price: Double { get set }
    var weight: Int { get set }
    var cpu: String { get set }
    var memory: Int { get set }
    var storage: Int { get set }
    var screenSize: Int { get set }
}
```

**Q5** A function may be passed any number of image files. E.g. `open("photo.jpg")` or `open("photo1.jpg", "photo2.jpg")`, etc. For this, design a function with variadic parameters.  
(3)

---

**Q6** Design a swift based switch statement for dealing with tuples having format of breed of dog, followed by its age (e.g. `var myDog = ("Alsatian", 4)`). Assuming that all dogs aged above 5 years may be classified as old, your switch statement should only be able to print either `your Alsatian dog is young`, or `your Alsatian dog is old`.  
(3)

**Q7** Swift can make use of a control transfer keyword called `fallthrough`. What is it used for?  
(2)

**Q8** Why are class objects considered to be slower than struct objects?  
(2)

**Q9** The code below has multiple problems which can be easily caught by using memory profilers like valgrind. Identify all of the problems and provide brief two-liner details. In case of memory leaks, provide the type of memory leak in your answer.  
(4)

```c
void f(int *y) {
    int *x = malloc(10*sizeof(int));
    x[10] = 0;
    free(y);
}

int main(int argc, char *argv[]) {
    int n, i;
    int *y = malloc(sizeof(int)*10);
    f(y);
    for (i = 0; i < n; i++);
    free(y);
    return 0;
}
```

1
