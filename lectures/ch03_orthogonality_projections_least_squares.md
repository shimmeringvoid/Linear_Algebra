# Chapter 3: Orthogonality, Projections, Least Squares & $`A = QR`$

**Course:** Open-Source Linear Algebra (Math B6E — Strang Sequence)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** CC BY 4.0

---

## 3.1 Orthogonality of the Four Fundamental Subspaces

Chapter 2 counted the dimensions of the four subspaces. This chapter measures the angles between them, and every one of those angles is a right angle. Perpendicularity then solves a problem that elimination cannot touch: what to do with a system $`A\mathbf{x} = \mathbf{b}`$ that has no solution.

### Lengths, dot products and right angles

The **dot product** of two vectors in $`\mathbb{R}^n`$, written as a row times a column, is

```math
\mathbf{x}^T\mathbf{y} = x_1y_1 + x_2y_2 + \dots + x_ny_n
```

The **length** of a vector is $`\|\mathbf{x}\| = \sqrt{\mathbf{x}^T\mathbf{x}}`$, and two vectors are **orthogonal** (perpendicular) when $`\mathbf{x}^T\mathbf{y} = 0`$. The definition is the Pythagorean theorem in disguise. Expanding the square of a sum,

```math
\|\mathbf{x} + \mathbf{y}\|^2 = \|\mathbf{x}\|^2 + 2\,\mathbf{x}^T\mathbf{y} + \|\mathbf{y}\|^2
```

so the sides $`\mathbf{x}`$, $`\mathbf{y}`$ and $`\mathbf{x} + \mathbf{y}`$ satisfy $`a^2 + b^2 = c^2`$ exactly when the middle term vanishes. For example $`(1, 2, 2)`$ and $`(2, -2, 1)`$ are orthogonal, since $`2 - 4 + 2 = 0`$; each has length $`3`$, and their sum $`(3, 0, 3)`$ has length $`\sqrt{18}`$, with $`9 + 9 = 18`$.

### Orthogonal subspaces and complements

Two subspaces $`V`$ and $`W`$ are **orthogonal** when every vector in $`V`$ is orthogonal to every vector in $`W`$. In $`\mathbb{R}^3`$ a vertical line through the origin is orthogonal to the horizontal plane through the origin. But a wall and the floor of a room are *not* orthogonal subspaces, however perpendicular they look: they share a whole line of vectors, and a nonzero vector is never perpendicular to itself. Orthogonal subspaces can meet only in the zero vector.

> **Definition (Orthogonal complements).** Two subspaces $`V, W`$ are **orthogonal complements** ($`W = V^\perp`$) when every vector in $`V`$ is orthogonal to every vector in $`W`$ and $`\dim(V) + \dim(W) = n`$.

The condition on the dimensions says that $`W`$ is as large as an orthogonal subspace can be: $`V^\perp`$ contains *every* vector that is orthogonal to $`V`$. A line through the origin in $`\mathbb{R}^3`$ and the plane perpendicular to it are orthogonal complements ($`1 + 2 = 3`$). Two perpendicular lines in $`\mathbb{R}^3`$ are orthogonal, but they are not complements ($`1 + 1 \lt 3`$).

### The four subspaces meet at right angles

Look at $`A\mathbf{x} = \mathbf{0}`$ one row at a time. It says that the dot product of each row of $`A`$ with $`\mathbf{x}`$ is zero. So a vector in the null space is orthogonal to every row, and therefore to every combination of the rows: **the null space is orthogonal to the row space.** Their dimensions are $`n - r`$ and $`r`$, which add to $`n`$, so they are orthogonal complements in $`\mathbb{R}^n`$. The same argument applied to $`A^T`$ shows that the left null space and the column space are orthogonal complements in $`\mathbb{R}^m`$.

> **Theorem (Orthogonality of the four subspaces).** For every matrix $`A`$,
>
> ```math
> \text{Row}(A) \perp \text{Null}(A) \text{ in } \mathbb{R}^n, \qquad \text{Col}(A) \perp \text{Null}(A^T) \text{ in } \mathbb{R}^m
> ```
>
> and each pair consists of orthogonal complements.

These are the right angles drawn in the picture of the four subspaces in Section 2.2. Two consequences will be used again and again.

*Solvability.* The vector $`\mathbf{b}`$ is in the column space exactly when it is orthogonal to every vector in the left null space. This is the condition $`b_1 - b_2 + b_3 = 0`$ found in Section 2.2, where the left null space was spanned by $`(1, -1, 1)`$.

*Splitting.* Every vector $`\mathbf{x}`$ in $`\mathbb{R}^n`$ is, in exactly one way, a sum $`\mathbf{x} = \mathbf{x}_r + \mathbf{x}_n`$ of a vector in the row space and a vector in the null space. Since $`A\mathbf{x}_n = \mathbf{0}`$, the matrix sees only the row-space part: $`A\mathbf{x} = A\mathbf{x}_r`$.

#### Example 1: Checking the right angles

For the matrix of Section 2.2, the row space had the basis $`(1, 3, 0, 0)`$, $`(0, 0, 1, 2)`$ and the null space the basis $`(-3, 1, 0, 0)`$, $`(0, 0, -2, 1)`$. All four dot products between a vector of one basis and a vector of the other are zero; for instance

```math
(1, 3, 0, 0)\cdot(-3, 1, 0, 0) = -3 + 3 = 0, \qquad (0, 0, 1, 2)\cdot(0, 0, -2, 1) = -2 + 2 = 0
```

In $`\mathbb{R}^3`$ the left null space vector $`(1, -1, 1)`$ is orthogonal to both basis vectors of the column space: $`(1, -1, 1)\cdot(1, 2, 1) = 0`$ and $`(1, -1, 1)\cdot(1, 4, 3) = 0`$.

#### Example 2: Splitting a vector

Let $`A`$ be the $`1 \times 2`$ matrix with the single row $`(1, 2)`$. Its row space is the line through $`(1, 2)`$, and its null space is the perpendicular line through $`(-2, 1)`$. Split $`\mathbf{x} = (4, 3)`$ into its two parts.

The row-space part is a multiple $`c\,(1, 2)`$, and what is left over must be perpendicular to $`(1, 2)`$:

```math
(1, 2)\cdot\big((4, 3) - c\,(1, 2)\big) = 10 - 5c = 0, \qquad \text{so} \qquad c = 2
```

Therefore $`\mathbf{x}_r = (2, 4)`$ and $`\mathbf{x}_n = (4, 3) - (2, 4) = (2, -1)`$, which is $`-1`$ times $`(-2, 1)`$ and so lies in the null space. And $`A\mathbf{x} = 4 + 6 = 10`$ is the same as $`A\mathbf{x}_r = 2 + 8 = 10`$.

## 3.2 Orthogonal Projections & Least Squares

Measurements come with errors, and there are usually more of them than there are unknowns. The result is a system $`A\mathbf{x} = \mathbf{b}`$ with more equations than unknowns and no exact solution. We cannot give up, so we ask for the next best thing: the $`\mathbf{x}`$ that makes $`A\mathbf{x}`$ as close to $`\mathbf{b}`$ as possible. Finding it is a matter of dropping a perpendicular.

### Projection onto a line

Start with the simplest case. Given a nonzero vector $`\mathbf{a}`$ and any vector $`\mathbf{b}`$, find the point $`\mathbf{p}`$ on the line through $`\mathbf{a}`$ that is closest to $`\mathbf{b}`$. The point is some multiple $`\mathbf{p} = \hat{x}\,\mathbf{a}`$, and it is closest when the error $`\mathbf{e} = \mathbf{b} - \hat{x}\,\mathbf{a}`$ is perpendicular to the line:

```math
\mathbf{a}^T(\mathbf{b} - \hat{x}\,\mathbf{a}) = 0 \qquad \text{so} \qquad \hat{x} = \frac{\mathbf{a}^T\mathbf{b}}{\mathbf{a}^T\mathbf{a}}
```

Writing the projection as a matrix times $`\mathbf{b}`$ gives the **projection matrix** onto the line:

```math
\mathbf{p} = \mathbf{a}\,\hat{x} = \frac{\mathbf{a}\mathbf{a}^T}{\mathbf{a}^T\mathbf{a}}\,\mathbf{b} = P\mathbf{b}, \qquad P = \frac{\mathbf{a}\mathbf{a}^T}{\mathbf{a}^T\mathbf{a}}
```

Notice the difference between the two products: $`\mathbf{a}^T\mathbf{a}`$ is a number, while $`\mathbf{a}\mathbf{a}^T`$ is a column times a row, an $`n \times n`$ matrix.

![A line through the origin along the vector a, a vector b off the line, its projection p on the line, and the error vector e from p to b, at a right angle to the line.](../figures/la-line-projection.svg)

*Figure. Projection onto a line. The point of the line through a that is closest to b is p = x̂a, and the error e = b − p is perpendicular to the line. Here a = (4, 2) and b = (1, 3), so x̂ = ½, p = (2, 1) and e = (−1, 2).*

#### Example 3: Projecting onto a line

Project $`\mathbf{b} = (1, 3)`$ onto the line through $`\mathbf{a} = (4, 2)`$.

Here $`\mathbf{a}^T\mathbf{b} = 4 + 6 = 10`$ and $`\mathbf{a}^T\mathbf{a} = 16 + 4 = 20`$, so $`\hat{x} = \tfrac{1}{2}`$. The projection is $`\mathbf{p} = \tfrac{1}{2}(4, 2) = (2, 1)`$ and the error is $`\mathbf{e} = \mathbf{b} - \mathbf{p} = (-1, 2)`$. The error is perpendicular to $`\mathbf{a}`$, as it must be: $`(-1)(4) + (2)(2) = 0`$. The projection matrix is

```math
P = \frac{1}{20}\begin{bmatrix} 4 \\ 2 \end{bmatrix}\begin{bmatrix} 4 & 2 \end{bmatrix} = \frac{1}{5}\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}
```

and $`P\mathbf{b} = \tfrac{1}{5}(4 + 6,\ 2 + 3) = (2, 1)`$ again. The right triangle with sides $`\mathbf{p}`$, $`\mathbf{e}`$, $`\mathbf{b}`$ obeys Pythagoras: $`5 + 5 = 10`$.

### Projection onto a subspace

Now replace the line by the column space of a matrix $`A`$.

> **Theorem (The normal equations).** When $`A\mathbf{x} = \mathbf{b}`$ has no exact solution ($`\mathbf{b} \notin \text{Col}(A)`$), we project $`\mathbf{b}`$ orthogonally onto $`\text{Col}(A)`$ so that the error $`\mathbf{e} = \mathbf{b} - A\hat{\mathbf{x}}`$ lies in $`\text{Col}(A)^\perp = \text{Null}(A^T)`$:
>
> ```math
> A^T(\mathbf{b} - A\hat{\mathbf{x}}) = \mathbf{0} \implies \underbrace{A^T A\,\hat{\mathbf{x}} = A^T\mathbf{b}}_{\text{Normal Equations}}
> ```

![A plane representing the column space of A, a vector b rising out of it, its projection p lying in the plane, and the error vector e joining them at a right angle to the plane.](../figures/la-projection.svg)

*Figure. Least squares as a projection. The vector b is not in the column space, so the best we can do is its shadow p = Ax̂ there. What is left over, e = b − p, is perpendicular to the whole column space, and that perpendicularity is the normal equations.*

When $`A`$ has independent columns, $`A^T A`$ is invertible and the projection matrix onto $`\text{Col}(A)`$ is $`P = A(A^T A)^{-1}A^T`$ (satisfying $`P^T = P`$ and $`P^2 = P`$). Each of these claims has a short reason.

* *$`A^T A`$ is invertible.* If $`A^T A\mathbf{x} = \mathbf{0}`$, multiply on the left by $`\mathbf{x}^T`$: then $`\mathbf{x}^T A^T A\mathbf{x} = \|A\mathbf{x}\|^2 = 0`$, so $`A\mathbf{x} = \mathbf{0}`$, and independent columns force $`\mathbf{x} = \mathbf{0}`$.

* *The formula for $`P`$.* Solving the normal equations gives $`\hat{\mathbf{x}} = (A^T A)^{-1}A^T\mathbf{b}`$, and the projection is $`\mathbf{p} = A\hat{\mathbf{x}} = A(A^T A)^{-1}A^T\mathbf{b}`$.

* *$`P^2 = P`$.* Projecting a second time changes nothing, because $`\mathbf{p}`$ is already in the column space.

* *$`P^T = P`$.* Transposing $`A(A^T A)^{-1}A^T`$ reverses the three factors and gives the same matrix back, since $`A^T A`$ is symmetric.

A caution: $`(A^T A)^{-1}`$ cannot be split into $`A^{-1}(A^T)^{-1}`$. The matrix $`A`$ is rectangular and has no inverse. (If $`A`$ *is* square and invertible, its column space is everything, and the formula collapses to $`P = I`$.) The projection onto a line is the special case in which $`A`$ has the single column $`\mathbf{a}`$.

### Least squares

The projection answers the question this section began with. For any $`\mathbf{x}`$ at all, the vector $`\mathbf{b} - A\mathbf{x}`$ is the sum of $`\mathbf{e} = \mathbf{b} - \mathbf{p}`$, which is perpendicular to the column space, and $`\mathbf{p} - A\mathbf{x}`$, which lies in it. By Pythagoras,

```math
\|\mathbf{b} - A\mathbf{x}\|^2 = \|\mathbf{e}\|^2 + \|\mathbf{p} - A\mathbf{x}\|^2 \ \ge\ \|\mathbf{e}\|^2
```

with equality exactly when $`A\mathbf{x} = \mathbf{p}`$. So the solution $`\hat{\mathbf{x}}`$ of the normal equations makes the squared length of the error as small as it can be. It is called the **least-squares solution**. (Calculus reaches the same equations by setting the partial derivatives of $`\|\mathbf{b} - A\mathbf{x}\|^2`$ to zero.)

The most common use is fitting a straight line $`b = C + Dt`$ to data points $`(t_1, b_1), \dots, (t_m, b_m)`$. Asking the line to pass through every point is asking for $`m`$ equations in the two unknowns $`C`$ and $`D`$:

```math
\begin{bmatrix} 1 & t_1 \\ 1 & t_2 \\ \vdots & \vdots \\ 1 & t_m \end{bmatrix}\begin{bmatrix} C \\ D \end{bmatrix} = \begin{bmatrix} b_1 \\ b_2 \\ \vdots \\ b_m \end{bmatrix}
```

Unless the points happen to lie on a line, there is no solution, and we solve the normal equations instead. The components of the error $`\mathbf{e}`$ are the vertical distances from the points to the line, and least squares makes the sum of their squares a minimum.

![Four data points and the best-fit line y = 0.9 + 0.9 t, with a vertical segment from each point to the line.](../figures/la-least-squares-line.svg)

*Figure. Least squares in its everyday form. No line passes through all four points (0, 1), (1, 2), (2, 2), (3, 4); the least-squares line y = 0.9 + 0.9t makes the sum of the squares of the vertical misses as small as it can be.*

#### Example 4: The best line through three points

Fit a line $`b = C + Dt`$ to the points $`(-1, 1)`$, $`(0, 2)`$ and $`(1, 6)`$.

```math
A = \begin{bmatrix} 1 & -1 \\ 1 & 0 \\ 1 & 1 \end{bmatrix}, \qquad \mathbf{b} = \begin{bmatrix} 1 \\ 2 \\ 6 \end{bmatrix}, \qquad A^T A = \begin{bmatrix} 3 & 0 \\ 0 & 2 \end{bmatrix}, \qquad A^T\mathbf{b} = \begin{bmatrix} 9 \\ 5 \end{bmatrix}
```

The normal equations are $`3C = 9`$ and $`2D = 5`$, so the best line is $`b = 3 + \tfrac{5}{2}t`$. At the three times it takes the values $`\mathbf{p} = (\tfrac{1}{2}, 3, \tfrac{11}{2})`$, and it misses the data by $`\mathbf{e} = \mathbf{b} - \mathbf{p} = (\tfrac{1}{2}, -1, \tfrac{1}{2})`$. The error is orthogonal to both columns of $`A`$: its components add to zero, and $`(-1)(\tfrac{1}{2}) + (0)(-1) + (1)(\tfrac{1}{2}) = 0`$.

The arithmetic was easy for a reason. The times $`-1, 0, 1`$ average to zero, which makes the two columns of $`A`$ orthogonal, which makes $`A^T A`$ diagonal, so that $`C`$ and $`D`$ could be found separately. Section 3.3 arranges for this to happen every time.

Nothing in the method requires a straight line. To fit a parabola $`b = C + Dt + Et^2`$, give $`A`$ the three columns $`1`$, $`t`$, $`t^2`$. The word "linear" in linear least squares refers to the unknown coefficients, not to the shape of the curve.

## 3.3 Gram-Schmidt & $`A = QR`$ Factorization

Example 4 was easy because the columns of $`A`$ were orthogonal. This section makes every least-squares problem that easy, by trading the columns of $`A`$ for perpendicular unit vectors that span the same space.

### Orthonormal vectors and the matrix $`Q`$

Vectors $`\mathbf{q}_1, \dots, \mathbf{q}_n`$ are **orthonormal** when they are mutually perpendicular unit vectors:

```math
\mathbf{q}_i^T\mathbf{q}_j = \begin{cases} 0 & \text{if } i \neq j \\ 1 & \text{if } i = j \end{cases}
```

Put them into the columns of a matrix $`Q`$, and these conditions say exactly that $`Q^T Q = I`$. With $`Q`$ in place of $`A`$, every formula of Section 3.2 loses its inverse: the normal equations become $`\hat{\mathbf{x}} = Q^T\mathbf{b}`$, and the projection matrix becomes $`P = QQ^T`$. The projection itself is a sum of projections onto the separate lines,

```math
\mathbf{p} = \mathbf{q}_1(\mathbf{q}_1^T\mathbf{b}) + \mathbf{q}_2(\mathbf{q}_2^T\mathbf{b}) + \dots + \mathbf{q}_n(\mathbf{q}_n^T\mathbf{b})
```

When $`Q`$ is square it is called an **orthogonal matrix**, and then $`Q^T Q = I`$ says that $`Q^T = Q^{-1}`$: the inverse is simply the transpose. Rotations, reflections and permutation matrices are all orthogonal. Multiplying by an orthogonal matrix does not change lengths, since $`\|Q\mathbf{x}\|^2 = \mathbf{x}^T Q^T Q\mathbf{x} = \|\mathbf{x}\|^2`$, and that is why computations with $`Q`$ are numerically safe: errors are never magnified.

### The Gram–Schmidt process

Any independent vectors $`\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3, \dots`$ can be turned into orthonormal vectors that span the same space. The idea is to take the vectors one at a time, and from each new one subtract its projections onto the directions already found:

```math
\begin{aligned} \mathbf{w}_1 &= \mathbf{a}_1 \\ \mathbf{w}_2 &= \mathbf{a}_2 - (\mathbf{q}_1^T\mathbf{a}_2)\,\mathbf{q}_1 \\ \mathbf{w}_3 &= \mathbf{a}_3 - (\mathbf{q}_1^T\mathbf{a}_3)\,\mathbf{q}_1 - (\mathbf{q}_2^T\mathbf{a}_3)\,\mathbf{q}_2 \end{aligned} \qquad \text{with} \qquad \mathbf{q}_j = \frac{\mathbf{w}_j}{\|\mathbf{w}_j\|}
```

Each $`\mathbf{w}_j`$ is what remains of $`\mathbf{a}_j`$ after its components along the earlier $`\mathbf{q}`$'s have been removed, so it is perpendicular to all of them. Dividing by its length makes it a unit vector. The process cannot break down, because independence guarantees that no $`\mathbf{w}_j`$ is zero.

![Two vectors a 1 and a 2. The projection of a 2 onto a 1 is removed, leaving a vector perpendicular to a 1; unit vectors q 1 and q 2 point along a 1 and along that perpendicular.](../figures/la-gram-schmidt.svg)

*Figure. One step of Gram–Schmidt. Subtract from the second vector its projection onto the first: what remains is perpendicular to the first. Dividing each by its length gives the orthonormal pair q₁, q₂.*

#### Example 5: Gram–Schmidt on two vectors

Orthonormalize $`\mathbf{a}_1 = (1, 2, 2)`$ and $`\mathbf{a}_2 = (1, 0, 4)`$.

The first vector has length $`3`$, so $`\mathbf{q}_1 = \tfrac{1}{3}(1, 2, 2)`$. The component of $`\mathbf{a}_2`$ along it is $`\mathbf{q}_1^T\mathbf{a}_2 = \tfrac{1}{3}(1 + 0 + 8) = 3`$. Remove it:

```math
\mathbf{w}_2 = \begin{bmatrix} 1 \\ 0 \\ 4 \end{bmatrix} - 3\cdot\frac{1}{3}\begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix} = \begin{bmatrix} 0 \\ -2 \\ 2 \end{bmatrix}, \qquad \mathbf{q}_2 = \frac{\mathbf{w}_2}{\|\mathbf{w}_2\|} = \frac{1}{\sqrt{2}}\begin{bmatrix} 0 \\ -1 \\ 1 \end{bmatrix}
```

since $`\|\mathbf{w}_2\| = \sqrt{8} = 2\sqrt{2}`$. The two results are perpendicular, as promised: $`(1)(0) + (2)(-1) + (2)(1) = 0`$.

### The factorization $`A = QR`$

Gram–Schmidt, like elimination, is a factorization in disguise.

> **Factorization (A = QR).** Orthonormalizing the columns of $`A`$ produces an orthonormal matrix $`Q`$ ($`Q^T Q = I`$) and an upper-triangular matrix $`R`$ such that:
>
> ```math
> A = QR \implies R\hat{\mathbf{x}} = Q^T\mathbf{b}
> ```

The matrix $`R`$ records the numbers that Gram–Schmidt computed along the way. Its entry in row $`i`$, column $`j`$ is $`r_{ij} = \mathbf{q}_i^T\mathbf{a}_j`$, the component of $`\mathbf{a}_j`$ along $`\mathbf{q}_i`$. It is upper triangular because each $`\mathbf{a}_j`$ is a combination of $`\mathbf{q}_1, \dots, \mathbf{q}_j`$ only; the later $`\mathbf{q}`$'s are perpendicular to it. Its diagonal entries are the lengths $`\|\mathbf{w}_j\|`$. For Example 5,

```math
\underbrace{\begin{bmatrix} 1 & 1 \\ 2 & 0 \\ 2 & 4 \end{bmatrix}}_{A} = \underbrace{\begin{bmatrix} 1/3 & 0 \\ 2/3 & -1/\sqrt{2} \\ 2/3 & 1/\sqrt{2} \end{bmatrix}}_{Q}\ \underbrace{\begin{bmatrix} 3 & 3 \\ 0 & 2\sqrt{2} \end{bmatrix}}_{R}
```

For least squares, substitute $`A = QR`$ into the normal equations. Since $`A^T A = R^T Q^T Q R = R^T R`$, they become $`R^T R\,\hat{\mathbf{x}} = R^T Q^T\mathbf{b}`$, and cancelling the invertible matrix $`R^T`$ leaves $`R\hat{\mathbf{x}} = Q^T\mathbf{b}`$: a triangular system, solved by back substitution.

#### Example 6: Least squares by $`QR`$

With $`A = QR`$ as in Example 5, find the least-squares solution of $`A\mathbf{x} = \mathbf{b}`$ for $`\mathbf{b} = (3, 3, 0)`$.

First compute $`Q^T\mathbf{b}`$: its components are $`\mathbf{q}_1^T\mathbf{b} = \tfrac{1}{3}(3 + 6 + 0) = 3`$ and $`\mathbf{q}_2^T\mathbf{b} = \tfrac{1}{\sqrt{2}}(0 - 3 + 0) = -\tfrac{3}{\sqrt{2}}`$. Then solve $`R\hat{\mathbf{x}} = Q^T\mathbf{b}`$ from the bottom up:

```math
\begin{bmatrix} 3 & 3 \\ 0 & 2\sqrt{2} \end{bmatrix}\begin{bmatrix} \hat{x}_1 \\ \hat{x}_2 \end{bmatrix} = \begin{bmatrix} 3 \\ -3/\sqrt{2} \end{bmatrix} \qquad \text{gives} \qquad \hat{x}_2 = -\frac{3}{4}, \quad \hat{x}_1 = \frac{7}{4}
```

The projection is $`\mathbf{p} = A\hat{\mathbf{x}} = (1, \tfrac{7}{2}, \tfrac{1}{2})`$ and the error is $`\mathbf{e} = \mathbf{b} - \mathbf{p} = (2, -\tfrac{1}{2}, -\tfrac{1}{2})`$, which is orthogonal to both columns of $`A`$: $`2 - 1 - 1 = 0`$ and $`2 + 0 - 2 = 0`$.

On paper the normal equations and $`QR`$ give the same answer. On a computer $`QR`$ is the method of choice, because forming $`A^T A`$ squares the condition number of the problem (the measure of sensitivity met at the end of Chapter 1) and so doubles the number of digits lost to rounding. *(Build least-squares regressions and $`A = QR`$ in **Lab 3**.)*
