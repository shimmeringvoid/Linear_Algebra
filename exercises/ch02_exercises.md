# Chapter 2 Exercises: Four Fundamental Subspaces

## Section 2.1: Vector Spaces, Subspaces, Span, Independence & Basis

1. Which of these subsets of $`\mathbb{R}^2`$ are subspaces? For each one that is not, name a requirement that fails.

   * (a) All vectors $`(x, y)`$ with $`x = 2y`$.

   * (b) All vectors $`(x, y)`$ with $`x + 2y = 1`$.

   * (c) All vectors $`(x, y)`$ with $`xy = 0`$.

   * (d) All vectors $`(x, y)`$ with $`x^2 + y^2 \le 1`$.

2. Describe the span of each set of vectors in $`\mathbb{R}^3`$ geometrically: is it a point, a line, a plane, or all of $`\mathbb{R}^3`$?

   * (a) $`(1, 2, 3)`$

   * (b) $`(1, 0, 0)`$ and $`(0, 1, 0)`$

   * (c) $`(1, 1, 0)`$ and $`(2, 2, 0)`$

   * (d) $`(1, 0, 0)`$, $`(0, 1, 0)`$ and $`(1, 1, 0)`$

3. Let $`\mathbf{v}_1 = (1, 1, 0)`$ and $`\mathbf{v}_2 = (0, 1, 1)`$. Decide whether each vector is in the span of $`\mathbf{v}_1`$ and $`\mathbf{v}_2`$. If it is, write it as a combination of them.

   * (a) $`\mathbf{b} = (2, 5, 3)`$

   * (b) $`\mathbf{c} = (1, 1, 1)`$

4. Show that the vectors $`(1, 2, 3)`$, $`(4, 5, 6)`$ and $`(7, 8, 9)`$ are linearly dependent, and find a combination of them, with coefficients not all zero, that gives the zero vector.

5. For which values of $`t`$ are the vectors $`(1, 1, 0)`$, $`(1, 2, 1)`$ and $`(0, 1, t)`$ linearly independent?

6. Find a basis for the plane $`x - 2y + 3z = 0`$ in $`\mathbb{R}^3`$. What is its dimension?

7. The vectors $`\mathbf{w}_1 = (1, 1)`$ and $`\mathbf{w}_2 = (2, -1)`$ form a basis for $`\mathbb{R}^2`$. Find the coordinates of $`\mathbf{v} = (7, 4)`$ with respect to this basis.

8. True or false? Give a reason or a counterexample.

   * (a) Any three vectors in $`\mathbb{R}^2`$ are linearly dependent.

   * (b) If $`\mathbf{v}_1`$, $`\mathbf{v}_2`$, $`\mathbf{v}_3`$ are linearly dependent, then $`\mathbf{v}_3`$ is a combination of $`\mathbf{v}_1`$ and $`\mathbf{v}_2`$.

   * (c) A basis for $`\mathbb{R}^3`$ can contain the zero vector.

   * (d) Three vectors that span $`\mathbb{R}^3`$ are a basis for $`\mathbb{R}^3`$.

9. *(A space of matrices.)* Show that the symmetric $`2 \times 2`$ matrices form a subspace of the vector space of all $`2 \times 2`$ matrices. Find a basis for it. What is its dimension?

10. *(A space of polynomials.)* Show that $`1 + t`$, $`t + t^2`$ and $`1 + t^2`$ form a basis for the polynomials of degree at most two. Then write $`p(t) = 3 + 4t + 5t^2`$ as a combination of them.

## Section 2.2: Strang's Four Fundamental Subspaces

11. For

```math
A = \begin{bmatrix} 1 & 2 & 2 & 2 \\ 2 & 4 & 6 & 8 \\ 3 & 6 & 8 & 10 \end{bmatrix}
```

find the rank $`r`$ and bases for $`\text{Col}(A)`$, $`\text{Null}(A)`$, $`\text{Row}(A)`$, and $`\text{Null}(A^T)`$.

12. Verify the Rank-Nullity Theorem for the matrix $`A`$ of Exercise 11.

13. Find the special solutions of $`A\mathbf{x} = \mathbf{0}`$, and describe the null space, for

```math
A = \begin{bmatrix} 1 & 3 & 1 & 4 \\ 2 & 6 & 3 & 9 \end{bmatrix}
```

14. For the matrix $`A`$ of Exercise 13, find the complete solution of

```math
A\mathbf{x} = \begin{bmatrix} 5 \\ 12 \end{bmatrix}
```

in the form $`\mathbf{x} = \mathbf{x}_p + \mathbf{x}_n`$.

15. Let

```math
A = \begin{bmatrix} 1 & 1 & 2 \\ 1 & 2 & 3 \\ 2 & 3 & 5 \end{bmatrix}
```

* (a) Find the condition on $`\mathbf{b} = (b_1, b_2, b_3)`$ under which $`A\mathbf{x} = \mathbf{b}`$ can be solved.

   * (b) Use the condition to write down a basis for the left null space $`\text{Null}(A^T)`$.

16. A matrix $`A`$ has $`m`$ rows, $`n`$ columns and rank $`r`$. In each case, say how many solutions $`A\mathbf{x} = \mathbf{b}`$ can have, and give the dimension of the null space.

   * (a) $`m = 3`$, $`n = 3`$, $`r = 3`$

   * (b) $`m = 3`$, $`n = 5`$, $`r = 3`$

   * (c) $`m = 5`$, $`n = 3`$, $`r = 3`$

   * (d) $`m = 4`$, $`n = 4`$, $`r = 2`$

17. *(Build a matrix.)* Construct a $`3 \times 3`$ matrix whose column space contains $`(1, 1, 0)`$ and $`(0, 1, 1)`$ and whose null space contains $`(1, 1, 1)`$.

18. Can the column space of a square matrix be equal to its null space?

   * (a) Explain why this is impossible for a $`3 \times 3`$ matrix.

   * (b) Find a $`4 \times 4`$ matrix for which it happens.

19. *(Balancing a chemical equation.)* When methane burns, it combines with oxygen to form carbon dioxide and water:

```math
x_1\,\text{CH}_4 + x_2\,\text{O}_2 \;\longrightarrow\; x_3\,\text{CO}_2 + x_4\,\text{H}_2\text{O}
```

Write the conservation of carbon, hydrogen and oxygen atoms as a system $`A\mathbf{x} = \mathbf{0}`$, and find the smallest whole numbers that balance the equation.

20. The matrix $`A`$ below has the reduced row echelon form $`R`$:

```math
A = \begin{bmatrix} 1 & 2 \\ 3 & 6 \end{bmatrix}
\qquad\text{and}\qquad
R = \begin{bmatrix} 1 & 2 \\ 0 & 0 \end{bmatrix}
```

* (a) Show that $`A`$ and $`R`$ have the same row space and the same null space.

   * (b) Show that $`A`$ and $`R`$ have different column spaces.

   * (c) What do the two column spaces still have in common?
