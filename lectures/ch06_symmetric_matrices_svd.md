# Chapter 6: Symmetric Matrices, Positive Definiteness & SVD

**Course:** Open-Source Linear Algebra (Math B6E — Strang Sequence)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** CC BY 4.0

---

## 6.1 The Spectral Theorem for Real Symmetric Matrices

A matrix is **symmetric** when it equals its own transpose, $`A = A^T`$. Symmetric matrices are the ones that turn up most often in applications: the matrix $`A^T A`$ of least squares is symmetric, and so is a matrix of second derivatives, or of covariances, or of the energy in a physical system. It is a piece of good fortune that the matrices we meet most are also the ones with the best eigenvalues and eigenvectors.

> **Theorem (The Spectral Theorem).** If $`A = A^T`$ is real symmetric, then:
>
> 1. All eigenvalues of $`A`$ are **real**.
>
> 2. Eigenvectors from distinct eigenvalues are **orthogonal**.
>
> 3. $`A`$ is **orthogonally diagonalizable**: $`A = Q \Lambda Q^T`$ ($`Q^T Q = I`$).

Compare the third statement with the diagonalization $`A = PDP^{-1}`$ of Chapter 5. For a symmetric matrix nothing can go wrong. There are no complex eigenvalues. There is always a full set of eigenvectors, even when eigenvalues are repeated. And the eigenvectors can be chosen to be orthonormal, so that the eigenvector matrix is an orthogonal matrix $`Q`$ and its inverse is simply its transpose. (The diagonal matrix of eigenvalues is traditionally written $`\Lambda`$, a capital lambda, in this setting.)

### Why symmetry forces real eigenvalues and perpendicular eigenvectors

The perpendicularity has a two-line proof. Suppose $`A\mathbf{x} = \lambda_1\mathbf{x}`$ and $`A\mathbf{y} = \lambda_2\mathbf{y}`$ with $`\lambda_1 \neq \lambda_2`$. Compute the number $`\mathbf{y}^T A\mathbf{x}`$ in two ways, letting $`A`$ act to the right and then, because $`A^T = A`$, to the left:

```math
\mathbf{y}^T(A\mathbf{x}) = \lambda_1\,\mathbf{y}^T\mathbf{x} \qquad \text{and} \qquad (A\mathbf{y})^T\mathbf{x} = \lambda_2\,\mathbf{y}^T\mathbf{x}
```

The two left-hand sides are the same number, so $`(\lambda_1 - \lambda_2)\,\mathbf{y}^T\mathbf{x} = 0`$, and since the eigenvalues differ, $`\mathbf{y}^T\mathbf{x} = 0`$.

The proof that the eigenvalues are real runs along the same lines, with complex conjugates. If $`A\mathbf{x} = \lambda\mathbf{x}`$, computing $`\bar{\mathbf{x}}^T A\mathbf{x}`$ in the two ways gives $`\lambda\,\bar{\mathbf{x}}^T\mathbf{x} = \bar{\lambda}\,\bar{\mathbf{x}}^T\mathbf{x}`$. The number $`\bar{\mathbf{x}}^T\mathbf{x}`$ is the sum of the squared absolute values of the components of $`\mathbf{x}`$, which is positive, so $`\lambda = \bar{\lambda}`$: the eigenvalue equals its own conjugate, and is real.

#### Example 1: Diagonalizing a symmetric matrix

Find $`Q`$ and $`\Lambda`$ for

```math
A = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}
```

The characteristic equation is $`\lambda^2 - 7\lambda + 6 = (\lambda - 6)(\lambda - 1) = 0`$, so the eigenvalues are $`6`$ and $`1`$, both real. Solving $`(A - 6I)\mathbf{v} = \mathbf{0}`$ and $`(A - I)\mathbf{v} = \mathbf{0}`$ gives the eigenvectors $`(2, 1)`$ and $`(1, -2)`$, and they are perpendicular: $`2 - 2 = 0`$. Each has length $`\sqrt{5}`$. Dividing by that length gives orthonormal eigenvectors, and

```math
A = Q\Lambda Q^T = \frac{1}{\sqrt{5}}\begin{bmatrix} 2 & 1 \\ 1 & -2 \end{bmatrix}\begin{bmatrix} 6 & 0 \\ 0 & 1 \end{bmatrix}\frac{1}{\sqrt{5}}\begin{bmatrix} 2 & 1 \\ 1 & -2 \end{bmatrix}
```

No inverse had to be computed. In this example $`Q`$ happens to be symmetric, so $`Q^T`$ looks the same as $`Q`$.

### A sum of projections

Multiplying out $`Q\Lambda Q^T`$ column by column writes the matrix as a sum of simple pieces, one for each eigenvector:

```math
A = \lambda_1\,\mathbf{q}_1\mathbf{q}_1^T + \lambda_2\,\mathbf{q}_2\mathbf{q}_2^T + \dots + \lambda_n\,\mathbf{q}_n\mathbf{q}_n^T
```

Each $`\mathbf{q}_i\mathbf{q}_i^T`$ is the projection matrix onto the line through $`\mathbf{q}_i`$, as in Chapter 3. So a symmetric matrix does something easy to describe: it splits a vector into its components along $`n`$ perpendicular directions, and multiplies each component by an eigenvalue. For Example 1,

```math
\begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix} = 6\cdot\frac{1}{5}\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix} + 1\cdot\frac{1}{5}\begin{bmatrix} 1 & -2 \\ -2 & 4 \end{bmatrix}
```

and the first projection is the very one computed in Example 3 of Chapter 3. The set of eigenvalues of a matrix is called its *spectrum*, which is how the theorem, and this *spectral decomposition*, got their names.

## 6.2 Positive Definite Matrices & Quadratic Forms

Among the symmetric matrices, the ones whose eigenvalues are all positive form a class of their own.

> **Definition (Positive definite).** A symmetric matrix $`A`$ is **positive definite** if $`\mathbf{x}^T A \mathbf{x} \gt 0`$ for all $`\mathbf{x} \neq \mathbf{0}`$, which holds if and only if all eigenvalues $`\lambda_i \gt 0`$ (equivalently, all leading principal minors $`\gt 0`$, or $`A = R^T R`$ for independent-column $`R`$).

The expression $`\mathbf{x}^T A\mathbf{x}`$ is a single number for each vector $`\mathbf{x}`$. It is called a **quadratic form**, because multiplying it out gives a polynomial in which every term has degree two. For a $`2 \times 2`$ symmetric matrix $`S`$,

```math
\mathbf{x}^T S\mathbf{x} = \begin{bmatrix} x & y \end{bmatrix}\begin{bmatrix} a & b \\ b & c \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix} = ax^2 + 2bxy + cy^2
```

In applications this number is often an energy, and a positive definite matrix is one for which every state except the zero state has positive energy.

### Five tests

The definition contains several tests in one sentence. Here they are side by side, with one more. For a symmetric matrix $`S`$, each of the following is equivalent to all the others.

1. $`\mathbf{x}^T S\mathbf{x} \gt 0`$ for every nonzero vector $`\mathbf{x}`$.

2. All the eigenvalues of $`S`$ are positive.

3. All the pivots of $`S`$ are positive (elimination without row exchanges).

4. All the **leading principal minors** are positive: the determinants of the upper-left $`1 \times 1`$, $`2 \times 2`$, $`\dots`$, $`n \times n`$ corners of $`S`$.

5. $`S = R^T R`$ for some matrix $`R`$ with independent columns.

Two of the connections are quick to see. If $`S = R^T R`$, then $`\mathbf{x}^T S\mathbf{x} = (R\mathbf{x})^T(R\mathbf{x}) = \|R\mathbf{x}\|^2`$, which is positive unless $`R\mathbf{x} = \mathbf{0}`$, and independent columns rule that out. And if $`S = Q\Lambda Q^T`$, then with $`\mathbf{y} = Q^T\mathbf{x}`$ the quadratic form becomes a sum of squares weighted by the eigenvalues,

```math
\mathbf{x}^T S\mathbf{x} = \mathbf{y}^T\Lambda\mathbf{y} = \lambda_1y_1^2 + \lambda_2y_2^2 + \dots + \lambda_ny_n^2
```

which is positive for every nonzero $`\mathbf{y}`$ exactly when every $`\lambda_i`$ is positive. The pivots and the minors are tied together by the fact that the $`k`$-th pivot is the ratio of the $`k`$-th leading minor to the one before it.

Each test has its use. The pivots are the cheapest to compute. The eigenvalues explain the geometry. And the fifth test explains why positive definite matrices are everywhere: the matrix $`A^T A`$ of every least-squares problem with independent columns is positive definite.

#### Example 2: One matrix, five tests

Test the matrix of Example 1 in Section 6.1:

```math
S = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}
```

*Eigenvalues.* They are $`6`$ and $`1`$, both positive.

*Leading principal minors.* They are $`5`$ and $`\det(S) = 10 - 4 = 6`$, both positive.

*Pivots.* The first is $`5`$. Subtracting $`\tfrac{2}{5}`$ of row 1 from row 2 leaves the second, $`2 - \tfrac{4}{5} = \tfrac{6}{5}`$. Both are positive, and they are the ratios $`5/1`$ and $`6/5`$ of successive minors.

*The quadratic form.* Completing the square shows that it is positive except at the origin, and the coefficients of the two squares are the pivots:

```math
\mathbf{x}^T S\mathbf{x} = 5x^2 + 4xy + 2y^2 = 5\left(x + \tfrac{2}{5}y\right)^2 + \tfrac{6}{5}\,y^2
```

*A factorization.* The matrix $`R`$ below has independent columns and $`R^T R = S`$, so that $`\mathbf{x}^T S\mathbf{x} = \|R\mathbf{x}\|^2 = (2x + y)^2 + x^2 + y^2`$.

```math
R = \begin{bmatrix} 2 & 1 \\ 1 & 0 \\ 0 & 1 \end{bmatrix}
```

#### Example 3: A symmetric matrix that fails

The matrix

```math
S = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}
```

has positive entries, but it is not positive definite. Its first minor is $`1`$, but its determinant is $`1 - 4 = -3`$. Its eigenvalues are $`3`$ and $`-1`$. Its quadratic form $`x^2 + 4xy + y^2`$ is positive at $`(1, 1)`$, where it equals $`6`$, and negative at $`(1, -1)`$, where it equals $`-2`$. A symmetric matrix with eigenvalues of both signs is called **indefinite**.

### Bowls, saddles and ellipses

The graph of $`z = \mathbf{x}^T S\mathbf{x}`$ over the plane shows the difference at a glance. For a positive definite $`S`$ it is a bowl, with its lowest point at the origin. For an indefinite $`S`$ it is a saddle, going up in some directions and down in others.

Slice the bowl at height $`1`$ and the cross-section is the curve $`\mathbf{x}^T S\mathbf{x} = 1`$. In the coordinates $`y_1, y_2`$ along the eigenvectors this is $`\lambda_1y_1^2 + \lambda_2y_2^2 = 1`$, the equation of an ellipse. So the level curves of a positive definite quadratic form are ellipses whose axes point along the eigenvectors, with half-lengths $`1/\sqrt{\lambda_1}`$ and $`1/\sqrt{\lambda_2}`$: the larger the eigenvalue, the steeper the bowl in that direction and the shorter the axis.

![Two nested ellipses tilted at 45 degrees, level curves of a positive definite quadratic form, with the two principal axes drawn along the eigenvectors.](../figures/la-quadratic-form.svg)

*Figure. A positive definite matrix makes xᵀSx a bowl, and its level curves are ellipses. For the matrix with rows (2, −1) and (−1, 2) the curve xᵀSx = 1 has its axes along the eigenvectors, with half-lengths 1/√λ: 1/√3 for λ₁ = 3 and 1 for λ₂ = 1.*

If some eigenvalues are zero and the rest positive, then $`\mathbf{x}^T S\mathbf{x} \ge 0`$ but it can vanish for nonzero $`\mathbf{x}`$. Such a matrix is **positive semidefinite**, and its bowl has flattened into a trough.

### Why it matters: minimum problems

In calculus of one variable, a critical point of $`f`$ is a minimum when $`f'' \gt 0`$ there. A function of several variables has a whole symmetric matrix of second partial derivatives, and the test becomes: **a critical point is a minimum when the matrix of second derivatives is positive definite.** For two variables, the second-derivative test of multivariable calculus asks for $`f_{xx} \gt 0`$ and $`f_{xx}f_{yy} - f_{xy}^2 \gt 0`$. Those are exactly the two leading principal minors.

This is also what makes least squares work. The quantity $`\|A\mathbf{x} - \mathbf{b}\|^2`$ minimized in Chapter 3 is a quadratic function of $`\mathbf{x}`$ whose matrix of second derivatives is $`2A^T A`$, and that matrix is positive definite when $`A`$ has independent columns. The graph is a bowl, and the normal equations find its bottom.

## 6.3 Singular Value Decomposition (SVD)

Diagonalization by eigenvectors has limits. The matrix must be square, and it must have enough eigenvectors; the eigenvectors are orthogonal only in special cases such as the symmetric one. The **singular value decomposition** has no such limits. It is the factorization that works for every matrix, and it brings together everything in the course.

> **Theorem (The singular value decomposition).** Every $`m \times n`$ matrix $`A`$ (even rectangular or singular!) factors into orthonormal bases for its **Four Fundamental Subspaces**:
>
> ```math
> A = U \Sigma V^T = \sum_{i=1}^{r} \sigma_i \mathbf{u}_i \mathbf{v}_i^T
> ```

Here $`U`$ is an $`m \times m`$ orthogonal matrix with columns $`\mathbf{u}_i`$, and $`V`$ is an $`n \times n`$ orthogonal matrix with columns $`\mathbf{v}_i`$. The matrix $`\Sigma`$ has the shape of $`A`$ and is zero except for the **singular values** $`\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r \gt 0`$ on its diagonal, where $`r`$ is the rank of $`A`$.

Multiplying $`A = U\Sigma V^T`$ on the right by $`V`$ gives $`AV = U\Sigma`$, which says, one column at a time,

```math
A\mathbf{v}_i = \sigma_i\mathbf{u}_i
```

This looks like the eigenvalue equation, with one essential difference: there are *two* sets of vectors, the $`\mathbf{v}`$'s in the space $`\mathbb{R}^n`$ where $`A`$ takes its inputs and the $`\mathbf{u}`$'s in the space $`\mathbb{R}^m`$ where its outputs live. Allowing a different orthonormal basis on each side is what makes the factorization possible for every matrix.

### Where $`U`$, $`\Sigma`$ and $`V`$ come from

The symmetric matrix $`A^T A`$ holds the key. Substituting $`A = U\Sigma V^T`$, and using $`U^T U = I`$,

```math
A^T A = V\Sigma^T U^T U\Sigma V^T = V(\Sigma^T\Sigma)V^T
```

This is a diagonalization $`Q\Lambda Q^T`$ of $`A^T A`$. So the $`\mathbf{v}_i`$ are orthonormal eigenvectors of $`A^T A`$, and its eigenvalues are the squares $`\sigma_i^2`$. That gives a way to compute an SVD by hand:

1. Find the eigenvalues $`\lambda_i`$ of $`A^T A`$ and orthonormal eigenvectors $`\mathbf{v}_i`$, in decreasing order of $`\lambda_i`$. (They are never negative, because $`A^T A`$ is positive semidefinite.)

2. The singular values are $`\sigma_i = \sqrt{\lambda_i}`$. For each nonzero one, set $`\mathbf{u}_i = A\mathbf{v}_i/\sigma_i`$.

3. If more $`\mathbf{u}`$'s are needed to fill out $`U`$, take any orthonormal basis of the left null space.

The $`\mathbf{u}_i`$ of step 2 come out orthonormal without any further effort, because $`\mathbf{u}_i^T\mathbf{u}_j = \mathbf{v}_i^T A^T A\mathbf{v}_j/(\sigma_i\sigma_j) = \sigma_j^2\,\mathbf{v}_i^T\mathbf{v}_j/(\sigma_i\sigma_j)`$, which is $`1`$ when $`i = j`$ and $`0`$ otherwise.

The singular vectors sort themselves into the four subspaces of Chapter 2:

* $`\mathbf{v}_1, \dots, \mathbf{v}_r`$ form an orthonormal basis for $`\text{Row}(A)`$; $`\mathbf{u}_1, \dots, \mathbf{u}_r`$ form an orthonormal basis for $`\text{Col}(A)`$.

* The remaining vectors $`\mathbf{v}_{r+1}, \dots, \mathbf{v}_n`$ are an orthonormal basis for $`\text{Null}(A)`$, and $`\mathbf{u}_{r+1}, \dots, \mathbf{u}_m`$ for $`\text{Null}(A^T)`$.

So the SVD gives the picture of the four subspaces its final form. The matrix $`A`$ takes an orthonormal basis of its row space to an orthogonal basis of its column space, stretching by the singular values on the way, and it sends the null space to zero.

#### Example 4: The SVD of a $`3 \times 2`$ matrix

Find the singular value decomposition of

```math
A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \\ 1 & 0 \end{bmatrix}, \qquad \text{for which} \qquad A^T A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}
```

*Step 1.* The eigenvalues of $`A^T A`$ are $`3`$ and $`1`$, with orthonormal eigenvectors

```math
\mathbf{v}_1 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix}, \qquad \mathbf{v}_2 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ -1 \end{bmatrix}
```

*Step 2.* The singular values are $`\sigma_1 = \sqrt{3}`$ and $`\sigma_2 = 1`$, and

```math
\mathbf{u}_1 = \frac{A\mathbf{v}_1}{\sqrt{3}} = \frac{1}{\sqrt{6}}\begin{bmatrix} 2 \\ 1 \\ 1 \end{bmatrix}, \qquad \mathbf{u}_2 = \frac{A\mathbf{v}_2}{1} = \frac{1}{\sqrt{2}}\begin{bmatrix} 0 \\ -1 \\ 1 \end{bmatrix}
```

*Step 3.* The matrix $`U`$ is $`3 \times 3`$, so it needs a third column: a unit vector perpendicular to the first two, which is $`\mathbf{u}_3 = \tfrac{1}{\sqrt{3}}(1, -1, -1)`$. It spans the left null space of $`A`$.

The rank is $`2`$, so the sum has two terms, and it can be checked directly:

```math
A = \sqrt{3}\,\mathbf{u}_1\mathbf{v}_1^T + 1\,\mathbf{u}_2\mathbf{v}_2^T = \frac{1}{2}\begin{bmatrix} 2 & 2 \\ 1 & 1 \\ 1 & 1 \end{bmatrix} + \frac{1}{2}\begin{bmatrix} 0 & 0 \\ -1 & 1 \\ 1 & -1 \end{bmatrix}
```

The worked example for this chapter carries out the same steps for a square matrix.

### The geometry: rotate, stretch, rotate

Read $`A\mathbf{x} = U\Sigma V^T\mathbf{x}`$ from right to left. First $`V^T`$ turns the vector, without changing its length, so that the directions $`\mathbf{v}_i`$ line up with the coordinate axes. Then $`\Sigma`$ stretches along those axes by the factors $`\sigma_i`$. Then $`U`$ turns the result into its final position. Every matrix, however complicated it looks, is a rotation or reflection, followed by a stretch along perpendicular axes, followed by another rotation or reflection.

A consequence is that a matrix sends the unit circle to an ellipse (and the unit sphere to an ellipsoid) whose semi-axes are the vectors $`\sigma_i\mathbf{u}_i`$.

![The unit circle with two perpendicular unit vectors v 1 and v 2, and the ellipse it is mapped to, whose semi-axes are sigma 1 u 1 and sigma 2 u 2.](../figures/la-svd.svg)

*Figure. The SVD in one picture, for the matrix with rows (2, 2) and (−1, 1). It carries the unit circle to an ellipse; the perpendicular inputs v₁, v₂ are exactly the ones that land on the axes of the ellipse, as σ₁u₁ and σ₂u₂, with σ₁ = 2√2 and σ₂ = √2.*

For a symmetric positive definite matrix the two sets of vectors coincide and the SVD is the same as $`Q\Lambda Q^T`$. In general the singular values of a matrix are not its eigenvalues.

### Low-rank approximation

The sum $`A = \sigma_1\mathbf{u}_1\mathbf{v}_1^T + \dots + \sigma_r\mathbf{u}_r\mathbf{v}_r^T`$ breaks $`A`$ into pieces of rank one, listed in order of importance, because each $`\mathbf{u}_i\mathbf{v}_i^T`$ is built from unit vectors and the singular values decrease. Keeping only the first few pieces gives the best possible approximation of $`A`$ by a matrix of low rank.

> **Theorem (Eckart–Young–Mirsky).** Truncating at $`k \lt r`$ gives the optimal rank-$`k`$ approximation $`A_k`$ with Frobenius error $`\|A - A_k\|_F = \sqrt{\sum_{i=k+1}^r \sigma_i^2}`$.

The **Frobenius norm** $`\|A\|_F`$ of a matrix is the square root of the sum of the squares of all its entries, and it is also $`\sqrt{\sigma_1^2 + \dots + \sigma_r^2}`$. In Example 4 the best rank-one approximation $`A_1`$ is the first of the two matrices in the sum, and the error is the second: its four nonzero entries are $`\pm\tfrac{1}{2}`$, so its Frobenius norm is $`1`$, which is $`\sigma_2`$.

![A bar chart of three singular values, 10, 3 and 1; the first is marked as kept and the other two as discarded.](../figures/la-low-rank.svg)

*Figure. Why truncating the SVD works. If the singular values are 10, 3 and 1, keeping only the first term already captures most of the matrix; the error of that rank-one approximation is what was thrown away, √(3² + 1²) = √10.*

This is the idea behind compressing an image. A picture of $`m \times n`$ pixels is an $`m \times n`$ matrix of brightness values, $`mn`$ numbers in all. Its rank-$`k`$ approximation needs only $`k`$ singular values and $`k`$ pairs of vectors, $`k(m + n + 1)`$ numbers. For a picture of $`1000 \times 1000`$ pixels and $`k = 50`$ that is about a tenth of the storage, and because the singular values of a typical photograph fall off quickly, most of what the eye sees survives. *(Implement SVD image compression in **Lab 5**.)*

### What else the SVD is good for

The same factorization answers several questions that earlier chapters left open.

* **Sensitivity.** For an invertible matrix, the ratio $`\sigma_1/\sigma_n`$ of the largest singular value to the smallest is its **condition number**, the measure of how much errors can be magnified that was met at the end of Chapter 1. The Hilbert matrices have enormous condition numbers because their smallest singular values are tiny.

* **Least squares in every case.** When the columns of $`A`$ are dependent, $`A^T A`$ is not invertible and the normal equations have many solutions. The SVD picks out the shortest one, through the **pseudoinverse** $`A^+ = V\Sigma^+U^T`$, in which $`\Sigma^+`$ inverts the nonzero singular values and leaves the zeros alone.

* **Data.** When the rows of a matrix are observations and the columns are measured quantities, with the average subtracted from each column, the vectors $`\mathbf{v}_1, \mathbf{v}_2, \dots`$ are the directions in which the data vary the most. This is **principal component analysis**, the starting point of much of modern statistics and machine learning.
