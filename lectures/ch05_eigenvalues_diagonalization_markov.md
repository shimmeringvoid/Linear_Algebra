# Chapter 5: Eigenvalues, Eigenvectors, Diagonalization & Markov Chains

**Course:** Open-Source Linear Algebra (Math B6E — Strang Sequence)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** CC BY 4.0

---

## 5.1 The Eigenvalue Problem

A nonzero vector $`\mathbf{v}`$ is an **eigenvector** of $`A`$ with **eigenvalue** $`\lambda`$ if:

```math
A\mathbf{v} = \lambda\mathbf{v} \iff (A - \lambda I)\mathbf{v} = \mathbf{0} \iff \det(A - \lambda I) = 0
```

* **Trace & Determinant Checks:** $`\sum \lambda_i = \operatorname{tr}(A)`$ and $`\prod \lambda_i = \det(A)`$.

![Three vectors and their images under a matrix: a typical vector changes direction, one eigenvector is unchanged, and another eigenvector is halved along the same line.](../figures/la-eigenvectors.svg)

*Figure. Eigenvectors are the directions a matrix does not turn. For the Markov matrix with columns (0.8, 0.2) and (0.3, 0.7), a typical vector x is turned by M, but v₁ is left exactly where it is (λ₁ = 1) and v₂ is halved along its own line (λ₂ = ½).*

## 5.2 Diagonalization & Matrix Powers

If $`A`$ has $`n`$ linearly independent eigenvectors (the columns of $`P`$), then:

```math
A = P D P^{-1} \implies A^k = P D^k P^{-1}
```

## 5.3 Discrete Dynamical Systems & Markov Chains

For $`\mathbf{u}_{k+1} = A\mathbf{u}_k`$, expanding $`\mathbf{u}_0 = \sum c_i \mathbf{v}_i`$ yields $`\mathbf{u}_k = \sum c_i \lambda_i^k \mathbf{v}_i`$. For a positive **column-stochastic Markov matrix** $`M`$ (columns sum to $`1`$), $`\lambda_1 = 1`$ is the dominant eigenvalue and all $`|\lambda_i| \lt 1`$ for $`i \gt 1`$, so $`M^k \mathbf{u}_0 \to \mathbf{q}`$ (the steady-state vector $`M\mathbf{q} = \mathbf{q}`$). *(Explore Markov chains in **Lab 4**.)*

![Points on the line x plus y equals 1, starting at (0, 1) and stepping toward the steady state (0.6, 0.4), each step half as long as the one before.](../figures/la-markov.svg)

*Figure. A Markov chain settling down. Starting from u₀ = (0, 1), each step of the matrix above moves the state along the line of probability vectors and halves its distance from the steady state q = (0.6, 0.4), because the other eigenvalue is ½.*
