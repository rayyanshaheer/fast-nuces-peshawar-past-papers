# 2026-spring-sessional-2

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Generative AI (AI4009)  
**Sessional II-Exam**  

Date: April 13, 2026  
Course Instructor(s): Dr. Muhammad Tahir  
Total Time (Hrs): 1  
Total Marks: 30  
Total Questions: 4  



Attempt all the questions.  

---

**CLO2: Implement autoregressive models (e.g., PixelCNN, PixelRNN) and latent variable models such as Variational Autoencoders (VAEs) to generate complex data.**

---

**Q1: Consider a Transformer model using multi-head attention.**

The model embedding size is:  
$$ d_{\text{model}} = 4 $$

and the number of attention heads is:  
$$ h = 2 $$

The input sequence has 2 tokens with embeddings:  
$$ X = \begin{bmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \end{bmatrix} $$

Assume the projection matrices for Head 1 are:  
$$ W_Q = \begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 0 \\ 0 & 1 \end{bmatrix}, \quad W_K = \begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 0 \\ 0 & 1 \end{bmatrix}, \quad W_V = \begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 0 \\ 0 & 1 \end{bmatrix} $$

---

**Answer the following:**

a) Determine the dimension of $Q, K, V$ per head.  
[2 marks]

b) Compute the Query matrix $Q$ for Head 1.  
[4 marks]

c) Compute the attention scores $QK^T$.  
[2 marks]

d) Apply the scaling factor $1/\sqrt{d_k}$.  
[1 mark]

e) Compute the final attention output for Head 1.  
[3 marks]

f) How would you interpret the final output?  
[1 mark]

---

**CLO2: Implement autoregressive models (e.g., PixelCNN, PixelRNN) and latent variable models such as Variational Autoencoders (VAEs) to generate complex data.**

**Q2: What is Internal Covariate Shift in deep neural networks? Explain how Batch Normalization helps reduce this problem.**  
[5 marks]

---

Spring 2026  
Department of Computer Science
