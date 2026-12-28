# Chapter 4 Exercises: Determinants & Linear Transformations

## Section 4.1: Determinants & Volume Scaling

1. Compute $`\det(A)`$ for

```math
A = \begin{bmatrix} 3 & 1 \\ 1 & 2 \end{bmatrix}
```

By what factor does $`T(\mathbf{x}) = A\mathbf{x}`$ scale areas in $`\mathbb{R}^2`$?

2. Compute the determinant of

```math
A = \begin{bmatrix} 0 & 2 & 1 \\ 1 & 1 & 2 \\ 2 & 4 & 7 \end{bmatrix}
```

by elimination. Keep track of the row exchange.

3. Compute the determinant of

```math
A = \begin{bmatrix} 1 & 0 & 2 & 0 \\ 0 & 3 & 0 & 0 \\ 4 & 0 & 5 & 0 \\ 0 & 6 & 0 & 7 \end{bmatrix}
```

by cofactor expansion. Choose the rows or columns that make the work shortest.

4. The matrices $`A`$ and $`B`$ are $`3 \times 3`$, with $`\det(A) = 3`$ and $`\det(B) = -2`$. Find each determinant.

   * (a) $`\det(AB)`$

   * (b) $`\det(A^{-1})`$

   * (c) $`\det(2A)`$

   * (d) $`\det(A^TB^{-1})`$

   * (e) $`\det(B^3)`$

5. For which values of $`c`$ is this matrix singular?

```math
A = \begin{bmatrix} 1 & 1 & 1 \\ 1 & 2 & c \\ 1 & 4 & c^2 \end{bmatrix}
```

6. Use determinants to find each area.

   * (a) The parallelogram with vertices $`(0, 0)`$, $`(4, 1)`$, $`(6, 4)`$ and $`(2, 3)`$.

   * (b) The triangle with vertices $`(1, 1)`$, $`(5, 2)`$ and $`(3, 4)`$.

7. Three vectors that leave the origin are the edges of a slanted box, a parallelepiped.

   * (a) Find the volume of the box with the edges $`(1, 0, 2)`$, $`(0, 3, 1)`$ and $`(2, 1, 0)`$.

   * (b) Show that the box with the edges $`(1, 2, 3)`$, $`(4, 5, 6)`$ and $`(7, 8, 9)`$ has determinant zero. What does that say about the box?

8. Solve the system

```math
\begin{aligned}
3x + 2y &= 7 \\
x + 4y &= 9
\end{aligned}
```

by Cramer's rule. Then explain why Cramer's rule would be a poor way to solve a system of $`50`$ equations in $`50`$ unknowns.

9. Use the cofactor formula $`A^{-1} = C^T/\det(A)`$ to find the inverse of

```math
A = \begin{bmatrix} 2 & 1 & 0 \\ 1 & 1 & 1 \\ 0 & 1 & 3 \end{bmatrix}
```

Check the answer by multiplying.

10. True or false? Give a reason or a counterexample.

   * (a) $`\det(A + B) = \det(A) + \det(B)`$ for all square matrices $`A`$ and $`B`$ of the same size.

   * (b) If $`A`$ is $`3 \times 3`$, then $`\det(-A) = -\det(A)`$.

   * (c) If $`\det(A) = 0`$, then $`A`$ has a zero row or two equal rows.

   * (d) If every entry of $`A`$ is a whole number and $`\det(A) = 1`$, then every entry of $`A^{-1}`$ is a whole number.

11. Prove each statement.

   * (a) An orthogonal matrix $`Q`$, a square matrix with $`Q^TQ = I`$, has determinant $`1`$ or $`-1`$. Give an example of each.

   * (b) A $`3 \times 3`$ matrix with $`A^T = -A`$, a skew-symmetric matrix, has determinant zero.

## Section 4.2: Linear Transformations & Change of Basis

12. Which of these maps of $`\mathbb{R}^2`$ into itself are linear? Give the standard matrix of each one that is linear. For each one that is not, show a rule that fails.

   * (a) $`T(x, y) = (2x - y,\ x + 3y)`$

   * (b) $`T(x, y) = (x + 1,\ y)`$

   * (c) $`T(x, y) = (x^2,\ y)`$

   * (d) $`T(x, y) = (y,\ x)`$

13. Find the standard matrix of a counterclockwise rotation by $`\theta = \frac{\pi}{4}`$ in $`\mathbb{R}^2`$ and verify its determinant is $`1`$.

14. A linear transformation $`T`$ of $`\mathbb{R}^2`$ satisfies $`T(1, 1) = (5, 2)`$ and $`T(1, -1) = (1, 4)`$. Find its standard matrix, and find $`T(3, 1)`$.

15. Find the standard matrix of each transformation of the plane. Then find its determinant, and explain the value geometrically.

   * (a) The reflection across the line $`y = x`$.

   * (b) The projection onto the $`x`$-axis.

   * (c) The stretch that triples every $`x`$-coordinate and leaves every $`y`$-coordinate alone.

16. *(Order matters.)* In computer graphics a picture is moved by applying one transformation after another. Let $`R`$ be the rotation of the plane by $`90^\circ`$ counterclockwise, and let $`S`$ be the reflection across the $`x`$-axis.

   * (a) Find the standard matrices of $`R`$ and $`S`$.

   * (b) Find the matrix of "first $`S`$, then $`R`$", and the matrix of "first $`R`$, then $`S`$".

   * (c) The two answers are different. Describe each of them as a single transformation of the plane.

17. Let $`V`$ be the space of polynomials of degree at most two, with the basis $`1, t, t^2`$. The shift $`T`$ sends a polynomial $`p(t)`$ to $`p(t + 1)`$.

   * (a) Find the matrix of $`T`$ in this basis.

   * (b) Use the matrix to shift $`p(t) = 3 - 2t + t^2`$, and check the answer directly.

   * (c) Is $`T`$ invertible? If it is, what is the inverse transformation?

18. Let $`T(\mathbf{x}) = A\mathbf{x}`$ with

```math
A = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}
```

Find the matrix $`A' = P^{-1}AP`$ of $`T`$ in the basis $`\mathbf{b}_1 = (1, 1)`$, $`\mathbf{b}_2 = (1, -1)`$. What does the answer say about $`T`$?

19. *(Similar matrices.)* Suppose $`B = P^{-1}AP`$.

* (a) Show that $`\det(B) = \det(A)`$.

* (b) Show that $`B^2 = P^{-1}A^2P`$, so that $`A^2`$ and $`B^2`$ are similar as well.

* (c) Decide whether the two matrices below can be similar.

```math
\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}
\qquad\text{and}\qquad
\begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}
```

20. *(The area of an ellipse.)* The matrix

```math
A = \begin{bmatrix} 3 & 0 \\ 0 & 2 \end{bmatrix}
```

sends the unit disk $`u^2 + v^2 \le 1`$ to the region inside an ellipse.

* (a) Find the equation of the ellipse.

   * (b) Use the determinant of $`A`$ to find the area inside the ellipse.

   * (c) What is the area inside the ellipse $`x^2/a^2 + y^2/b^2 = 1`$?
