# 2023-sessional-2

Student Name/Roll Number :

National University of Computer and Emerging Sciences  
CS3006 Parallel & Distributed Systems  
Sessional II  
Time Allowed: 1 Hour  
Instructor: Dr. Omar Khan

---

**Q1** Explain what a warp is, and why it is needed in GPU programs? (3) (CLO: 2)

**Q2** What is the rationale behind usage of the symbol __global__ when declaring cuda kernel functions? (3) (CLO: 2)

**Q3** What would be required at Position 1 and 2 of the code below to get the output: 11 0 22 0 33 0 44 0 55 0 66 0 77 0 88 0 (5) (CLO: 2)

```cpp
__global__ void myHelloOnGPU(int *array) {
    // Position 1
}
int main() {
    int N = 16;
    int *cpu = (int*)malloc(sizeof(int)*N);
    int *gpu;
    cudaMalloc((void **)&gpu, sizeof(int)*N);
    // Position 2
    cudaMemcpy(cpu, gpu, sizeof(int)*N, cudaMemcpyDeviceToHost);
    for (int i = 0; i < N; i++) {
        printf("%d ", cpu[i]);
    }
}
```

**Q4** A cuda code needs to work on a 1D array of size 24. The cuda kernel is launched using the code below. How will the array elements be accessed from inside the kernel? Construct formulas for this. (5) (CLO: 2)

```cpp
dim3 dimGrid(3, 1, 1);
dim3 dimBlock(2, 4, 1);
myKernel<<<dimGrid, dimBlock>>>();
```

**Q5** Write a CUDA code for performing a 2D transpose of a 4×4 matrix. Mathematically, you would only be needing to perform $B = A^T$. Note: Write Kernel code only. (6) (CLO: 2)

**Q6** What difference does it make if a gpu program is run as 1 block with 8 threads, or 8 blocks with 1 thread? (3) (CLO: 2)

---

Expected Attempt Time: 62 minutes  
Total Paper Marks: 25  
Paper Weightage: 15%
