# Chapter 5 Exercises: Eigenvalues, Diagonalization & Markov Chains

## Section 5.1: The Eigenvalue Problem

1. Find the eigenvalues and eigenvectors of

```math
A = \begin{bmatrix} 2 & 3 \\ 4 & 1 \end{bmatrix}
```

Check the eigenvalues against the trace and the determinant.

2. Let

```math
A = \begin{bmatrix} 3 & 1 \\ 2 & 2 \end{bmatrix}
```

Which of the vectors $`(1, 1)`$, $`(2, 1)`$, $`(1, -2)`$ and $`(0, 0)`$ are eigenvectors of $`A`$? Give the eigenvalue of each one that is.

3. Find the eigenvalues of the triangular matrix

```math
A = \begin{bmatrix} 2 & 1 & 0 \\ 0 & 3 & 1 \\ 0 & 0 & 5 \end{bmatrix}
```

and an eigenvector for each of them.

4. Let

```math
A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}
```

* (a) Show that $`\lambda = 1`$ is an eigenvalue of $`A`$, and find a basis for its eigenspace. (Look at $`A - I`$.)

   * (b) Use the trace to find the remaining eigenvalue, and find an eigenvector for it.

5. A $`3 \times 3`$ matrix $`A`$ has the eigenvalues $`1`$, $`2`$ and $`-3`$.

   * (a) Find $`\det(A)`$ and $`\operatorname{tr}(A)`$.

   * (b) Find the eigenvalues of $`A^2`$.

   * (c) Find the eigenvalues of $`A^{-1}`$.

   * (d) Find the eigenvalues of $`A + 4I`$.

   * (e) Is $`A + 3I`$ invertible?

6. Let $`P`$ be the matrix that projects every vector of $`\mathbb{R}^3`$ onto the plane $`x + y + z = 0`$.

   * (a) Without computing $`P`$, find its eigenvalues and describe its eigenspaces.

   * (b) What are $`\operatorname{tr}(P)`$ and $`\det(P)`$?

   * (c) The matrix $`2P - I`$ reflects $`\mathbb{R}^3`$ across the plane. Find its eigenvalues and its determinant.

7. *(Find the error.)* A student is asked for the eigenvalues of

```math
A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}
```

The student subtracts $`3`$ times row 1 from row 2, obtains the triangular matrix

```math
U = \begin{bmatrix} 1 & 2 \\ 0 & -2 \end{bmatrix}
```

and reports the eigenvalues $`1`$ and $`-2`$, "the diagonal entries".

* (a) Show that neither $`1`$ nor $`-2`$ is an eigenvalue of $`A`$, and find the true eigenvalues.

   * (b) What went wrong?

   * (c) What do the student's two numbers have in common with the true eigenvalues?

## Section 5.2: Diagonalization & Matrix Powers

8. Diagonalize the matrix

```math
A = \begin{bmatrix} 1 & 2 \\ 3 & 2 \end{bmatrix}
```

That is, find $`P`$ and $`D`$ with $`A = PDP^{-1}`$. Check the answer by multiplying out.

9. Use the diagonalization of Exercise 8 to find a formula for $`A^k`$. Then compute $`A^4`$ from the formula, and check it by squaring $`A^2`$.

10. Decide whether each matrix can be diagonalized using real numbers. Explain.

```math
\text{(a)}\quad \begin{bmatrix} 3 & 1 \\ 0 & 3 \end{bmatrix}
\qquad\quad
\text{(b)}\quad \begin{bmatrix} 3 & 1 \\ 0 & 2 \end{bmatrix}
```

```math
\text{(c)}\quad \begin{bmatrix} 3 & 0 \\ 0 & 3 \end{bmatrix}
\qquad\quad
\text{(d)}\quad \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}
```

11. True or false? Give a reason or a counterexample.

   * (a) Every invertible matrix can be diagonalized.

   * (b) Every matrix that can be diagonalized is invertible.

   * (c) If $`A`$ can be diagonalized, then so can $`A^2`$.

   * (d) A $`3 \times 3`$ matrix with the eigenvalues $`1`$, $`2`$ and $`3`$ can be diagonalized.

12. Construct a $`2 \times 2`$ matrix that has the eigenvalue $`2`$ with eigenvector $`(1, 1)`$ and the eigenvalue $`5`$ with eigenvector $`(1, 2)`$. Check the answer.

13. A sequence is defined by $`G_0 = 0`$, $`G_1 = 1`$ and the rule $`G_{k+2} = G_{k+1} + 2G_k`$. It begins $`0, 1, 1, 3, 5, 11, 21`$.

   * (a) Write the rule as $`\mathbf{u}_{k+1} = A\mathbf{u}_k`$ for the vectors $`\mathbf{u}_k = (G_{k+1}, G_k)`$.

   * (b) Find the eigenvalues and eigenvectors of $`A`$.

   * (c) Find a formula for $`G_k`$, and check it against the terms listed above.

## Section 5.3: Discrete Dynamical Systems & Markov Chains

14. Find the eigenvalues and steady-state probability vector $`\mathbf{q}`$ of the Markov matrix

```math
M = \begin{bmatrix} 0.8 & 0.3 \\ 0.2 & 0.7 \end{bmatrix}
```

15. For the Markov matrix $`M`$ of Exercise 14, use $`M = PDP^{-1}`$ to explain why $`M^k \mathbf{u}_0 \to \mathbf{q}`$ as $`k \to \infty`$.

16. For each matrix $`A`$, describe the long-term behavior of $`\mathbf{u}_{k+1} = A\mathbf{u}_k`$. Does $`\mathbf{u}_k`$ approach zero from every starting point, approach a steady state, grow without bound, or do none of these?

```math
\text{(a)}\quad \begin{bmatrix} 0.5 & 0.2 \\ 0 & 0.9 \end{bmatrix}
\qquad\quad
\text{(b)}\quad \begin{bmatrix} 1.1 & 0 \\ 0.3 & 0.4 \end{bmatrix}
```

```math
\text{(c)}\quad \begin{bmatrix} 0.6 & 0.4 \\ 0.4 & 0.6 \end{bmatrix}
\qquad\quad
\text{(d)}\quad \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}
```

17. *(Bike sharing.)* A city has $`200`$ shared bikes and two stations, A and B. Each day, $`30\%`$ of the bikes that start the day at A end it at B, and $`10\%`$ of the bikes that start at B end at A. The rest return to the station where they started.

   * (a) Write the Markov matrix $`M`$. Find its eigenvalues and the long-run number of bikes at each station.

   * (b) On day $`0`$ all $`200`$ bikes are at A. Find a formula for the numbers of bikes at the two stations after $`k`$ days, and check it for $`k = 1`$ and $`k = 2`$.

   * (c) After how many days is the number of bikes at A within $`5`$ of its long-run value?

18. *(Three states.)* A robot vacuum cleaner moves among three rooms. Each minute it stays in the room it is in with probability $`\tfrac{1}{2}`$, and it moves to each of the other two rooms with probability $`\tfrac{1}{4}`$.

   * (a) Write the Markov matrix $`M`$.

   * (b) Show that $`\mathbf{q} = (\tfrac{1}{3}, \tfrac{1}{3}, \tfrac{1}{3})`$ is the steady state.

   * (c) Find the other eigenvalues of $`M`$. (Look at $`M - \tfrac{1}{4}I`$.) How quickly does the chain approach the steady state?

19. Let $`M`$ be a Markov matrix. Prove each statement.

   * (a) For every vector $`\mathbf{u}`$, the components of $`M\mathbf{u}`$ add up to the same total as the components of $`\mathbf{u}`$.

   * (b) If $`M\mathbf{v} = \lambda\mathbf{v}`$ with $`\lambda \neq 1`$, then the components of $`\mathbf{v}`$ add up to zero.

   * (c) Suppose $`\mathbf{u}_0 = c_1\mathbf{q} + c_2\mathbf{v}_2 + \dots + c_n\mathbf{v}_n`$, where $`\mathbf{q}`$ is the steady-state vector, whose components add up to $`1`$, and $`\mathbf{v}_2, \dots, \mathbf{v}_n`$ are eigenvectors for eigenvalues different from $`1`$. Then $`c_1`$ is the sum of the components of $`\mathbf{u}_0`$.

20. *(A growing population.)* A population of animals is counted once a year, as a vector $`\mathbf{u} = (\text{juveniles}, \text{adults})`$. Each adult produces $`3`$ juveniles a year. Half of the juveniles survive to become adults, and half of the adults survive the year. So $`\mathbf{u}_{k+1} = A\mathbf{u}_k`$ with

```math
A = \begin{bmatrix} 0 & 3 \\ 0.5 & 0.5 \end{bmatrix}
```

* (a) Find the eigenvalues and eigenvectors of $`A`$.

   * (b) Starting from $`100`$ adults and no juveniles, $`\mathbf{u}_0 = (0, 100)`$, find a formula for $`\mathbf{u}_k`$. Check it for $`k = 1`$ and $`k = 2`$.

   * (c) In the long run, by what factor does the population grow each year, and what is the ratio of juveniles to adults?
