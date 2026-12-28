# Chapter 1 Solutions

### Exercise 1

**Part 1: factor $`A = LU`$.** Elimination subtracts multiples of each pivot row from the rows below it. The matrix that is left at the end is $`U`$, and the multipliers that were used go into $`L`$.

*Clear the first column.* The first pivot is $`2`$. The multipliers are the entries below it, divided by it:

```math
\ell_{21} = \frac{4}{2} = 2 \qquad\text{and}\qquad \ell_{31} = \frac{-2}{2} = -1
```

Subtract $`2`$ times row 1 from row 2, and subtract $`-1`$ times row 1 from row 3, which means adding row 1 to row 3:

```math
\begin{bmatrix} 2 & 1 & 1 \\ 4 & -6 & 0 \\ -2 & 7 & 2 \end{bmatrix}
\;\longrightarrow\;
\begin{bmatrix} 2 & 1 & 1 \\ 0 & -8 & -2 \\ 0 & 8 & 3 \end{bmatrix}
```

*Clear the second column.* The second pivot is $`-8`$, and the multiplier is

```math
\ell_{32} = \frac{8}{-8} = -1
```

Subtract $`-1`$ times row 2 from row 3, which means adding row 2 to row 3:

```math
\begin{bmatrix} 2 & 1 & 1 \\ 0 & -8 & -2 \\ 0 & 8 & 3 \end{bmatrix}
\;\longrightarrow\;
\begin{bmatrix} 2 & 1 & 1 \\ 0 & -8 & -2 \\ 0 & 0 & 1 \end{bmatrix}
```

*Read off the factors.* The upper triangular matrix that remains is $`U`$:

```math
U = \begin{bmatrix} 2 & 1 & 1 \\ 0 & -8 & -2 \\ 0 & 0 & 1 \end{bmatrix}
```

The matrix $`L`$ has ones on its diagonal and the three multipliers below it, each in the position it was used to clear:

```math
L = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ -1 & -1 & 1 \end{bmatrix}
```

**Check.** Multiplying the factors gives back $`A`$. For example, the last row of $`LU`$ is $`-1`$ times row 1 of $`U`$, minus row 2 of $`U`$, plus row 3 of $`U`$:

```math
\begin{aligned}
&-\begin{bmatrix} 2 & 1 & 1 \end{bmatrix} - \begin{bmatrix} 0 & -8 & -2 \end{bmatrix} + \begin{bmatrix} 0 & 0 & 1 \end{bmatrix} \\[4pt]
&\qquad= \begin{bmatrix} -2 & 7 & 2 \end{bmatrix}
\end{aligned}
```

which is the last row of $`A`$.

**Part 2: solve $`A\mathbf{x} = \mathbf{b}`$.** Since $`A = LU`$, the system is $`L(U\mathbf{x}) = \mathbf{b}`$. Write $`\mathbf{c} = U\mathbf{x}`$ and solve two triangular systems, one after the other.

*Forward substitution: solve $`L\mathbf{c} = \mathbf{b}`$.*

```math
\begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ -1 & -1 & 1 \end{bmatrix}
\begin{bmatrix} c_1 \\ c_2 \\ c_3 \end{bmatrix}
=
\begin{bmatrix} 5 \\ -2 \\ 9 \end{bmatrix}
```

Work from the top row down, substituting each value as soon as it is known:

```math
\begin{aligned}
c_1 &= 5 \\[4pt]
2(5) + c_2 &= -2 \quad\Longrightarrow\quad c_2 = -12 \\[4pt]
-(5) - (-12) + c_3 &= 9 \quad\Longrightarrow\quad c_3 = 2
\end{aligned}
```

*Back substitution: solve $`U\mathbf{x} = \mathbf{c}`$.*

```math
\begin{bmatrix} 2 & 1 & 1 \\ 0 & -8 & -2 \\ 0 & 0 & 1 \end{bmatrix}
\begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix}
=
\begin{bmatrix} 5 \\ -12 \\ 2 \end{bmatrix}
```

Work from the bottom row up, in the same way:

```math
\begin{aligned}
x_3 &= 2 \\[4pt]
-8x_2 - 2(2) &= -12 \quad\Longrightarrow\quad x_2 = 1 \\[4pt]
2x_1 + 1 + 2 &= 5 \quad\Longrightarrow\quad x_1 = 1
\end{aligned}
```

*The solution.*

```math
\mathbf{x} = \begin{bmatrix} 1 \\ 1 \\ 2 \end{bmatrix}
```

**Check.** Substituting into the original system, row by row:

```math
\begin{aligned}
2(1) + 1(1) + 1(2) &= 5 \\
4(1) - 6(1) + 0(2) &= -2 \\
-2(1) + 7(1) + 2(2) &= 9
\end{aligned}
```

### Exercise 2

**The column picture.** Multiplying a matrix by a vector produces a combination of the columns of the matrix. So the system asks for the combination of the two columns that produces the right-hand side:

```math
x_1\begin{bmatrix} 1 \\ 3 \end{bmatrix} + x_2\begin{bmatrix} 2 \\ 4 \end{bmatrix} = \begin{bmatrix} 5 \\ 11 \end{bmatrix}
```

**Solve.** Written out by rows, the two equations are

```math
\begin{aligned}
x_1 + 2x_2 &= 5 \\
3x_1 + 4x_2 &= 11
\end{aligned}
```

Subtract $`3`$ times the first equation from the second, which eliminates $`x_1`$:

```math
\begin{aligned}
(4 - 6)\,x_2 &= 11 - 15 \\
-2x_2 &= -4 \\
x_2 &= 2
\end{aligned}
```

Substitute back into the first equation:

```math
x_1 = 5 - 2(2) = 1
```

So $`x_1 = 1`$ and $`x_2 = 2`$.

**Check in the column picture.** One copy of the first column plus two copies of the second gives the right-hand side:

```math
1\begin{bmatrix} 1 \\ 3 \end{bmatrix} + 2\begin{bmatrix} 2 \\ 4 \end{bmatrix} = \begin{bmatrix} 1 + 4 \\ 3 + 8 \end{bmatrix} = \begin{bmatrix} 5 \\ 11 \end{bmatrix}
```
