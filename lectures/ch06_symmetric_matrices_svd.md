# Chapter 6: Symmetric Matrices, Positive Definiteness & SVD

**Course:** Open-Source Linear Algebra (Math B6E — Strang Sequence)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** CC BY 4.0

---

## 6.1 The Spectral Theorem for Real Symmetric Matrices

If $`A = A^T`$ is real symmetric, then:

1. All eigenvalues of $`A`$ are **real**.

2. Eigenvectors from distinct eigenvalues are **orthogonal**.

3. $`A`$ is **orthogonally diagonalizable**: $`A = Q \Lambda Q^T`$ ($`Q^T Q = I`$).

## 6.2 Positive Definite Matrices & Quadratic Forms

A symmetric matrix $`A`$ is **positive definite** if $`\mathbf{x}^T A \mathbf{x} \gt 0`$ for all $`\mathbf{x} \neq \mathbf{0}`$, which holds if and only if all eigenvalues $`\lambda_i \gt 0`$ (equivalently, all leading principal minors $`\gt 0`$, or $`A = R^T R`$ for independent-column $`R`$).

## 6.3 Singular Value Decomposition (SVD)

Every $`m \times n`$ matrix $`A`$ (even rectangular or singular!) factors into orthonormal bases for its **Four Fundamental Subspaces**:

```math
A = U \Sigma V^T = \sum_{i=1}^{r} \sigma_i \mathbf{u}_i \mathbf{v}_i^T
```

* $`\mathbf{v}_1, \dots, \mathbf{v}_r`$ form an orthonormal basis for $`\text{Row}(A)`$; $`\mathbf{u}_1, \dots, \mathbf{u}_r`$ form an orthonormal basis for $`\text{Col}(A)`$.

* **Eckart-Young-Mirsky Theorem:** Truncating at $`k \lt r`$ gives the optimal rank-$`k`$ approximation $`A_k`$ with Frobenius error $`\|A - A_k\|_F = \sqrt{\sum_{i=k+1}^r \sigma_i^2}`$. *(Implement SVD image compression in **Lab 5**.)*
