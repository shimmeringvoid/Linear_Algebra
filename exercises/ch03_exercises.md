# Chapter 3 Exercises: Orthogonality, Least Squares & $`A = QR`$

## Section 3.1: Orthogonality of the Four Fundamental Subspaces

1. Let $`\mathbf{u} = (2, 3, 6)`$ and $`\mathbf{v} = (3, -6, 2)`$.

   * (a) Find the lengths $`\|\mathbf{u}\|`$ and $`\|\mathbf{v}\|`$.

   * (b) Show that $`\mathbf{u}`$ and $`\mathbf{v}`$ are orthogonal.

   * (c) Verify the Pythagorean theorem $`\|\mathbf{u} + \mathbf{v}\|^2 = \|\mathbf{u}\|^2 + \|\mathbf{v}\|^2`$ for these two vectors.

   * (d) Find the unit vector in the direction of $`\mathbf{u}`$.

2. Let $`\mathbf{x} = (c, 2, 1)`$ and $`\mathbf{y} = (c, -3, 2)`$.

   * (a) For which values of $`c`$ are $`\mathbf{x}`$ and $`\mathbf{y}`$ orthogonal?

   * (b) Is there a value of $`c`$ for which $`\mathbf{x}`$ and $`\mathbf{y}`$ are parallel?

3. Let $`V`$ be the plane in $`\mathbb{R}^4`$ spanned by $`(1, 1, 1, 1)`$ and $`(1, 2, 3, 4)`$. Find a basis for the orthogonal complement $`V^\perp`$. What is its dimension?

4. For the matrix

```math
A = \begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \end{bmatrix}
```

find a basis for each of the four fundamental subspaces. Then check the two right angles: the row space against the null space in $`\mathbb{R}^3`$, and the column space against the left null space in $`\mathbb{R}^2`$.

5. Let

```math
A = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \end{bmatrix}
```

* (a) Find a basis for the null space of $`A`$.

   * (b) Split $`\mathbf{x} = (3, 3, 0)`$ as $`\mathbf{x} = \mathbf{x}_r + \mathbf{x}_n`$, with $`\mathbf{x}_r`$ in the row space and $`\mathbf{x}_n`$ in the null space.

   * (c) Check that $`\mathbf{x}_r`$ and $`\mathbf{x}_n`$ are orthogonal, and that $`A\mathbf{x} = A\mathbf{x}_r`$.

6. True or false? Give a reason or a counterexample.

   * (a) If $`\mathbf{u}`$ is orthogonal to $`\mathbf{v}`$ and to $`\mathbf{w}`$, then $`\mathbf{u}`$ is orthogonal to every combination of $`\mathbf{v}`$ and $`\mathbf{w}`$.

   * (b) The $`xy`$-plane and the $`yz`$-plane are orthogonal subspaces of $`\mathbb{R}^3`$.

   * (c) If $`A\mathbf{x} = \mathbf{b}`$ has a solution and $`A^T\mathbf{y} = \mathbf{0}`$, then $`\mathbf{y}^T\mathbf{b} = 0`$.

   * (d) Every vector in the null space of a square matrix $`A`$ is orthogonal to every column of $`A`$.

## Section 3.2: Orthogonal Projections & Least Squares

7. Project $`\mathbf{b} = (2, 3, 4)`$ onto the line through $`\mathbf{a} = (1, 1, 1)`$. Find the number $`\hat{x}`$, the projection $`\mathbf{p}`$, the error $`\mathbf{e}`$ and the projection matrix $`P`$, and check that $`\mathbf{e}`$ is perpendicular to $`\mathbf{a}`$.

8. A projection matrix is a matrix $`P`$ with $`P^2 = P`$ and $`P^T = P`$.

   * (a) Show that if $`P`$ is a projection matrix, then so is $`I - P`$.

   * (b) If $`P`$ projects onto a subspace $`V`$, onto which subspace does $`I - P`$ project?

   * (c) Illustrate with the matrix $`P`$ of Exercise 7 and the vector $`\mathbf{b} = (2, 3, 4)`$.

9. Find the projection of $`\mathbf{b}`$ onto the column space of $`A`$ by solving the normal equations, where

```math
A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix}
\qquad\text{and}\qquad
\mathbf{b} = \begin{bmatrix} 6 \\ 0 \\ 0 \end{bmatrix}
```

Find $`\hat{\mathbf{x}}`$, $`\mathbf{p}`$ and $`\mathbf{e}`$, and check that $`\mathbf{e}`$ is orthogonal to both columns of $`A`$.

10. Find the least-squares line $`y = C + Dt`$ fitting $`(0, 1), (1, 2), (2, 2), (3, 4)`$ via the normal equations $`A^T A\hat{\mathbf{x}} = A^T\mathbf{b}`$.

11. Verify that the residual $`\mathbf{e} = \mathbf{b} - A\hat{\mathbf{x}}`$ of Exercise 10 is orthogonal to both columns of $`A`$.

12. *(The average is a least-squares answer.)* Four measurements of the same length give $`10.2`$, $`9.9`$, $`10.1`$ and $`9.8`$ centimeters.

   * (a) Asking one number $`C`$ to equal all four measurements is a system of four equations in one unknown. Write it as $`A\mathbf{x} = \mathbf{b}`$ and find the least-squares solution.

   * (b) Show that for any measurements $`b_1, \dots, b_m`$, the least-squares value of $`C`$ is their average.

13. *(Hooke's law.)* The extension $`y`$ of a spring is proportional to the force $`F`$ that stretches it: $`y = cF`$. Forces of $`1`$, $`2`$ and $`3`$ newtons produce measured extensions of $`2.1`$, $`3.8`$ and $`6.1`$ centimeters. Find the least-squares value of $`c`$. What extensions does the fitted model predict, and by how much does each measurement miss?

14. *(Find the error.)* A student simplifies the projection matrix like this:

```math
P = A(A^TA)^{-1}A^T = A\,A^{-1}(A^T)^{-1}A^T = I
```

and concludes that projecting a vector never changes it.

* (a) Which step is wrong, and why?

   * (b) Compute $`P`$ for the matrix $`A`$ whose single column is $`(1, 1)`$, and confirm that it is not the identity.

   * (c) For which matrices $`A`$ is the conclusion $`P = I`$ correct?

## Section 3.3: Gram-Schmidt & $`A = QR`$ Factorization

15. Let

```math
Q = \frac{1}{3}\begin{bmatrix} 1 & 2 & 2 \\ 2 & 1 & -2 \\ 2 & -2 & 1 \end{bmatrix}
```

* (a) Show that the columns of $`Q`$ are orthonormal, so that $`Q`$ is an orthogonal matrix.

   * (b) Solve $`Q\mathbf{x} = \mathbf{b}`$ for $`\mathbf{b} = (9, 0, 0)`$ without elimination.

   * (c) Check that $`\mathbf{x}`$ and $`\mathbf{b}`$ have the same length.

16. Apply the Gram–Schmidt process to $`\mathbf{a}_1 = (3, 4)`$ and $`\mathbf{a}_2 = (5, 0)`$. Then write the matrix $`A`$ with the columns $`\mathbf{a}_1`$ and $`\mathbf{a}_2`$ as $`A = QR`$.

17. Apply the Gram–Schmidt process to the columns of

```math
A = \begin{bmatrix} 2 & 0 & 3 \\ 2 & 3 & 3 \\ 1 & 3 & 6 \end{bmatrix}
```

and write $`A = QR`$.

18. *(Least squares by $`QR`$.)* The first two columns of the matrix of Exercise 17 form a matrix $`A`$ with the factorization $`A = QR`$, where

```math
A = \begin{bmatrix} 2 & 0 \\ 2 & 3 \\ 1 & 3 \end{bmatrix}, \quad
Q = \frac{1}{3}\begin{bmatrix} 2 & -2 \\ 2 & 1 \\ 1 & 2 \end{bmatrix}, \quad
R = \begin{bmatrix} 3 & 3 \\ 0 & 3 \end{bmatrix}
```

Take $`\mathbf{b} = (9, 0, 0)`$.

* (a) Find the least-squares solution $`\hat{\mathbf{x}}`$ from $`R\hat{\mathbf{x}} = Q^T\mathbf{b}`$.

   * (b) Find the projection $`\mathbf{p} = A\hat{\mathbf{x}}`$ and the error $`\mathbf{e} = \mathbf{b} - \mathbf{p}`$.

   * (c) Confirm $`\hat{\mathbf{x}}`$ by solving the normal equations $`A^TA\hat{\mathbf{x}} = A^T\mathbf{b}`$.

19. Let $`Q`$ be an orthogonal matrix: a square matrix with $`Q^TQ = I`$. Prove each statement.

   * (a) $`\|Q\mathbf{x}\| = \|\mathbf{x}\|`$ for every vector $`\mathbf{x}`$. Multiplying by $`Q`$ does not change lengths.

   * (b) $`(Q\mathbf{x})^T(Q\mathbf{y}) = \mathbf{x}^T\mathbf{y}`$ for all vectors $`\mathbf{x}`$ and $`\mathbf{y}`$. Multiplying by $`Q`$ does not change dot products, so it keeps right angles.

   * (c) If $`Q_1`$ and $`Q_2`$ are orthogonal matrices of the same size, then so is their product $`Q_1Q_2`$.

20. *(Reflections.)* Let $`\mathbf{u}`$ be a unit vector in $`\mathbb{R}^n`$, and let $`H = I - 2\mathbf{u}\mathbf{u}^T`$.

   * (a) Show that $`H`$ is symmetric and orthogonal, so that $`H^2 = I`$.

   * (b) Show that $`H\mathbf{u} = -\mathbf{u}`$, and that $`H\mathbf{v} = \mathbf{v}`$ for every vector $`\mathbf{v}`$ orthogonal to $`\mathbf{u}`$. Describe in words what $`H`$ does.

   * (c) Compute $`H`$ for $`\mathbf{u} = (\tfrac{3}{5}, \tfrac{4}{5})`$. Check that it sends $`(3, 4)`$ to $`(-3, -4)`$ and leaves $`(4, -3)`$ where it is.
