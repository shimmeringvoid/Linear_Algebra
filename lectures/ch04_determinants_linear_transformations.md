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

![The unit square and the parallelogram spanned by the vectors (3, 1) and (1, 2), five times its area.](../figures/la-determinant-area.svg)

*Figure. The determinant as an area factor. The matrix with columns (3, 1) and (1, 2) carries the unit square to the parallelogram on those columns, whose area is |det A| = 3·2 − 1·1 = 5.*

## 4.2 Linear Transformations & Change of Basis

A map $`T: V \to W`$ is **linear** if $`T(c\mathbf{u} + d\mathbf{v}) = cT(\mathbf{u}) + dT(\mathbf{v})`$. Relative to bases $`\mathcal{B}`$ and $`\mathcal{C}`$, $`T`$ is represented by a matrix whose columns are the coordinates of $`T(\mathbf{b}_j)`$. Changing basis on $`V \to V`$ produces a **similar matrix**:

```math
A' = P^{-1} A P
```

Similar matrices share the same determinant, trace, rank, and eigenvalues.

![The unit square and its image after a rotation through 45 degrees, with the images of the two standard basis vectors drawn as arrows.](../figures/la-rotation.svg)

*Figure. A linear transformation is known completely by what it does to a basis. Rotation through θ sends e₁ to (cos θ, sin θ) and e₂ to (−sin θ, cos θ); those two images are the columns of its matrix. The unit square turns without changing area, so the determinant is 1.*
