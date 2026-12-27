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

![A plane representing the column space of A, a vector b rising out of it, its projection p lying in the plane, and the error vector e joining them at a right angle to the plane.](../figures/la-projection.svg)

*Figure. Least squares as a projection. The vector b is not in the column space, so the best we can do is its shadow p = Ax̂ there. What is left over, e = b − p, is perpendicular to the whole column space, and that perpendicularity is the normal equations.*

![Four data points and the best-fit line y = 0.9 + 0.9 t, with a vertical segment from each point to the line.](../figures/la-least-squares-line.svg)

*Figure. The same idea in its everyday form. No line passes through all four points (0, 1), (1, 2), (2, 2), (3, 4); the least-squares line y = 0.9 + 0.9t makes the sum of the squares of the vertical misses as small as it can be.*

## 3.3 Gram-Schmidt & $`A = QR`$ Factorization

Orthonormalizing the columns of $`A`$ produces an orthonormal matrix $`Q`$ ($`Q^T Q = I`$) and an upper-triangular matrix $`R`$ such that:

```math
A = QR \implies R\hat{\mathbf{x}} = Q^T\mathbf{b}
```

*(Build least-squares regressions and $`A = QR`$ in **Lab 3**.)*

![Two vectors a 1 and a 2. The projection of a 2 onto a 1 is removed, leaving a vector perpendicular to a 1; unit vectors q 1 and q 2 point along a 1 and along that perpendicular.](../figures/la-gram-schmidt.svg)

*Figure. One step of Gram–Schmidt. Subtract from the second vector its projection onto the first: what remains is perpendicular to the first. Dividing each by its length gives the orthonormal pair q₁, q₂.*
