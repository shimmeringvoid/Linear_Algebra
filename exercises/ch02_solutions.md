# Chapter 2 Solutions

### Exercise 1

**Step 1: reduce $`A`$ by elimination.**

*Clear the first column.* Subtract $`2`$ times row 1 from row 2, and $`3`$ times row 1 from row 3:

```math
\begin{bmatrix} 1 & 2 & 2 & 2 \\ 2 & 4 & 6 & 8 \\ 3 & 6 & 8 & 10 \end{bmatrix}
\;\longrightarrow\;
\begin{bmatrix} 1 & 2 & 2 & 2 \\ 0 & 0 & 2 & 4 \\ 0 & 0 & 2 & 4 \end{bmatrix}
```

*Clear below the second pivot.* The second column has no pivot, because its entries below row 1 are zero. The next pivot is the $`2`$ in the third column. Subtract row 2 from row 3:

```math
\begin{bmatrix} 1 & 2 & 2 & 2 \\ 0 & 0 & 2 & 4 \\ 0 & 0 & 0 & 0 \end{bmatrix}
```

*Continue to the reduced row echelon form.* Divide row 2 by $`2`$, then subtract $`2`$ times the new row 2 from row 1:

```math
R = \begin{bmatrix} 1 & 2 & 0 & -2 \\ 0 & 0 & 1 & 2 \\ 0 & 0 & 0 & 0 \end{bmatrix}
```

**Step 2: the rank.** There are two pivots, in columns 1 and 3. So

```math
r = 2
```

Columns 1 and 3 are the pivot columns, and columns 2 and 4 are the free columns.

**Step 3: the column space.** A basis is formed by the pivot columns of the original matrix $`A`$, not of $`R`$:

```math
\text{Col}(A):\qquad \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix},\ \begin{bmatrix} 2 \\ 6 \\ 8 \end{bmatrix}
```

**Step 4: the row space.** Row operations do not change the row space, so the nonzero rows of $`R`$ are a basis:

```math
\text{Row}(A):\qquad \begin{bmatrix} 1 \\ 2 \\ 0 \\ -2 \end{bmatrix},\ \begin{bmatrix} 0 \\ 0 \\ 1 \\ 2 \end{bmatrix}
```

**Step 5: the null space.** The equations $`R\mathbf{x} = \mathbf{0}`$ give the pivot variables in terms of the free variables $`x_2`$ and $`x_4`$:

```math
\begin{aligned}
x_1 &= -2x_2 + 2x_4 \\
x_3 &= -2x_4
\end{aligned}
```

Each free variable gives one special solution. Set that free variable to $`1`$ and the other to $`0`$:

```math
\begin{aligned}
x_2 = 1,\ x_4 = 0: &\qquad \mathbf{s}_1 = \begin{bmatrix} -2 \\ 1 \\ 0 \\ 0 \end{bmatrix} \\[6pt]
x_2 = 0,\ x_4 = 1: &\qquad \mathbf{s}_2 = \begin{bmatrix} 2 \\ 0 \\ -2 \\ 1 \end{bmatrix}
\end{aligned}
```

These two vectors are a basis for $`\text{Null}(A)`$.

**Step 6: the left null space.** It consists of the vectors $`\mathbf{y}`$ with $`A^T\mathbf{y} = \mathbf{0}`$, that is, the combinations of the rows of $`A`$ that give the zero row. Its dimension is $`m - r = 3 - 2 = 1`$, so one vector is enough.

Elimination already found the combination. Row 3 became zero after subtracting $`3`$ times row 1 and then the new row 2, which was row 2 minus $`2`$ times row 1. Altogether,

```math
\text{row } 3 - \text{row } 2 - \text{row } 1 = \mathbf{0}
```

Indeed, row 1 plus row 2 is

```math
\begin{bmatrix} 1 + 2 & 2 + 4 & 2 + 6 & 2 + 8 \end{bmatrix} = \begin{bmatrix} 3 & 6 & 8 & 10 \end{bmatrix}
```

which is row 3. The coefficients of the combination are the basis vector:

```math
\text{Null}(A^T):\qquad \begin{bmatrix} -1 \\ -1 \\ 1 \end{bmatrix}
```

### Exercise 2

The Rank-Nullity Theorem says that for a matrix with $`n`$ columns,

```math
\text{rank}(A) + \text{nullity}(A) = n
```

*The rank.* From Exercise 1, $`A`$ has two pivots, so $`\text{rank}(A) = 2`$.

*The nullity.* This is the dimension of the null space. Exercise 1 found a basis of two special solutions, one for each free column, so $`\text{nullity}(A) = 2`$.

*The number of columns.* $`A`$ is $`3 \times 4`$, so $`n = 4`$.

*Verify.*

```math
2 + 2 = 4
```

The theorem holds. In terms of columns, it says that each of the four columns is either a pivot column or a free column: two of each.

The same count works for the rows. The left null space has dimension $`1`$, and

```math
\text{rank}(A) + \dim \text{Null}(A^T) = 2 + 1 = 3 = m
```
