# Chapter 3 Solutions

### Exercise 1

**Set up the system.** If the line $`y = C + Dt`$ passed through all four points, it would satisfy four equations, one for each point:

```math
\begin{aligned}
C + 0\cdot D &= 1 \\
C + 1\cdot D &= 2 \\
C + 2\cdot D &= 2 \\
C + 3\cdot D &= 4
\end{aligned}
```

In matrix form this is $`A\mathbf{x} = \mathbf{b}`$ with

```math
A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \\ 1 & 3 \end{bmatrix},
\qquad
\mathbf{x} = \begin{bmatrix} C \\ D \end{bmatrix},
\qquad
\mathbf{b} = \begin{bmatrix} 1 \\ 2 \\ 2 \\ 4 \end{bmatrix}
```

Four equations in two unknowns have no exact solution here, because the points do not lie on one line. The least-squares solution $`\hat{\mathbf{x}}`$ solves the normal equations instead.

**Form $`A^T A`$.** Its entries are the dot products of the columns of $`A`$ with each other:

```math
\begin{aligned}
(\text{column 1})\cdot(\text{column 1}) &= 1 + 1 + 1 + 1 = 4 \\
(\text{column 1})\cdot(\text{column 2}) &= 0 + 1 + 2 + 3 = 6 \\
(\text{column 2})\cdot(\text{column 2}) &= 0 + 1 + 4 + 9 = 14
\end{aligned}
```

```math
A^T A = \begin{bmatrix} 4 & 6 \\ 6 & 14 \end{bmatrix}
```

**Form $`A^T\mathbf{b}`$.** Its entries are the dot products of the columns of $`A`$ with $`\mathbf{b}`$:

```math
\begin{aligned}
(\text{column 1})\cdot\mathbf{b} &= 1 + 2 + 2 + 4 = 9 \\
(\text{column 2})\cdot\mathbf{b} &= 0 + 2 + 4 + 12 = 18
\end{aligned}
```

```math
A^T\mathbf{b} = \begin{bmatrix} 9 \\ 18 \end{bmatrix}
```

**Solve the normal equations.**

```math
\begin{aligned}
4C + 6D &= 9 \\
6C + 14D &= 18
\end{aligned}
```

Multiply the first equation by $`3`$ and the second by $`2`$, so that both begin with $`12C`$:

```math
\begin{aligned}
12C + 18D &= 27 \\
12C + 28D &= 36
\end{aligned}
```

Subtract the first from the second:

```math
10D = 9 \qquad\Longrightarrow\qquad D = \frac{9}{10}
```

Substitute into $`4C + 6D = 9`$:

```math
4C = 9 - \frac{54}{10} = \frac{36}{10} \qquad\Longrightarrow\qquad C = \frac{9}{10}
```

**The line.**

```math
\hat{\mathbf{x}} = \begin{bmatrix} 9/10 \\ 9/10 \end{bmatrix}
\qquad\text{so}\qquad
y = 0.9 + 0.9\,t
```

### Exercise 2

**The fitted values.** The vector $`A\hat{\mathbf{x}}`$ holds the heights of the line $`y = 0.9 + 0.9\,t`$ at $`t = 0, 1, 2, 3`$:

```math
A\hat{\mathbf{x}} = \begin{bmatrix} 0.9 \\ 1.8 \\ 2.7 \\ 3.6 \end{bmatrix}
```

**The residual.** Subtract the fitted values from the data:

```math
\mathbf{e} = \mathbf{b} - A\hat{\mathbf{x}}
= \begin{bmatrix} 1 \\ 2 \\ 2 \\ 4 \end{bmatrix} - \begin{bmatrix} 0.9 \\ 1.8 \\ 2.7 \\ 3.6 \end{bmatrix}
= \begin{bmatrix} 0.1 \\ 0.2 \\ -0.7 \\ 0.4 \end{bmatrix}
```

**Orthogonal to the first column.** The first column of $`A`$ is all ones, so the dot product is the sum of the entries of $`\mathbf{e}`$:

```math
0.1 + 0.2 - 0.7 + 0.4 = 0
```

**Orthogonal to the second column.** The second column is $`(0, 1, 2, 3)`$:

```math
\begin{aligned}
&0(0.1) + 1(0.2) + 2(-0.7) + 3(0.4) \\
&\qquad= 0 + 0.2 - 1.4 + 1.2 \\
&\qquad= 0
\end{aligned}
```

Both dot products are zero, so $`A^T\mathbf{e} = \mathbf{0}`$.

**Why this had to happen.** The normal equations say exactly this. Rearranging $`A^T A\hat{\mathbf{x}} = A^T\mathbf{b}`$ gives

```math
A^T\left(\mathbf{b} - A\hat{\mathbf{x}}\right) = \mathbf{0}
```

The residual is perpendicular to the column space of $`A`$. That is what makes $`A\hat{\mathbf{x}}`$ the closest point to $`\mathbf{b}`$ in the column space.
