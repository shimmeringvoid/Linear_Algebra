# Chapter 4: Determinants & Linear Transformations

**Course:** Open-Source Linear Algebra (Math B6E — Strang Sequence)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** CC BY 4.0

---

## 4.1 Determinants & Volume Scaling

The determinant $`\det(A)`$ is uniquely defined by three axioms: $`\det(I) = 1`$, sign reversal under row exchange, and linearity in each row separately.

* **Invertibility:** $`A`$ is invertible $`\iff \det(A) \neq 0`$.

* **Product & Transpose:** $`\det(AB) = \det(A)\det(B)`$ and $`\det(A^T) = \det(A)`$.

* **Geometry:** $`|\det(A)|`$ is the $`n`$-dimensional volume scaling factor of the linear map $`\mathbf{x} \mapsto A\mathbf{x}`$.

## 4.2 Linear Transformations & Change of Basis

A map $`T: V \to W`$ is **linear** if $`T(c\mathbf{u} + d\mathbf{v}) = cT(\mathbf{u}) + dT(\mathbf{v})`$. Relative to bases $`\mathcal{B}`$ and $`\mathcal{C}`$, $`T`$ is represented by a matrix whose columns are the coordinates of $`T(\mathbf{b}_j)`$. Changing basis on $`V \to V`$ produces a **similar matrix**:

```math
A' = P^{-1} A P
```

Similar matrices share the same determinant, trace, rank, and eigenvalues.
