# Chapter 6 Exercises: Symmetric Matrices, Positive Definiteness & SVD

## Section 6.1: The Spectral Theorem for Real Symmetric Matrices

1. Find an orthogonal matrix $`Q`$ and a diagonal matrix $`\Lambda`$ with $`A = Q\Lambda Q^T`$ for

```math
A = \begin{bmatrix} 4 & 1 \\ 1 & 4 \end{bmatrix}
```

Check the answer by multiplying out.

2. Let $`A`$ be the matrix of Exercise 1, with its eigenvalues $`\lambda_1, \lambda_2`$ and orthonormal eigenvectors $`\mathbf{q}_1, \mathbf{q}_2`$.

   * (a) Write $`A`$ as the sum of projections $`\lambda_1\mathbf{q}_1\mathbf{q}_1^T + \lambda_2\mathbf{q}_2\mathbf{q}_2^T`$.

   * (b) Use the same two projection matrices to write down $`A^{-1}`$, and check it.

3. The symmetric matrix

```math
A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}
```

has the eigenvalues $`4`$, $`1`$ and $`1`$. Find an orthogonal matrix $`Q`$ whose columns are eigenvectors of $`A`$.

4. Prove each statement.

   * (a) For every matrix $`A`$, square or not, the matrices $`A^TA`$ and $`AA^T`$ are symmetric.

   * (b) If $`A`$ is symmetric and invertible, then $`A^{-1}`$ is symmetric.

   * (c) If $`A`$ and $`B`$ are symmetric, then $`AB`$ is symmetric exactly when $`AB = BA`$. Give an example of two symmetric matrices whose product is not symmetric.

5. Show directly, from the characteristic equation, that the symmetric matrix

```math
A = \begin{bmatrix} a & b \\ b & c \end{bmatrix}
```

with real entries has real eigenvalues. When are its two eigenvalues equal?

6. True or false? Give a reason or a counterexample.

   * (a) A symmetric matrix with real entries can have an eigenvalue that is not a real number.

   * (b) If $`Q`$ is an orthogonal matrix and $`\Lambda`$ is a real diagonal matrix, then $`Q\Lambda Q^T`$ is symmetric.

   * (c) Every symmetric matrix is invertible.

   * (d) Two eigenvectors of a symmetric matrix that belong to the same eigenvalue must be orthogonal.

## Section 6.2: Positive Definite Matrices & Quadratic Forms

7. Determine whether

```math
S = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}
```

is positive definite by finding its eigenvalues.

8. Test the matrix

```math
S = \begin{bmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{bmatrix}
```

for positive definiteness in two ways: by its leading principal minors, and by its pivots. How are the two sets of numbers related?

9. Write each quadratic form as $`\mathbf{x}^TS\mathbf{x}`$ with a symmetric matrix $`S`$. Then decide whether it is positive definite, positive semidefinite or indefinite.

   * (a) $`3x^2 + 4xy + 2y^2`$

   * (b) $`x^2 + 6xy + y^2`$

   * (c) $`x^2 - 4xy + 4y^2`$

10. For which values of $`c`$ is the matrix

```math
S = \begin{bmatrix} 1 & c \\ c & 4 \end{bmatrix}
```

positive definite? For which is it positive semidefinite, and for which is it indefinite?

11. Let

```math
A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix}
```

* (a) Compute $`S = A^TA`$ and show that it is positive definite.

   * (b) Write $`\mathbf{x}^TS\mathbf{x}`$ as a sum of three squares, and explain from that sum why it is positive for every nonzero $`\mathbf{x}`$.

   * (c) Let $`B`$ be the matrix whose two columns are $`(1, 1, 1)`$ and $`(2, 2, 2)`$. Is $`B^TB`$ positive definite?

12. *(A test for a minimum.)* A critical point of a function of two variables is a minimum when the matrix of its second partial derivatives is positive definite there.

   * (a) Find the critical point of $`f(x, y) = x^2 + xy + y^2 - 3x - 3y`$, and show that it is a minimum.

   * (b) Show that the critical point of $`g(x, y) = x^2 + 4xy + y^2`$ is not a minimum.

13. Describe the curve $`5x^2 + 8xy + 5y^2 = 1`$. Give the directions of its axes and their half-lengths, and find the area that the curve encloses.

## Section 6.3: Singular Value Decomposition (SVD)

14. Find the singular value decomposition $`A = U\Sigma V^T`$ of

```math
A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}
```

15. Let

```math
A = \begin{bmatrix} 2 & 0 \\ 0 & -3 \end{bmatrix}
```

* (a) Find the eigenvalues and the singular values of $`A`$.

   * (b) Write a singular value decomposition of $`A`$.

   * (c) How are the singular values of a symmetric matrix related to its eigenvalues?

16. The matrix

```math
A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \\ 2 & 4 \end{bmatrix}
```

has rank one.

* (a) Write $`A`$ as $`\sigma_1\mathbf{u}_1\mathbf{v}_1^T`$ with unit vectors $`\mathbf{u}_1`$ and $`\mathbf{v}_1`$.

   * (b) Give an orthonormal basis for each of the four fundamental subspaces of $`A`$.

17. For a matrix $`A`$ with singular values $`\sigma_1 = 10,\ \sigma_2 = 3,\ \sigma_3 = 1`$, what is the Frobenius error $`\|A - A_1\|_F`$ of its best rank-$`1`$ approximation?

18. For the matrix $`A`$ of Exercise 14, find the best rank-one approximation $`A_1`$, and verify that the Frobenius error $`\|A - A_1\|_F`$ is equal to $`\sigma_2`$.

19. *(Image compression.)* A grayscale image of $`600 \times 800`$ pixels is stored as a $`600 \times 800`$ matrix $`A`$ of brightness values.

   * (a) How many numbers does it take to store $`A`$?

   * (b) How many numbers does it take to store the rank-$`k`$ approximation $`A_k = \sigma_1\mathbf{u}_1\mathbf{v}_1^T + \dots + \sigma_k\mathbf{u}_k\mathbf{v}_k^T`$? Evaluate the count for $`k = 20`$, as a percentage of the answer to part (a).

   * (c) Suppose the first $`20`$ singular values account for $`99\%`$ of the sum of all the $`\sigma_i^2`$. What is the relative error $`\|A - A_{20}\|_F / \|A\|_F`$?

20. *(The condition number.)* Let

```math
A = \begin{bmatrix} 1 & 0.99 \\ 0.99 & 1 \end{bmatrix}
```

* (a) Find the singular values of $`A`$ and its condition number $`\sigma_1/\sigma_2`$.

   * (b) Solve $`A\mathbf{x} = \mathbf{b}`$ for $`\mathbf{b} = (1.99, 1.99)`$, and again for $`\mathbf{b}' = (2, 1.98)`$.

   * (c) Compare the relative change in $`\mathbf{b}`$ with the relative change in $`\mathbf{x}`$. How is their ratio related to the condition number?
