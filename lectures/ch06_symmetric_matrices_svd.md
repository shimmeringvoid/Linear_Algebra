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

![Two nested ellipses tilted at 45 degrees, level curves of a positive definite quadratic form, with the two principal axes drawn along the eigenvectors.](../figures/la-quadratic-form.svg)

*Figure. A positive definite matrix makes xᵀSx a bowl, and its level curves are ellipses. For the matrix with rows (2, −1) and (−1, 2) the curve xᵀSx = 1 has its axes along the eigenvectors, with half-lengths 1/√λ: 1/√3 for λ₁ = 3 and 1 for λ₂ = 1.*

## 6.3 Singular Value Decomposition (SVD)

Every $`m \times n`$ matrix $`A`$ (even rectangular or singular!) factors into orthonormal bases for its **Four Fundamental Subspaces**:

```math
A = U \Sigma V^T = \sum_{i=1}^{r} \sigma_i \mathbf{u}_i \mathbf{v}_i^T
```

* $`\mathbf{v}_1, \dots, \mathbf{v}_r`$ form an orthonormal basis for $`\text{Row}(A)`$; $`\mathbf{u}_1, \dots, \mathbf{u}_r`$ form an orthonormal basis for $`\text{Col}(A)`$.

* **Eckart-Young-Mirsky Theorem:** Truncating at $`k \lt r`$ gives the optimal rank-$`k`$ approximation $`A_k`$ with Frobenius error $`\|A - A_k\|_F = \sqrt{\sum_{i=k+1}^r \sigma_i^2}`$. *(Implement SVD image compression in **Lab 5**.)*

![The unit circle with two perpendicular unit vectors v 1 and v 2, and the ellipse it is mapped to, whose semi-axes are sigma 1 u 1 and sigma 2 u 2.](../figures/la-svd.svg)

*Figure. The SVD in one picture, for the matrix with rows (2, 2) and (−1, 1). It carries the unit circle to an ellipse; the perpendicular inputs v₁, v₂ are exactly the ones that land on the axes of the ellipse, as σ₁u₁ and σ₂u₂, with σ₁ = 2√2 and σ₂ = √2.*

![A bar chart of three singular values, 10, 3 and 1; the first is marked as kept and the other two as discarded.](../figures/la-low-rank.svg)

*Figure. Why truncating the SVD works. If the singular values are 10, 3 and 1, keeping only the first term already captures most of the matrix; the error of that rank-one approximation is what was thrown away, √(3² + 1²) = √10.*
