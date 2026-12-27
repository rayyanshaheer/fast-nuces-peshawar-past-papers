# 2021-final

Student Name/Roll Number :

National University of Computer and Emerging Sciences  
**CS3006 Parallel & Distributed Systems**  
Fall 2021 Final Examination  
Time Allowed: 3 Hours  
Instructor: Dr. Omar Usman Khan  

---

**Q1** What are the different V characteristics of Big Data. (3)  

**Q2** Diagrammatically construct the complete Map/Reduce execution model for Hadoop framework. (5)  

**Q3** Describe Moore’s Law? What do you think may become of it in the future (be brief). (3)  

**Q4** Explain what a warp is, and why it is needed in GPU programs? (4)  

**Q5** How does the nvcc compiler differentiate between CPU code and GPU code? (2)  

**Q6** What would be required at Position 1 and 2 of the code below to get the output: 3 2 1 0 3 2 1 0 3 2 1 0 3 2 1 0 (4)  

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

**Q7** A cuda code needs to work on a 1D array of size 24. The cuda kernel is launched using the code below. How will the array elements be accessed from inside the kernel? Construct formulas for this. (5)  

```cpp
dim3 dimGrid(3, 1, 1);
dim3 dimBlock(2, 4, 1);
myKernel<<<dimGrid, dimBlock>>>();
```

**Q8** What would be the output if the following code is run. (4)  

```cpp
__global__ void myHelloOnGPU(int *array) {
    array[threadIdx.x] = threadIdx.x;
}
int main() {
    int N = 16;
    int *cpu = (int*)malloc(sizeof(int)*N);
    int *gpu;
    cudaMalloc((void **)&gpu, sizeof(int)*N);
    myHelloOnGPU<<<N/8, N/2>>>(gpu);
    cudaMemcpy(cpu, gpu, sizeof(int)*N, cudaMemcpyDeviceToHost);
    for (int i = 0; i < N; i++) {
        printf("%d ", cpu[i]);
    }
}
```

**Q9** What is the role of the `#pragma omp single` construct in OpenMP? Give an example usage. (4)  

**Q10** Consider the Odd-Even sorting code below. Parallelize it using OpenMP (8)  

```cpp
bool isSorted = false;
while (!isSorted) {
    isSorted = true;
    for (int i=1; i<=n-2; i+=2) {
        if (arr[i] > arr[i+1]) {
            swap(arr[i], arr[i+1]);
            isSorted = false;
        }
    }
    for (int i=0; i<=n-2; i+=2) {
        if (arr[i] > arr[i+1]) {
            swap(arr[i], arr[i+1]);
            isSorted = false;
        }
    }
}
```

**Q11** In the Hadoop framework, how does a name node detect data node failures? (3)  

**Q12** What are the performance implications of the `dfs.replication` and `dfs.block.size` settings in hadoop? Explain using examples. (5)  

**Q13** Design Key Value pairs for performing a dot product of two arrays A and B. (5)

<!-- page 2 -->

Student Name/Roll Number

---

**Q14** What is the Lazy Loading, or delayed loading features of Resilient Distributed Dataset RDD objects? Explain its benefits. (3)

**Q15** Create the lineage graph of the following spark code: (3)

```python
input = sc.textFile("log.txt")
errors = input.filter(lambda x: "Error" in x)
warnings = input.filter(lambda x: "Warning" in x)
badLines = errors.union(warnings)
counts = badLines.distinct().count()
print(counts)
```

**Q16** Why are Resilient Distributed Dataset RDD objects in Spark immutable? (3)

---

Expected Attempt Time: 148 minutes  
Total Paper Marks: 64  
Paper Weightage: 50%
