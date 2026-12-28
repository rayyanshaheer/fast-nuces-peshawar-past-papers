# 2022-sessional-1

4. Continuing from the above question, write a matrix to replace $m$, which will cause the area to shrink down to absolute 0. Your answer cannot be the zero matrix.

$$  
M = \begin{bmatrix} 0 & 1 \\ 0 & 1 \end{bmatrix}  
$$

5. Take a look at the following code snippet:

```python
import numpy as np
num_1 = 5e10
sp_1 = np.spacing(num_1)
num_2 = 15.22e-2
sp_2 = np.spacing(num_2)
print(sp_1, " ", sp_2)
```

Which of the following is a possible output of the code?

a) 1.7763568394002505e-15 0.000244140625  
b) 0.000244140625 1.7763568394002505e-17

Provide a rationale for your answer.

Numerical Computing (Fall 2022 - Sessional - I)
