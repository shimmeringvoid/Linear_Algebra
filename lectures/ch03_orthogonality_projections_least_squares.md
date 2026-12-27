# Chapter 3: Orthogonality, Projections, Least Squares & $`A = QR`$

**Course:** Open-Source Linear Algebra (Math B6E — Strang Sequence)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** CC BY 4.0

---

## 3.1 Orthogonality of the Four Fundamental Subspaces

Two subspaces $`V, W`$ are **orthogonal complements** ($`W = V^\perp`$) when every vector in $`V`$ is orthogonal to every vector in $`W`$ and $`\dim(V) + \dim(W) = n`$:

```math
\text{Row}(A) \perp \text{Null}(A) \text{ in } \mathbb{R}^n, \qquad \text{Col}(A) \perp \text{Null}(A^T) \text{ in } \mathbb{R}^m
```

## 3.2 Orthogonal Projections & Least Squares

When $`A\mathbf{x} = \mathbf{b}`$ has no exact solution ($`\mathbf{b} \notin \text{Col}(A)`$), we project $`\mathbf{b}`$ orthogonally onto $`\text{Col}(A)`$ so that the error $`\mathbf{e} = \mathbf{b} - A\hat{\mathbf{x}}`$ lies in $`\text{Col}(A)^\perp = \text{Null}(A^T)`$:

```math
A^T(\mathbf{b} - A\hat{\mathbf{x}}) = \mathbf{0} \implies \underbrace{A^T A\,\hat{\mathbf{x}} = A^T\mathbf{b}}_{\text{Normal Equations}}
```

When $`A`$ has independent columns, $`A^T A`$ is invertible and the projection matrix onto $`\text{Col}(A)`$ is $`P = A(A^T A)^{-1}A^T`$ (satisfying $`P^T = P`$ and $`P^2 = P`$).

## 3.3 Gram-Schmidt & $`A = QR`$ Factorization

Orthonormalizing the columns of $`A`$ produces an orthonormal matrix $`Q`$ ($`Q^T Q = I`$) and an upper-triangular matrix $`R`$ such that:

```math
A = QR \implies R\hat{\mathbf{x}} = Q^T\mathbf{b}
```

*(Build least-squares regressions and $`A = QR`$ in **Lab 3**.)*
