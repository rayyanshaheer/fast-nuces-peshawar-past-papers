# 2026

Using total_length = 24 and piece_length = 4, write a for loop that prints each piece number from 1 up to the number of pieces returned. Skip piece number 5 (kept aside as a sample swatch) using continue, and stop the loop entirely using break once you reach piece number 7.

**Output:**
```
Piece 1
Piece 2
Piece 3
Piece 4
Piece 6
```

```cpp
int total_length = 24;
int piece_length = 4;
int num_pieces = total_length / piece_length;

for (int i = 1; i <= num_pieces; i++) {
    if (i == 5) {
        continue;
    }
    if (i == 7) {
        break;
    }
    cout << "Piece " << i << endl;
}
```

<!-- page 2 -->

4. Constructs the username and appends the domain @pwr.nu.edu.pk.  
5. Stores the final email address in another single string.  
6. Displays the generated official university email.  

Hint:  
To convert an uppercase campus letter (e.g., 'P') to lowercase ('p'), use the tolower() function from the <ctype.h> library.  
Example:  
```cpp
#include <ctype.h>
char lowercase_letter = tolower('A');    // result: 'a'
```

Sample Output:  
```text
Enter student roll number: [REDACTED]        Enter student roll number: [REDACTED]
Generated University Email: p251234@pwr.nu.edu.pk   Generated University Email: k240099@pwr.nu.edu.pk
```

P3. Missing Positive Integer  
Marks (25) [T.R = 40 M]  

Write a C function that finds the smallest positive integer (greater than 0) that does not appear in a given array of integers.  

You must implement the program with the following requirements:  

1. Declare the following function prototype:  
   - `int find_missing_integer(int *arr, int size);`  

2. The function accepts:  
   - `arr`: pointer to an array of integers  
   - `size`: the number of elements in the array  

3. The function must return the smallest positive integer that is missing from the array.  

4. The function must use pointer notation only when accessing array elements, array indexing (arr[i]) is not allowed.  

Examples:  

| Input Array       | Output |
|-------------------|--------|
| [1, 3, 6, 4, 1, 2] | 5      |
| [1, 2, 3]         | 4      |
| [-1, -3]          | 1      |

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Generative AI (AI4009) Final - Exam  

Date: May 21, 2026  
Course Instructor(s): Dr. Muhammad Tahir  
Total Time (Hrs): 3  
Total Marks: 60  
Total Questions: 8  



Attempt all the questions.  

---

**CLO 1: Explain the foundational principles of generative AI, including Bayesian learning, maximum likelihood estimation, and core neural architectures such as CNNs, RNNs, and LSTMs, with emphasis on their role in generative modeling.**  

---

**Q1: Answer the following questions.**  

a) Consider the architecture of a simple autoencoder for MNIST digit images (28×28=784 input pixels), why is Sigmoid used on the output layer instead of ReLU?  
[2 marks]  

| Layer             | Type    | Number of Neurons | Activation  |  
|-------------------|---------|-------------------|-------------|  
| Input             | --      | 784               | --          |  
| Encoder H1        | Dense   | 256               | ReLU        |  
| Bottleneck (Latent)| Dense  | 32                | ReLU        |  
| Decoder H1        | Dense   | 256               | ReLU        |  
| Output            | Dense   | 784               | Sigmoid     |  

b) Why is reverse diffusion considered more difficult than forward diffusion?  
[2 marks]  

c) An encoder produces three hidden states: $h_1 = 2$, $h_2 = 5$, $h_3 = 10$ whereas at a decoder time step, the attention weights are $\alpha_1 = 0.2$, $\alpha_2 = 0.3$, $\alpha_3 = 0.5$. Calculate the context vector.  
[2 marks]  

d) Why do Transformers require positional encoding?  
[2 marks]  

---

**CLO2: Implement autoregressive models (e.g., PixelCNN, PixelRNN) and latent variable models such as Variational Autoencoders (VAEs) to generate complex data.**  

---

**Q2: Answer the following questions.**  

a) Identify three fundamental differences between a standard autoencoder and a VAE.  
[3 marks]  

b) Diffusion models often predict the added noise rather than reconstructing the clean image directly. Explain why.  
[2 marks]  

c) Explain the purpose of $\alpha$-scheduling in Denoising Diffusion Probabilistic Models.  
[2 marks]  

d) Explain why the reparameterization trick is required in VAEs. Then compute $z$ if: $\mu = 2.0$, $\sigma = 0.5$, $\epsilon = -1.2$ using $z = \mu + \sigma \epsilon$  
[2 + 1 = 3 marks]  

---

Spring 2026  
Department of Computer Science

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Programming Fundamentals  
**(CS1002)**  

**Date:** 23rd Sep 2026  
**Course Instructor(s):** Dr. Hafeez Anwar, Dr. Usman Ali Shah  

**Sessional-I Exam**  
**Total Time (Hrs):** 1  
**Total Marks:** 30  
**Total Questions:** 4  


Do not write below this line.  
**Attempt all the questions. Use of CALCULATOR is NOT ALLOWED.**  

---

## CLO 1: Understand basic problem-solving steps and logic constructs.  

### Q1: Give short answers (FIVE or less lines) to the following questions:  
**[Marks: 2.5 × 4 = 10]**  

a. Differentiate between assembly language and machine language.  

b. What is the role of the `main` function in the execution of a C program? Also provide its typical structure.  

c. Compute and then write down the expected output of the following code snippet?  

```c
int x = 5;
printf("a = %d", x / 6 * 3 + 1);
```  

d. Fill in the blanks inside the `printf()` function calls using appropriate format specifier options and escape sequences to match the expected output. You are NOT allowed to use spaces to achieve the required formatting.  

| Source Code | Expected Output |
|-------------|-----------------|
| `float val = 3.149237;`<br>`printf("val = _____ sq-km____", val);`<br>`printf("val = _____ sq-km____", val);`<br>`printf("val = _____ sq-km____", val);` | `val = 3.1492 sq-km`<br>`val =   3.15 sq-km`<br>`val = 3.1     sq-km` |  

---

## CLO 2: Apply basic programming concepts.  

### Q2: Evaluate the following expression to determine the value finally stored in the variable `x`. It is important to show the steps that result in your final answer.  
**[Marks: 5]**  

```c
int x = 10 % 6 / 5 + 4 < 5 || 2 * sizeof(int) > 6 && 2 / 3;
```  

### Q3: Identify all the mistakes (logical and syntax errors) in the following C program. You are required to ONLY provide a table with the following format.  
**[Marks: 5]**  

| Line No. | Type of Error (Syntax or Logical) | A Brief Explanation of Error | Corrected Line of Code |
|----------|-----------------------------------|------------------------------|------------------------|
|          |                                   |                              |                        |  

Fall 2026  
Department of Computer Science
