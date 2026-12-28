# Chapter 2 Solutions

## Section 2.1: Vector Spaces, Subspaces, Span, Independence & Basis

### Exercise 1

A subset of $`\mathbb{R}^2`$ is a subspace when it meets three requirements. It contains the zero vector. The sum of any two of its vectors stays in it. And every multiple of any of its vectors stays in it.

**(a)** *A subspace.* The set is the line $`x = 2y`$, which passes through the origin.

It contains the zero vector, since $`0 = 2(0)`$.

If $`(x_1, y_1)`$ and $`(x_2, y_2)`$ are on the line, then so is their sum:

```math
x_1 + x_2 = 2y_1 + 2y_2 = 2(y_1 + y_2)
```

And every multiple $`(kx, ky)`$ of a vector on the line is on the line:

```math
kx = k(2y) = 2(ky)
```

**(b)** *Not a subspace.* The zero vector does not satisfy the equation:

```math
0 + 2(0) = 0 \neq 1
```

A subspace must contain the zero vector. This set is a line that misses the origin, so it is not a subspace.

**(c)** *Not a subspace.* The equation $`xy = 0`$ says that $`x = 0`$ or $`y = 0`$, so the set is the two coordinate axes taken together.

It contains the zero vector, and a multiple of a vector on an axis is on the same axis. But the set is not closed under addition. The vectors $`(1, 0)`$ and $`(0, 1)`$ are in it, and their sum is

```math
(1, 0) + (0, 1) = (1, 1)
```

which is not in it, because $`1 \cdot 1 = 1 \neq 0`$.

**(d)** *Not a subspace.* The set is the disk of radius $`1`$ centered at the origin. It contains the zero vector, but it is not closed under multiplication by numbers. The vector $`(1, 0)`$ is in the disk. Twice that vector is $`(2, 0)`$, and

```math
2^2 + 0^2 = 4 \gt 1
```

so $`(2, 0)`$ is not in the disk.

A subspace that contains a nonzero vector contains the whole line through it, so a subspace can never be a bounded set, apart from the origin taken alone.

### Exercise 2

The span of a set of vectors is the set of all their combinations.

**(a)** *A line.* The combinations of a single nonzero vector are its multiples $`c\,(1, 2, 3)`$. They fill the line through the origin in the direction of $`(1, 2, 3)`$.

**(b)** *A plane.* The combinations are

```math
a\,(1, 0, 0) + b\,(0, 1, 0) = (a, b, 0)
```

Every vector whose third component is zero arises this way, and no other vector does. The span is the $`xy`$-plane, $`z = 0`$.

**(c)** *A line.* The second vector is twice the first:

```math
(2, 2, 0) = 2\,(1, 1, 0)
```

So it adds nothing new. Every combination is a multiple of $`(1, 1, 0)`$:

```math
a\,(1, 1, 0) + b\,(2, 2, 0) = (a + 2b)\,(1, 1, 0)
```

The span is the line through the origin in the direction of $`(1, 1, 0)`$. Two vectors span a plane only when they are independent.

**(d)** *A plane.* The third vector is the sum of the first two:

```math
(1, 1, 0) = (1, 0, 0) + (0, 1, 0)
```

So it already lies in the span of the first two, and adding it does not make the span grow. The span is the $`xy`$-plane again, as in part (b). Three vectors span all of $`\mathbb{R}^3`$ only when they are independent.

### Exercise 3

**The general combination.** With coefficients $`s`$ and $`t`$, a combination of $`\mathbf{v}_1`$ and $`\mathbf{v}_2`$ is

```math
s\begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix} + t\begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix} = \begin{bmatrix} s \\ s + t \\ t \end{bmatrix}
```

So a vector is in the span exactly when its middle component is the sum of the other two.

**(a)** *In the span.* The first and third components of $`\mathbf{b} = (2, 5, 3)`$ force $`s = 2`$ and $`t = 3`$. The middle component then has to be $`s + t = 5`$, and it is. So

```math
\mathbf{b} = 2\mathbf{v}_1 + 3\mathbf{v}_2
```

*Check.*

```math
2\begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix} + 3\begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 2 \\ 5 \\ 3 \end{bmatrix}
```

**(b)** *Not in the span.* The first and third components of $`\mathbf{c} = (1, 1, 1)`$ force $`s = 1`$ and $`t = 1`$. The middle component would then have to be $`s + t = 2`$, but it is $`1`$. The three equations cannot all hold, so $`\mathbf{c}`$ is not a combination of $`\mathbf{v}_1`$ and $`\mathbf{v}_2`$.

Geometrically, the span is the plane $`y = x + z`$ in $`\mathbb{R}^3`$. The vector $`\mathbf{b}`$ lies in that plane, and $`\mathbf{c}`$ does not.

### Exercise 4

**Set up.** Put the three vectors into the columns of a matrix:

```math
A = \begin{bmatrix} 1 & 4 & 7 \\ 2 & 5 & 8 \\ 3 & 6 & 9 \end{bmatrix}
```

A combination of the vectors with coefficients $`c_1`$, $`c_2`$, $`c_3`$ is the product $`A\mathbf{c}`$. So the vectors are dependent exactly when $`A\mathbf{c} = \mathbf{0}`$ has a solution other than $`\mathbf{c} = \mathbf{0}`$.

**Eliminate.** Subtract $`2`$ times row 1 from row 2, and $`3`$ times row 1 from row 3. Then subtract $`2`$ times the new row 2 from row 3:

```math
\begin{aligned}
A &\longrightarrow \begin{bmatrix} 1 & 4 & 7 \\ 0 & -3 & -6 \\ 0 & -6 & -12 \end{bmatrix} \\[6pt]
&\longrightarrow \begin{bmatrix} 1 & 4 & 7 \\ 0 & -3 & -6 \\ 0 & 0 & 0 \end{bmatrix}
\end{aligned}
```

**Count the pivots.** There are only two pivots, $`1`$ and $`-3`$, so the third column is a free column. A free column means that $`A\mathbf{c} = \mathbf{0}`$ has nonzero solutions. The three vectors are dependent.

**Find a combination.** Set the free variable $`c_3 = 1`$ and solve from the bottom up. Row 2 gives

```math
-3c_2 - 6 = 0 \qquad\Longrightarrow\qquad c_2 = -2
```

Row 1 gives

```math
c_1 + 4(-2) + 7 = 0 \qquad\Longrightarrow\qquad c_1 = 1
```

So one combination that gives the zero vector is

```math
\begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix} - 2\begin{bmatrix} 4 \\ 5 \\ 6 \end{bmatrix} + \begin{bmatrix} 7 \\ 8 \\ 9 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}
```

*Check, one component at a time.*

```math
\begin{aligned}
1 - 8 + 7 &= 0 \\
2 - 10 + 8 &= 0 \\
3 - 12 + 9 &= 0
\end{aligned}
```

Read another way, the combination says that the middle vector is the average of the other two.

### Exercise 5

**Set up.** Put the three vectors into the columns of a matrix. They are independent exactly when elimination finds three pivots.

```math
A = \begin{bmatrix} 1 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & t \end{bmatrix}
```

**Eliminate.** Subtract row 1 from row 2. Then subtract the new row 2 from row 3:

```math
\begin{aligned}
A &\longrightarrow \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 0 & 1 & t \end{bmatrix} \\[6pt]
&\longrightarrow \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & t - 1 \end{bmatrix}
\end{aligned}
```

**Read off the answer.** The first two pivots are $`1`$ and $`1`$. The third diagonal entry is $`t - 1`$, and it is a pivot only when it is not zero. So the vectors are independent exactly when

```math
t \neq 1
```

**The exceptional case.** When $`t = 1`$, the third vector is the second minus the first:

```math
\begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix} - \begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix}
```

Then the three vectors lie in one plane. For every other value of $`t`$ the third vector leaves that plane, and the three vectors are a basis for $`\mathbb{R}^3`$.

### Exercise 6

**Solve the equation for one variable.** The plane is the set of solutions of one equation in three unknowns, so two of the unknowns are free. Solve for $`x`$:

```math
x = 2y - 3z
```

**Write the general solution.** With $`y`$ and $`z`$ free,

```math
\begin{aligned}
\begin{bmatrix} x \\ y \\ z \end{bmatrix} &= \begin{bmatrix} 2y - 3z \\ y \\ z \end{bmatrix} \\[6pt]
&= y\begin{bmatrix} 2 \\ 1 \\ 0 \end{bmatrix} + z\begin{bmatrix} -3 \\ 0 \\ 1 \end{bmatrix}
\end{aligned}
```

**A basis.** Every vector of the plane is a combination of the two vectors in the last line, so they span the plane. They are independent, because neither is a multiple of the other. So they are a basis:

```math
\begin{bmatrix} 2 \\ 1 \\ 0 \end{bmatrix}, \qquad \begin{bmatrix} -3 \\ 0 \\ 1 \end{bmatrix}
```

**The dimension** of the plane is $`2`$, the number of vectors in a basis.

*Check.* Each basis vector satisfies $`x - 2y + 3z = 0`$:

```math
\begin{aligned}
2 - 2(1) + 3(0) &= 0 \\
-3 - 2(0) + 3(1) &= 0
\end{aligned}
```

The plane is the null space of the $`1 \times 3`$ matrix

```math
\begin{bmatrix} 1 & -2 & 3 \end{bmatrix}
```

and these two vectors are its special solutions. Other bases are possible: any two independent vectors of the plane will do.

### Exercise 7

**Set up.** The coordinates are the numbers $`c_1`$ and $`c_2`$ with

```math
c_1\begin{bmatrix} 1 \\ 1 \end{bmatrix} + c_2\begin{bmatrix} 2 \\ -1 \end{bmatrix} = \begin{bmatrix} 7 \\ 4 \end{bmatrix}
```

Row by row, this is the system

```math
\begin{aligned}
c_1 + 2c_2 &= 7 \\
c_1 - c_2 &= 4
\end{aligned}
```

**Solve.** Subtract the second equation from the first:

```math
3c_2 = 3 \qquad\Longrightarrow\qquad c_2 = 1
```

Then the second equation gives

```math
c_1 = 4 + 1 = 5
```

**Answer.** The coordinates of $`\mathbf{v}`$ with respect to this basis are $`(5, 1)`$:

```math
\mathbf{v} = 5\mathbf{w}_1 + \mathbf{w}_2
```

*Check.*

```math
5\begin{bmatrix} 1 \\ 1 \end{bmatrix} + \begin{bmatrix} 2 \\ -1 \end{bmatrix} = \begin{bmatrix} 7 \\ 4 \end{bmatrix}
```

The same vector has the coordinates $`(7, 4)`$ in the standard basis and $`(5, 1)`$ in this one. The vector has not changed. Only the description of it has.

### Exercise 8

**(a)** *True.* Put the three vectors into the columns of a $`2 \times 3`$ matrix $`A`$. It has two rows, so it has at most two pivots, and at least one of its three columns is a free column. Then $`A\mathbf{c} = \mathbf{0}`$ has a nonzero solution $`\mathbf{c}`$. Its entries are the coefficients of a combination of the three vectors that gives zero, and they are not all zero.

The same count shows that more than $`n`$ vectors in $`\mathbb{R}^n`$ are always dependent.

**(b)** *False.* Dependence says that *some* vector of the set is a combination of the others. It does not say that every vector is. Take

```math
\mathbf{v}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \quad \mathbf{v}_2 = \begin{bmatrix} 2 \\ 0 \end{bmatrix}, \quad \mathbf{v}_3 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}
```

These are dependent, because

```math
2\mathbf{v}_1 - \mathbf{v}_2 + 0\,\mathbf{v}_3 = \mathbf{0}
```

But every combination of $`\mathbf{v}_1`$ and $`\mathbf{v}_2`$ has second component zero, so $`\mathbf{v}_3`$ is not one of them.

**(c)** *False.* Every set that contains the zero vector is dependent. Give the zero vector the coefficient $`1`$ and every other vector the coefficient $`0`$:

```math
1 \cdot \mathbf{0} + 0\,\mathbf{v}_2 + 0\,\mathbf{v}_3 = \mathbf{0}
```

The coefficients are not all zero, and the combination is zero. A basis must be independent, so it cannot contain the zero vector.

**(d)** *True.* Put the three vectors into the columns of a $`3 \times 3`$ matrix $`A`$. They span $`\mathbb{R}^3`$, so the column space of $`A`$ has dimension $`3`$, and the rank of $`A`$ is $`3`$. Three pivots in three columns leave no free column, so $`A\mathbf{c} = \mathbf{0}`$ only when $`\mathbf{c} = \mathbf{0}`$. The vectors are independent, and independent vectors that span are a basis.

In $`\mathbb{R}^n`$, any $`n`$ vectors that span are independent, and any $`n`$ independent vectors span. With exactly $`n`$ vectors, each property brings the other with it.

### Exercise 9

A symmetric $`2 \times 2`$ matrix has equal entries off the diagonal:

```math
S = \begin{bmatrix} a & b \\ b & c \end{bmatrix}
```

**It is a subspace.** A matrix $`S`$ is symmetric when $`S^T = S`$. Check the three requirements with that test.

*The zero matrix* is symmetric.

*Sums.* If $`S`$ and $`T`$ are symmetric, then

```math
(S + T)^T = S^T + T^T = S + T
```

so $`S + T`$ is symmetric.

*Multiples.* If $`S`$ is symmetric and $`k`$ is a number, then

```math
(kS)^T = k\,S^T = kS
```

so $`kS`$ is symmetric.

**A basis.** Split the general symmetric matrix according to its three free entries:

```math
\begin{aligned}
\begin{bmatrix} a & b \\ b & c \end{bmatrix} &= a\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix} + b\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} \\[6pt]
&\quad + c\begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix}
\end{aligned}
```

The three matrices on the right span the symmetric matrices. They are independent, because the combination is the zero matrix only when $`a = b = c = 0`$. So they are a basis:

```math
\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}, \quad \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}, \quad \begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix}
```

**The dimension** is $`3`$.

The space of all $`2 \times 2`$ matrices has dimension $`4`$, one for each entry. Symmetry imposes one condition, that the two entries off the diagonal agree, and that removes one dimension.

### Exercise 10

**Turn the polynomials into vectors.** A polynomial $`a_0 + a_1 t + a_2 t^2`$ is determined by its three coefficients, so the polynomials of degree at most two form a space of dimension $`3`$, with the basis $`1`$, $`t`$, $`t^2`$. Listing the coefficients in that order, the three given polynomials become

```math
\begin{aligned}
1 + t \;&\longleftrightarrow\; (1, 1, 0) \\
t + t^2 \;&\longleftrightarrow\; (0, 1, 1) \\
1 + t^2 \;&\longleftrightarrow\; (1, 0, 1)
\end{aligned}
```

**They are a basis.** Three vectors in a space of dimension $`3`$ are a basis as soon as they are independent. Put them into the columns of a matrix and eliminate. Subtract row 1 from row 2, then subtract the new row 2 from row 3:

```math
\begin{aligned}
\begin{bmatrix} 1 & 0 & 1 \\ 1 & 1 & 0 \\ 0 & 1 & 1 \end{bmatrix} &\longrightarrow \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & -1 \\ 0 & 1 & 1 \end{bmatrix} \\[6pt]
&\longrightarrow \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & -1 \\ 0 & 0 & 2 \end{bmatrix}
\end{aligned}
```

There are three pivots, $`1`$, $`1`$ and $`2`$. So the three polynomials are independent, and they are a basis.

**Write $`p`$ in this basis.** We need numbers $`a`$, $`b`$, $`c`$ with

```math
a(1 + t) + b(t + t^2) + c(1 + t^2) = p(t)
```

Collect the powers of $`t`$ on the left side:

```math
(a + c) + (a + b)\,t + (b + c)\,t^2
```

Matching these coefficients with those of $`p(t) = 3 + 4t + 5t^2`$ gives three equations:

```math
\begin{aligned}
a + c &= 3 \\
a + b &= 4 \\
b + c &= 5
\end{aligned}
```

**Solve.** Add all three equations. Each unknown appears twice, so $`2(a + b + c) = 12`$, and

```math
a + b + c = 6
```

Subtract each of the three equations from this one in turn:

```math
\begin{aligned}
b &= 6 - 3 = 3 \\
c &= 6 - 4 = 2 \\
a &= 6 - 5 = 1
\end{aligned}
```

**Answer.**

```math
p(t) = (1 + t) + 3(t + t^2) + 2(1 + t^2)
```

*Check.* Expand the right side:

```math
\begin{aligned}
&1 + t + 3t + 3t^2 + 2 + 2t^2 \\
&\qquad= 3 + 4t + 5t^2
\end{aligned}
```

## Section 2.2: Strang's Four Fundamental Subspaces

### Exercise 11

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

### Exercise 12

The Rank-Nullity Theorem says that for a matrix with $`n`$ columns,

```math
\text{rank}(A) + \text{nullity}(A) = n
```

*The rank.* From Exercise 11, $`A`$ has two pivots, so $`\text{rank}(A) = 2`$.

*The nullity.* This is the dimension of the null space. Exercise 11 found a basis of two special solutions, one for each free column, so $`\text{nullity}(A) = 2`$.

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

### Exercise 13

**Step 1: reduce $`A`$.** Subtract $`2`$ times row 1 from row 2. Then subtract the new row 2 from row 1, which clears the entry above the second pivot:

```math
\begin{aligned}
A &\longrightarrow \begin{bmatrix} 1 & 3 & 1 & 4 \\ 0 & 0 & 1 & 1 \end{bmatrix} \\[6pt]
&\longrightarrow \begin{bmatrix} 1 & 3 & 0 & 3 \\ 0 & 0 & 1 & 1 \end{bmatrix} = R
\end{aligned}
```

**Step 2: pivot variables and free variables.** The pivots are in columns 1 and 3, so $`x_1`$ and $`x_3`$ are the pivot variables. Columns 2 and 4 have no pivot, so $`x_2`$ and $`x_4`$ are free.

The equations $`R\mathbf{x} = \mathbf{0}`$ give the pivot variables in terms of the free ones:

```math
\begin{aligned}
x_1 &= -3x_2 - 3x_4 \\
x_3 &= -x_4
\end{aligned}
```

**Step 3: the special solutions.** Set one free variable to $`1`$ and the other to $`0`$, each in turn.

With $`x_2 = 1`$ and $`x_4 = 0`$, the equations give $`x_1 = -3`$ and $`x_3 = 0`$.

With $`x_2 = 0`$ and $`x_4 = 1`$, they give $`x_1 = -3`$ and $`x_3 = -1`$.

```math
\mathbf{s}_1 = \begin{bmatrix} -3 \\ 1 \\ 0 \\ 0 \end{bmatrix}, \qquad \mathbf{s}_2 = \begin{bmatrix} -3 \\ 0 \\ -1 \\ 1 \end{bmatrix}
```

**Step 4: the null space.** Every solution of $`A\mathbf{x} = \mathbf{0}`$ is a combination of the special solutions, with the free variables as the coefficients:

```math
\mathbf{x} = x_2\,\mathbf{s}_1 + x_4\,\mathbf{s}_2
```

So $`\text{Null}(A)`$ is a plane through the origin inside $`\mathbb{R}^4`$. Its dimension is $`n - r = 4 - 2 = 2`$, one for each free column.

*Check.* Multiply $`A`$ by each special solution:

```math
\begin{aligned}
A\mathbf{s}_1 &= \begin{bmatrix} -3 + 3 \\ -6 + 6 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix} \\[6pt]
A\mathbf{s}_2 &= \begin{bmatrix} -3 - 1 + 4 \\ -6 - 3 + 9 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}
\end{aligned}
```

### Exercise 14

**Step 1: reduce the augmented matrix.** Carry the right-hand side along through the same two row operations as in Exercise 13. The augmented matrix is

```math
\left[\begin{array}{cccc|c} 1 & 3 & 1 & 4 & 5 \\ 2 & 6 & 3 & 9 & 12 \end{array}\right]
```

Subtract $`2`$ times row 1 from row 2:

```math
\left[\begin{array}{cccc|c} 1 & 3 & 1 & 4 & 5 \\ 0 & 0 & 1 & 1 & 2 \end{array}\right]
```

Subtract the new row 2 from row 1:

```math
\left[\begin{array}{cccc|c} 1 & 3 & 0 & 3 & 3 \\ 0 & 0 & 1 & 1 & 2 \end{array}\right]
```

**Step 2: a particular solution.** Set both free variables to zero, $`x_2 = x_4 = 0`$. The two rows then read $`x_1 = 3`$ and $`x_3 = 2`$:

```math
\mathbf{x}_p = \begin{bmatrix} 3 \\ 0 \\ 2 \\ 0 \end{bmatrix}
```

*Check.*

```math
A\mathbf{x}_p = \begin{bmatrix} 3 + 2 \\ 6 + 6 \end{bmatrix} = \begin{bmatrix} 5 \\ 12 \end{bmatrix}
```

**Step 3: add the null space.** If $`\mathbf{x}_n`$ is any vector of the null space, then

```math
A(\mathbf{x}_p + \mathbf{x}_n) = \mathbf{b} + \mathbf{0} = \mathbf{b}
```

so $`\mathbf{x}_p + \mathbf{x}_n`$ is a solution too, and every solution arises this way. Exercise 13 found the null space, so the complete solution is

```math
\mathbf{x} = \begin{bmatrix} 3 \\ 0 \\ 2 \\ 0 \end{bmatrix} + x_2\begin{bmatrix} -3 \\ 1 \\ 0 \\ 0 \end{bmatrix} + x_4\begin{bmatrix} -3 \\ 0 \\ -1 \\ 1 \end{bmatrix}
```

The first vector is one particular solution, and the other two terms sweep out the null space. Geometrically, the solutions form a plane in $`\mathbb{R}^4`$ that does not pass through the origin: it is the null space, shifted by $`\mathbf{x}_p`$.

### Exercise 15

**(a)** *Eliminate with a general right-hand side.* Carry $`b_1`$, $`b_2`$, $`b_3`$ along in the augmented matrix:

```math
\left[\begin{array}{ccc|c} 1 & 1 & 2 & b_1 \\ 1 & 2 & 3 & b_2 \\ 2 & 3 & 5 & b_3 \end{array}\right]
```

Subtract row 1 from row 2, and $`2`$ times row 1 from row 3:

```math
\left[\begin{array}{ccc|c} 1 & 1 & 2 & b_1 \\ 0 & 1 & 1 & b_2 - b_1 \\ 0 & 1 & 1 & b_3 - 2b_1 \end{array}\right]
```

Subtract the new row 2 from row 3:

```math
\left[\begin{array}{ccc|c} 1 & 1 & 2 & b_1 \\ 0 & 1 & 1 & b_2 - b_1 \\ 0 & 0 & 0 & b_3 - b_2 - b_1 \end{array}\right]
```

*Read the last row.* It says $`0 = b_3 - b_2 - b_1`$. The system can be solved exactly when that is true:

```math
b_3 = b_1 + b_2
```

This makes sense. Row 3 of $`A`$ is the sum of rows 1 and 2, so the third equation can hold only if its right-hand side is the sum of the other two.

The condition describes the column space of $`A`$: it is the plane $`b_3 = b_1 + b_2`$ in $`\mathbb{R}^3`$.

**(b)** *From the condition to the left null space.* The elimination shows which combination of the rows of $`A`$ is the zero row:

```math
\text{row } 3 - \text{row } 2 - \text{row } 1 = \mathbf{0}
```

The coefficients of that combination, listed in the order of the rows, form a vector $`\mathbf{y}`$ with $`\mathbf{y}^T A = \mathbf{0}^T`$, which is the same as $`A^T\mathbf{y} = \mathbf{0}`$:

```math
\mathbf{y} = \begin{bmatrix} -1 \\ -1 \\ 1 \end{bmatrix}
```

*It is a basis.* The matrix has two pivots, so $`r = 2`$, and the left null space has dimension $`m - r = 3 - 2 = 1`$. One nonzero vector of it is a basis.

*Check.* Take minus row 1, minus row 2, plus row 3, one column at a time:

```math
\begin{aligned}
-1 - 1 + 2 &= 0 \\
-1 - 2 + 3 &= 0 \\
-2 - 3 + 5 &= 0
\end{aligned}
```

The condition of part (a) is this same vector at work: $`A\mathbf{x} = \mathbf{b}`$ can be solved exactly when $`\mathbf{y}^T\mathbf{b} = -b_1 - b_2 + b_3`$ is zero.

### Exercise 16

Two facts settle every case.

*Uniqueness* is decided by the null space, whose dimension is $`n - r`$. A solution is the only one exactly when $`n - r = 0`$.

*Existence* is decided by the column space, which has dimension $`r`$ inside $`\mathbb{R}^m`$. Every right-hand side $`\mathbf{b}`$ can be reached exactly when $`r = m`$.

**(a)** Here $`r = m = n = 3`$. *Exactly one solution for every $`\mathbf{b}`$.* The null space has dimension $`3 - 3 = 0`$. The matrix is square with a full set of pivots, so it is invertible.

**(b)** Here $`r = m = 3`$ and $`n = 5`$. *Infinitely many solutions for every $`\mathbf{b}`$.* Every row has a pivot, so every $`\mathbf{b}`$ can be reached. The null space has dimension $`5 - 3 = 2`$, so each solution comes with a whole plane of others.

**(c)** Here $`r = n = 3`$ and $`m = 5`$. *No solution, or exactly one.* The null space has dimension $`3 - 3 = 0`$, so a solution is the only one whenever there is one. But the column space is only a three-dimensional subspace of $`\mathbb{R}^5`$, so most right-hand sides cannot be reached.

**(d)** Here $`r = 2`$ and $`m = n = 4`$. *No solution, or infinitely many.* The column space has dimension $`2`$ inside $`\mathbb{R}^4`$, so some right-hand sides cannot be reached. The null space has dimension $`4 - 2 = 2`$, so a solution never comes alone.

### Exercise 17

**Plan.** Use the two given vectors as the first two columns. Then the column space certainly contains them. Choose the third column so that $`(1, 1, 1)`$ is in the null space.

**The condition on the null space.** Multiplying a matrix by $`(1, 1, 1)`$ adds up its columns. So if the columns of $`A`$ are $`\mathbf{a}_1`$, $`\mathbf{a}_2`$, $`\mathbf{a}_3`$, the vector $`(1, 1, 1)`$ is in the null space exactly when

```math
\mathbf{a}_1 + \mathbf{a}_2 + \mathbf{a}_3 = \mathbf{0}
```

**Solve for the third column.**

```math
\begin{aligned}
\mathbf{a}_3 &= -\mathbf{a}_1 - \mathbf{a}_2 \\[4pt]
&= -\begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix} - \begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix} = \begin{bmatrix} -1 \\ -2 \\ -1 \end{bmatrix}
\end{aligned}
```

**The matrix.**

```math
A = \begin{bmatrix} 1 & 0 & -1 \\ 1 & 1 & -2 \\ 0 & 1 & -1 \end{bmatrix}
```

*Check the column space.* The vectors $`(1, 1, 0)`$ and $`(0, 1, 1)`$ are columns 1 and 2 of $`A`$, so they are in $`\text{Col}(A)`$.

*Check the null space.* Add across each row:

```math
A\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 + 0 - 1 \\ 1 + 1 - 2 \\ 0 + 1 - 1 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}
```

**Other answers.** The matrix is not the only one. For example, doubling the first column and taking $`\mathbf{a}_3 = -2\mathbf{a}_1 - \mathbf{a}_2`$ gives another matrix with both properties.

What cannot change is the rank. The column space contains two independent vectors, so $`r \ge 2`$. The null space contains a nonzero vector, so $`r \le 2`$. Every answer has rank exactly $`2`$.

### Exercise 18

**(a)** *Count dimensions.* For a $`3 \times 3`$ matrix of rank $`r`$,

```math
\dim \text{Col}(A) = r, \qquad \dim \text{Null}(A) = 3 - r
```

If the two subspaces were equal, they would have the same dimension:

```math
r = 3 - r \qquad\Longrightarrow\qquad r = \tfrac{3}{2}
```

A rank is a whole number, so this cannot happen. The same count rules out every square matrix of odd size.

**(b)** *What is needed.* For a $`4 \times 4`$ matrix the same count gives $`r = 4 - r`$, so $`r = 2`$. The column space and the null space must both be planes in $`\mathbb{R}^4`$, and they must be the same plane.

*An example.* Let the first two columns be zero, and let columns 3 and 4 be the first two standard basis vectors:

```math
A = \begin{bmatrix} 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{bmatrix}
```

*Its column space.* The columns are $`\mathbf{0}`$, $`\mathbf{0}`$, $`\mathbf{e}_1`$, $`\mathbf{e}_2`$. So the column space is spanned by $`\mathbf{e}_1 = (1, 0, 0, 0)`$ and $`\mathbf{e}_2 = (0, 1, 0, 0)`$.

*Its null space.* The equations $`A\mathbf{x} = \mathbf{0}`$ are

```math
x_3 = 0, \qquad x_4 = 0
```

with $`x_1`$ and $`x_2`$ free. So the null space consists of the vectors $`(x_1, x_2, 0, 0)`$, and that is the span of $`\mathbf{e}_1`$ and $`\mathbf{e}_2`$ again.

The two subspaces are equal.

*Why it works.* Every column of this matrix lies in its null space, and that says exactly that $`A`$ times $`A`$ is the zero matrix:

```math
A^2 = 0
```

A $`4 \times 4`$ matrix of rank $`2`$ with $`A^2 = 0`$ always has its column space equal to its null space: the column space sits inside the null space, and both have dimension $`2`$.

### Exercise 19

**Step 1: one equation for each element.** Count the atoms of each element on the two sides of the reaction.

*Carbon.* There is one atom in each $`\text{CH}_4`$ and one in each $`\text{CO}_2`$.

*Hydrogen.* There are four atoms in each $`\text{CH}_4`$ and two in each $`\text{H}_2\text{O}`$.

*Oxygen.* There are two atoms in each $`\text{O}_2`$. On the other side there are two in each $`\text{CO}_2`$ and one in each $`\text{H}_2\text{O}`$.

```math
\begin{aligned}
x_1 &= x_3 \\
4x_1 &= 2x_4 \\
2x_2 &= 2x_3 + x_4
\end{aligned}
```

**Step 2: write the equations as $`A\mathbf{x} = \mathbf{0}`$.** Move every term to the left side:

```math
\begin{bmatrix} 1 & 0 & -1 & 0 \\ 4 & 0 & 0 & -2 \\ 0 & 2 & -2 & -1 \end{bmatrix}
\begin{bmatrix} x_1 \\ x_2 \\ x_3 \\ x_4 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}
```

Balancing the reaction means finding a vector in the null space of $`A`$ whose entries are positive whole numbers.

**Step 3: solve.** There are three equations and four unknowns, so at least one variable is free. Take $`x_4`$ as the free variable. The second equation gives $`x_1`$, the first then gives $`x_3`$, and the third gives $`x_2`$:

```math
\begin{aligned}
x_1 &= \tfrac{1}{2}x_4 \\[2pt]
x_3 &= x_1 = \tfrac{1}{2}x_4 \\[2pt]
x_2 &= x_3 + \tfrac{1}{2}x_4 = x_4
\end{aligned}
```

So the null space is a line:

```math
\mathbf{x} = x_4\begin{bmatrix} 1/2 \\ 1 \\ 1/2 \\ 1 \end{bmatrix}
```

**Step 4: choose the smallest whole numbers.** Take $`x_4 = 2`$, which clears the fractions:

```math
\mathbf{x} = (1, 2, 1, 2)
```

The balanced equation is

```math
\text{CH}_4 + 2\,\text{O}_2 \;\longrightarrow\; \text{CO}_2 + 2\,\text{H}_2\text{O}
```

*Check.* Carbon: $`1`$ atom on each side. Hydrogen: $`4`$ atoms on each side. Oxygen: $`2 \cdot 2 = 4`$ atoms on the left, and $`2 + 2 = 4`$ on the right.

The null space is one-dimensional. That is why a reaction like this one balances in essentially one way: every solution is a multiple of this one.

### Exercise 20

**(a)** *The row spaces.* The rows of $`A`$ are $`(1, 2)`$ and $`(3, 6) = 3\,(1, 2)`$, so the row space of $`A`$ is the line through $`(1, 2)`$. The rows of $`R`$ are $`(1, 2)`$ and $`(0, 0)`$, and they span the same line.

*The null spaces.* Both $`A\mathbf{x} = \mathbf{0}`$ and $`R\mathbf{x} = \mathbf{0}`$ come down to the single equation

```math
x_1 + 2x_2 = 0
```

The second equation of $`A\mathbf{x} = \mathbf{0}`$ is three times the first, and the second equation of $`R\mathbf{x} = \mathbf{0}`$ is $`0 = 0`$. So both null spaces are the line through $`(-2, 1)`$.

This is no accident. A row operation replaces a row by a combination of rows, and it can be undone by another row operation. So row operations never change the row space, and they never change the solutions of $`A\mathbf{x} = \mathbf{0}`$.

**(b)** *The column spaces.* The columns of $`A`$ are $`(1, 3)`$ and $`(2, 6) = 2\,(1, 3)`$, so $`\text{Col}(A)`$ is the line through $`(1, 3)`$. The columns of $`R`$ are $`(1, 0)`$ and $`(2, 0)`$, so $`\text{Col}(R)`$ is the line through $`(1, 0)`$, the horizontal axis.

These are different lines. The vector $`(1, 3)`$ is in $`\text{Col}(A)`$ but not in $`\text{Col}(R)`$, since its second component is not zero.

**(c)** *What survives.* Two things carry over from $`A`$ to $`R`$.

*The dimension.* Both column spaces are lines. Their dimension is $`1`$, the rank.

*The relations between the columns.* In both matrices, column 2 is twice column 1:

```math
\begin{gathered}
\begin{bmatrix} 2 \\ 6 \end{bmatrix} = 2\begin{bmatrix} 1 \\ 3 \end{bmatrix} \quad\text{in } A \\[6pt]
\begin{bmatrix} 2 \\ 0 \end{bmatrix} = 2\begin{bmatrix} 1 \\ 0 \end{bmatrix} \quad\text{in } R
\end{gathered}
```

A relation between the columns is a vector of the null space, here $`(-2, 1)`$, and the null space did not change. In particular, the pivot columns stand in the same positions in $`A`$ and in $`R`$.

That is why a basis for $`\text{Col}(A)`$ is taken from the columns of $`A`$ itself, in the positions where $`R`$ has its pivots, and not from the columns of $`R`$.
