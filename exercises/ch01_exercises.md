# Chapter 1 Exercises: Linear Systems & $`A = LU`$

## Section 1.1: Row Picture vs. Column Picture

1. Describe the row picture and the column picture of the system

```math
\begin{aligned}
x + y &= 5 \\
x - y &= 1
\end{aligned}
```

and solve it.

2. Write $`A\mathbf{x} = \mathbf{b}`$ in the **column picture** for

```math
\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} 5 \\ 11 \end{bmatrix}
```

and solve.

3. Compute $`A\mathbf{x}`$ in two ways, first by rows (dot products) and then by columns (a combination of the columns), for

```math
A = \begin{bmatrix} 2 & -1 & 0 \\ 1 & 3 & 4 \end{bmatrix}
\qquad\text{and}\qquad
\mathbf{x} = \begin{bmatrix} 1 \\ 2 \\ -1 \end{bmatrix}
```

4. Let

```math
A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}
```

Which right-hand sides $`\mathbf{b}`$ make $`A\mathbf{x} = \mathbf{b}`$ solvable? Describe them geometrically. Then decide how many solutions there are for $`\mathbf{b} = (3, 6)`$ and for $`\mathbf{b} = (3, 5)`$.

5. Consider the system

```math
\begin{aligned}
x + 2y &= 3 \\
2x + cy &= 6
\end{aligned}
```

* (a) For which values of $`c`$ does it have exactly one solution? What is that solution?

   * (b) What happens when $`c = 4`$?

   * (c) Keep $`c = 4`$ and change the right-hand side $`6`$ to $`7`$. What happens now?

6. *(A mixing problem.)* One scoop of feed A contains $`2`$ g of protein and $`1`$ g of fat. One scoop of feed B contains $`1`$ g of protein and $`3`$ g of fat. How many scoops of each give exactly $`8`$ g of protein and $`9`$ g of fat? Set the problem up in the column picture before solving it.

## Section 1.2: Gaussian Elimination, REF & RREF

7. Solve by elimination and back substitution. Name the three pivots and the three multipliers.

```math
\begin{aligned}
x + 2y + z &= 8 \\
2x + 5y + 3z &= 21 \\
3x + y - z &= 2
\end{aligned}
```

8. Elimination runs into a zero in the pivot position in each of these systems. Decide whether the trouble is curable or permanent, and find all solutions.

```math
\text{(a)}\quad
\begin{aligned}
2y &= 4 \\
3x + y &= 5
\end{aligned}
```

```math
\text{(b)}\quad
\begin{aligned}
x + 2y &= 3 \\
2x + 4y &= 7
\end{aligned}
```

```math
\text{(c)}\quad
\begin{aligned}
x + 2y &= 3 \\
2x + 4y &= 6
\end{aligned}
```

9. Let

```math
A = \begin{bmatrix} 1 & 1 & 0 \\ 3 & 5 & 2 \\ 0 & 4 & 5 \end{bmatrix}
```

* (a) Write down the elimination matrix $`E_{21}`$ that subtracts $`3`$ times row 1 from row 2, and the matrix $`E_{32}`$ that subtracts $`2`$ times row 2 from row 3.

   * (b) Verify that $`E_{32}E_{21}A`$ is upper triangular.

   * (c) Multiply out the single matrix $`E = E_{32}E_{21}`$. Which of its entries is not one of the multipliers?

10. Decide whether each matrix is in row echelon form, in reduced row echelon form, or in neither. Give a reason.

```math
\text{(a)}\quad \begin{bmatrix} 1 & 2 & 0 & 3 \\ 0 & 0 & 1 & 4 \\ 0 & 0 & 0 & 0 \end{bmatrix}
```

```math
\text{(b)}\quad \begin{bmatrix} 2 & 1 & 3 \\ 0 & 0 & 5 \\ 0 & 0 & 0 \end{bmatrix}
```

```math
\text{(c)}\quad \begin{bmatrix} 1 & 0 & 2 \\ 0 & 0 & 0 \\ 0 & 1 & 3 \end{bmatrix}
```

```math
\text{(d)}\quad \begin{bmatrix} 0 & 1 & 4 \\ 1 & 0 & 2 \end{bmatrix}
```

11. Reduce the augmented matrix of the system to reduced row echelon form, and describe all of its solutions.

```math
\begin{aligned}
x + 2y - z &= 1 \\
2x + 4y + z &= 5
\end{aligned}
```

12. Find $`A^{-1}`$ by Gauss–Jordan elimination, and check your answer.

```math
A = \begin{bmatrix} 1 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 2 \end{bmatrix}
```

13. True or false? Give a reason or a counterexample.

   * (a) A square matrix with a zero on its main diagonal is singular.

   * (b) If a linear system has two different solutions, then it has infinitely many.

   * (c) Adding a multiple of one equation to another changes the solutions of a system.

   * (d) A system with more unknowns than equations cannot have exactly one solution.

14. *(Interpolation.)* Find the parabola $`y = a + bt + ct^2`$ that passes through the three points $`(0, 1)`$, $`(1, 2)`$ and $`(2, 7)`$.

## Section 1.3: Matrix Factorization: $`A = LU`$ and $`PA = LU`$

15. Factor

```math
A = \begin{bmatrix} 2 & 1 & 1 \\ 4 & -6 & 0 \\ -2 & 7 & 2 \end{bmatrix}
```

into $`A = LU`$ and solve

```math
A\mathbf{x} = \begin{bmatrix} 5 \\ -2 \\ 9 \end{bmatrix}
```

16. Let

```math
A = \begin{bmatrix} 1 & 2 \\ 3 & c \end{bmatrix}
```

* (a) For which number $`c`$ does elimination fail to produce two pivots?

   * (b) Factor $`A = LU`$ when $`c = 8`$.

17. The matrix

```math
A = \begin{bmatrix} 0 & 1 & 1 \\ 1 & 2 & 1 \\ 2 & 7 & 9 \end{bmatrix}
```

has a zero in the first pivot position, so it has no factorization $`A = LU`$. Find a permutation matrix $`P`$, and then $`L`$ and $`U`$, with $`PA = LU`$.

18. A matrix is given already factored:

```math
A = LU = \begin{bmatrix} 1 & 0 \\ 3 & 1 \end{bmatrix}\begin{bmatrix} 2 & 1 \\ 0 & 3 \end{bmatrix}
```

Using only $`L`$ and $`U`$, solve $`A\mathbf{x} = \mathbf{b}`$ for $`\mathbf{b} = (5, 18)`$ and again for $`\mathbf{b} = (0, -6)`$. Why is this cheaper than running elimination twice?

19. *(Find the error.)* A student factors

```math
A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}
```

and writes

```math
L = \begin{bmatrix} 1 & 0 \\ -3 & 1 \end{bmatrix}
\qquad\text{and}\qquad
U = \begin{bmatrix} 1 & 2 \\ 0 & -2 \end{bmatrix}
```

Show that $`LU \neq A`$, explain what went wrong, and give the correct $`L`$.

20. *(A warning from the computer.)* Solve the system

```math
\begin{aligned}
x + y &= 2 \\
x + 1.01\,y &= 2.01
\end{aligned}
```

Then change the right-hand side $`2.01`$ to $`2.02`$ and solve again. What do the two answers show about this system?
