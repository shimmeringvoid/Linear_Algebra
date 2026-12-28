# Chapter 6 Solutions

## Section 6.1: The Spectral Theorem for Real Symmetric Matrices

### Exercise 1

**Step 1: the eigenvalues.**

```math
\begin{aligned}
\det(A - \lambda I) &= (4 - \lambda)^2 - 1 \\
&= \lambda^2 - 8\lambda + 15 \\
&= (\lambda - 5)(\lambda - 3)
\end{aligned}
```

So $`\lambda_1 = 5`$ and $`\lambda_2 = 3`$. Both are real, as the Spectral Theorem promises.

**Step 2: the eigenvectors.** For $`\lambda_1 = 5`$,

```math
A - 5I = \begin{bmatrix} -1 & 1 \\ 1 & -1 \end{bmatrix}
```

gives $`v_1 = v_2`$, so an eigenvector is $`(1, 1)`$. For $`\lambda_2 = 3`$,

```math
A - 3I = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}
```

gives $`v_1 = -v_2`$, so an eigenvector is $`(1, -1)`$.

The two eigenvectors are perpendicular, as they must be for a symmetric matrix with different eigenvalues: $`(1)(1) + (1)(-1) = 0`$.

**Step 3: make them unit vectors.** Each has length $`\sqrt{2}`$:

```math
\mathbf{q}_1 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix}, \qquad \mathbf{q}_2 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ -1 \end{bmatrix}
```

**Step 4: the matrices $`Q`$ and $`\Lambda`$.**

```math
Q = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}, \qquad \Lambda = \begin{bmatrix} 5 & 0 \\ 0 & 3 \end{bmatrix}
```

The columns of $`Q`$ are orthonormal, so $`Q`$ is orthogonal and $`Q^{-1} = Q^T`$. No inverse has to be computed.

**Step 5: check.** The product $`Q\Lambda`$ multiplies the columns of $`Q`$ by $`5`$ and by $`3`$:

```math
Q\Lambda = \frac{1}{\sqrt{2}}\begin{bmatrix} 5 & 3 \\ 5 & -3 \end{bmatrix}
```

Multiply by $`Q^T`$. The two factors $`\tfrac{1}{\sqrt{2}}`$ combine to $`\tfrac{1}{2}`$:

```math
\begin{aligned}
Q\Lambda Q^T &= \frac{1}{2}\begin{bmatrix} 5 & 3 \\ 5 & -3 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} \\[6pt]
&= \frac{1}{2}\begin{bmatrix} 8 & 2 \\ 2 & 8 \end{bmatrix} = \begin{bmatrix} 4 & 1 \\ 1 & 4 \end{bmatrix}
\end{aligned}
```

That is $`A`$.

### Exercise 2

**(a)** *The two projections.* Exercise 1 found $`\mathbf{q}_1 = \tfrac{1}{\sqrt{2}}(1, 1)`$ and $`\mathbf{q}_2 = \tfrac{1}{\sqrt{2}}(1, -1)`$. A column times a row gives a matrix:

```math
\begin{gathered}
\mathbf{q}_1\mathbf{q}_1^T = \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} \\[8pt]
\mathbf{q}_2\mathbf{q}_2^T = \frac{1}{2}\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}
\end{gathered}
```

The first projects onto the line through $`(1, 1)`$, and the second onto the perpendicular line through $`(1, -1)`$.

*The sum.* With $`\lambda_1 = 5`$ and $`\lambda_2 = 3`$,

```math
A = \frac{5}{2}\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} + \frac{3}{2}\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}
```

*Check.* The diagonal entries are $`\tfrac{5}{2} + \tfrac{3}{2} = 4`$, and the other two are $`\tfrac{5}{2} - \tfrac{3}{2} = 1`$.

In words: $`A`$ splits a vector into its parts along the two perpendicular lines, multiplies the first part by $`5`$ and the second by $`3`$, and adds the results.

**(b)** *Invert each eigenvalue.* The inverse has to undo that: it divides the first part by $`5`$ and the second part by $`3`$. So it is the same sum with $`1/\lambda`$ in place of $`\lambda`$:

```math
\begin{aligned}
A^{-1} &= \frac{1}{5}\,\mathbf{q}_1\mathbf{q}_1^T + \frac{1}{3}\,\mathbf{q}_2\mathbf{q}_2^T \\[6pt]
&= \frac{1}{10}\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} + \frac{1}{6}\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}
\end{aligned}
```

Add the two matrices. The diagonal entries are $`\tfrac{1}{10} + \tfrac{1}{6} = \tfrac{4}{15}`$, and the other two are $`\tfrac{1}{10} - \tfrac{1}{6} = -\tfrac{1}{15}`$:

```math
A^{-1} = \frac{1}{15}\begin{bmatrix} 4 & -1 \\ -1 & 4 \end{bmatrix}
```

*Check.*

```math
\begin{aligned}
AA^{-1} &= \frac{1}{15}\begin{bmatrix} 16 - 1 & -4 + 4 \\ 4 - 4 & -1 + 16 \end{bmatrix} \\[6pt]
&= \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}
\end{aligned}
```

The answer also agrees with the usual formula for the inverse of a $`2 \times 2`$ matrix: the determinant of $`A`$ is $`16 - 1 = 15`$.

### Exercise 3

**The eigenvector for $`\lambda = 4`$.** Each row of $`A`$ adds up to $`4`$, so $`A`$ sends $`(1, 1, 1)`$ to $`(4, 4, 4)`$. The eigenvector is $`(1, 1, 1)`$, of length $`\sqrt{3}`$:

```math
\mathbf{q}_1 = \frac{1}{\sqrt{3}}\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}
```

**The eigenspace for $`\lambda = 1`$.** Every entry of $`A - I`$ is $`1`$, so its null space is the plane

```math
v_1 + v_2 + v_3 = 0
```

Every nonzero vector of this plane is an eigenvector for $`\lambda = 1`$. The plane is perpendicular to $`(1, 1, 1)`$, so whatever we choose from it is perpendicular to $`\mathbf{q}_1`$ already.

**Two perpendicular vectors in the plane.** The special solutions $`(-1, 1, 0)`$ and $`(-1, 0, 1)`$ are a basis of the plane, but they are not perpendicular to each other: their dot product is $`1`$. So we choose with more care.

*The first.* Take $`(1, -1, 0)`$, of length $`\sqrt{2}`$:

```math
\mathbf{q}_2 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ -1 \\ 0 \end{bmatrix}
```

*The second.* Apply one step of Gram–Schmidt to another vector of the plane, say $`\mathbf{a} = (1, 0, -1)`$. Its component along $`\mathbf{q}_2`$ is $`\mathbf{q}_2^T\mathbf{a} = \tfrac{1}{\sqrt{2}}`$. Remove that component:

```math
\mathbf{w} = \begin{bmatrix} 1 \\ 0 \\ -1 \end{bmatrix} - \frac{1}{2}\begin{bmatrix} 1 \\ -1 \\ 0 \end{bmatrix} = \frac{1}{2}\begin{bmatrix} 1 \\ 1 \\ -2 \end{bmatrix}
```

The vector $`(1, 1, -2)`$ has length $`\sqrt{6}`$, so

```math
\mathbf{q}_3 = \frac{1}{\sqrt{6}}\begin{bmatrix} 1 \\ 1 \\ -2 \end{bmatrix}
```

It is still in the plane, because $`1 + 1 - 2 = 0`$, so it is still an eigenvector for $`\lambda = 1`$.

**The matrix $`Q`$.** Its columns are $`\mathbf{q}_1`$, $`\mathbf{q}_2`$, $`\mathbf{q}_3`$:

```math
Q = \begin{bmatrix} 1/\sqrt{3} & 1/\sqrt{2} & 1/\sqrt{6} \\ 1/\sqrt{3} & -1/\sqrt{2} & 1/\sqrt{6} \\ 1/\sqrt{3} & 0 & -2/\sqrt{6} \end{bmatrix}
```

Then $`A = Q\Lambda Q^T`$, where $`\Lambda`$ is the diagonal matrix with the entries $`4`$, $`1`$, $`1`$.

*Check the three right angles.*

```math
\begin{aligned}
(1, 1, 1)\cdot(1, -1, 0) &= 0 \\
(1, 1, 1)\cdot(1, 1, -2) &= 0 \\
(1, -1, 0)\cdot(1, 1, -2) &= 0
\end{aligned}
```

*Check one eigenvector.* Multiplying $`A`$ by $`(1, 1, -2)`$ gives

```math
(2 + 1 - 2,\ \ 1 + 2 - 2,\ \ 1 + 1 - 4) = (1, 1, -2)
```

which is $`1`$ times the vector.

**The point.** With a repeated eigenvalue, eigenvectors are not perpendicular automatically. But a symmetric matrix always allows a perpendicular choice inside each eigenspace. The answer is not unique: any orthonormal basis of the plane would serve as $`\mathbf{q}_2`$ and $`\mathbf{q}_3`$.

### Exercise 4

A matrix $`M`$ is symmetric when $`M^T = M`$. All three proofs use the rules $`(AB)^T = B^TA^T`$ and $`(A^T)^T = A`$.

**(a)** *Proof.* Take the transpose of each product:

```math
\begin{aligned}
(A^TA)^T &= A^T(A^T)^T = A^TA \\
(AA^T)^T &= (A^T)^TA^T = AA^T
\end{aligned}
```

Each product equals its own transpose, so each is symmetric. Both are square, even when $`A`$ is not: if $`A`$ is $`m \times n`$, then $`A^TA`$ is $`n \times n`$ and $`AA^T`$ is $`m \times m`$.

**(b)** *Proof.* Take the transpose of both sides of $`AA^{-1} = I`$:

```math
(A^{-1})^TA^T = I
```

Since $`A^T = A`$, this says $`(A^{-1})^TA = I`$. So $`(A^{-1})^T`$ is a matrix that multiplies $`A`$ to give the identity. That makes it the inverse of $`A`$, and a matrix has only one inverse:

```math
(A^{-1})^T = A^{-1}
```

**(c)** *Proof.* Take the transpose of the product, and use $`A^T = A`$ and $`B^T = B`$:

```math
(AB)^T = B^TA^T = BA
```

So $`AB`$ equals its own transpose exactly when $`AB = BA`$.

*An example.* Both of these matrices are symmetric:

```math
A = \begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}, \qquad B = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}
```

Their products in the two orders are

```math
AB = \begin{bmatrix} 0 & 1 \\ 2 & 0 \end{bmatrix}, \qquad BA = \begin{bmatrix} 0 & 2 \\ 1 & 0 \end{bmatrix}
```

The product $`AB`$ is not symmetric, and it differs from $`BA`$, which is its transpose, just as the proof says.

### Exercise 5

**The characteristic equation.**

```math
\begin{aligned}
\det(A - \lambda I) &= (a - \lambda)(c - \lambda) - b^2 \\
&= \lambda^2 - (a + c)\lambda + (ac - b^2)
\end{aligned}
```

**Its discriminant.** A quadratic equation $`\lambda^2 + p\lambda + q = 0`$ has real roots exactly when $`p^2 - 4q \ge 0`$. Here that quantity is

```math
\begin{aligned}
&(a + c)^2 - 4(ac - b^2) \\
&\qquad= a^2 + 2ac + c^2 - 4ac + 4b^2 \\
&\qquad= a^2 - 2ac + c^2 + 4b^2 \\
&\qquad= (a - c)^2 + 4b^2
\end{aligned}
```

This is a sum of two squares, so it is never negative. The eigenvalues

```math
\lambda = \frac{(a + c) \pm \sqrt{(a - c)^2 + 4b^2}}{2}
```

are real.

**When they are equal.** The two roots coincide exactly when the discriminant is zero. A sum of two squares is zero only when both squares are zero:

```math
a = c \qquad\text{and}\qquad b = 0
```

Then $`A = aI`$, a multiple of the identity matrix. So a symmetric $`2 \times 2`$ matrix has a repeated eigenvalue only in that case, and then every nonzero vector is an eigenvector.

**Where symmetry was used.** If the two entries off the diagonal were different numbers $`b`$ and $`b'`$, the term $`4b^2`$ would become $`4bb'`$, which can be negative. The rotation matrix with the rows $`(0, -1)`$ and $`(1, 0)`$ has the discriminant $`-4`$, and its eigenvalues are $`i`$ and $`-i`$.

### Exercise 6

**(a)** *False.* By the Spectral Theorem, every eigenvalue of a real symmetric matrix is a real number. Exercise 5 shows why for a $`2 \times 2`$ matrix.

**(b)** *True.* Take the transpose, which reverses the order of the three factors. A diagonal matrix is its own transpose:

```math
(Q\Lambda Q^T)^T = (Q^T)^T\Lambda^TQ^T = Q\Lambda Q^T
```

This is the Spectral Theorem read backward. The symmetric matrices are exactly the matrices that can be written in this form.

**(c)** *False.* The matrix

```math
A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}
```

is symmetric and singular. Its determinant is $`0`$, and its eigenvalues are $`2`$ and $`0`$. Symmetry guarantees real eigenvalues. It does not keep them away from zero.

**(d)** *False.* The identity matrix is symmetric, and every nonzero vector is an eigenvector of it, for the eigenvalue $`1`$. The vectors $`(1, 0)`$ and $`(1, 1)`$ are two of them, and

```math
(1, 0)\cdot(1, 1) = 1 \neq 0
```

What is true is this. Eigenvectors for *different* eigenvalues are orthogonal automatically. Inside one eigenspace, orthogonal eigenvectors can always be *chosen*, as in Exercise 3.

## Section 6.2: Positive Definite Matrices & Quadratic Forms

### Exercise 7

A symmetric matrix is positive definite exactly when all of its eigenvalues are positive.

**The characteristic equation.**

```math
\det(S - \lambda I) =
\begin{vmatrix} 2 - \lambda & -1 \\ -1 & 2 - \lambda \end{vmatrix}
= (2 - \lambda)^2 - 1
```

*Expand and factor.*

```math
\begin{aligned}
(2 - \lambda)^2 - 1 &= \lambda^2 - 4\lambda + 3 \\
&= (\lambda - 1)(\lambda - 3)
\end{aligned}
```

**The eigenvalues.**

```math
\lambda_1 = 3 \qquad\text{and}\qquad \lambda_2 = 1
```

**Check.** Their sum is the trace, $`3 + 1 = 4 = 2 + 2`$, and their product is the determinant, $`3 \cdot 1 = 3 = (2)(2) - (-1)(-1)`$.

**Conclusion.** Both eigenvalues are positive, so $`S`$ is **positive definite**.

**The same conclusion from the energy.** A positive definite matrix has $`\mathbf{x}^T S\,\mathbf{x} \gt 0`$ for every nonzero $`\mathbf{x}`$. Here

```math
\begin{aligned}
\mathbf{x}^T S\,\mathbf{x} &= 2x_1^2 - 2x_1x_2 + 2x_2^2 \\
&= x_1^2 + x_2^2 + (x_1 - x_2)^2
\end{aligned}
```

A sum of squares is never negative, and it is zero only when $`x_1 = x_2 = 0`$.

### Exercise 8

**The leading principal minors** are the determinants of the upper-left corners of $`S`$, of sizes $`1`$, $`2`$ and $`3`$:

```math
\begin{aligned}
D_1 &= 2 \\[4pt]
D_2 &= \begin{vmatrix} 2 & -1 \\ -1 & 2 \end{vmatrix} = 4 - 1 = 3 \\[6pt]
D_3 &= \det(S) = 2(3) + 1(-2) = 4
\end{aligned}
```

For $`D_3`$ the determinant was expanded along the first row: the entry $`2`$ multiplies the minor $`4 - 1 = 3`$, and the entry $`-1`$, with its sign reversed, multiplies the minor $`(-1)(2) - (-1)(0) = -2`$.

All three numbers are positive, so $`S`$ is positive definite.

**The pivots.** Add $`\tfrac{1}{2}`$ of row 1 to row 2. Then add $`\tfrac{2}{3}`$ of the new row 2 to row 3:

```math
\begin{aligned}
S &\longrightarrow \begin{bmatrix} 2 & -1 & 0 \\ 0 & 3/2 & -1 \\ 0 & -1 & 2 \end{bmatrix} \\[6pt]
&\longrightarrow \begin{bmatrix} 2 & -1 & 0 \\ 0 & 3/2 & -1 \\ 0 & 0 & 4/3 \end{bmatrix}
\end{aligned}
```

The pivots are $`2`$, $`\tfrac{3}{2}`$ and $`\tfrac{4}{3}`$. All three are positive, so again $`S`$ is positive definite.

**How the two are related.** Each pivot is the ratio of a leading minor to the one before it:

```math
2 = \frac{D_1}{1}, \qquad \frac{3}{2} = \frac{D_2}{D_1}, \qquad \frac{4}{3} = \frac{D_3}{D_2}
```

The reason is that elimination without row exchanges does not change the determinants of the upper-left corners, and for the triangular matrix at the end those determinants are products of pivots: $`D_k`$ is the product of the first $`k`$ pivots. So the minors are all positive exactly when the pivots are.

### Exercise 9

The quadratic form $`ax^2 + 2bxy + cy^2`$ has the symmetric matrix with $`a`$ and $`c`$ on the diagonal and $`b`$ in the other two places. Notice that $`b`$ is *half* the coefficient of $`xy`$.

**(a)** *The matrix.*

```math
S = \begin{bmatrix} 3 & 2 \\ 2 & 2 \end{bmatrix}
```

*Positive definite.* The leading minors are $`3`$ and $`6 - 4 = 2`$, both positive.

Completing the square shows the same thing:

```math
3x^2 + 4xy + 2y^2 = 3\left(x + \tfrac{2}{3}y\right)^2 + \tfrac{2}{3}\,y^2
```

Both squares have positive coefficients, the pivots $`3`$ and $`\tfrac{2}{3}`$. So the form is positive everywhere except at $`x = y = 0`$.

**(b)** *The matrix.*

```math
S = \begin{bmatrix} 1 & 3 \\ 3 & 1 \end{bmatrix}
```

*Indefinite.* The determinant is $`1 - 9 = -8`$. It is the product of the two eigenvalues, so they have opposite signs; they are $`4`$ and $`-2`$. The form takes both signs:

```math
\begin{aligned}
\text{at } (1, 1): &\quad 1 + 6 + 1 = 8 \\
\text{at } (1, -1): &\quad 1 - 6 + 1 = -4
\end{aligned}
```

Its graph is a saddle.

**(c)** *The matrix.*

```math
S = \begin{bmatrix} 1 & -2 \\ -2 & 4 \end{bmatrix}
```

*Positive semidefinite.* The determinant is $`4 - 4 = 0`$ and the trace is $`5`$, so the eigenvalues are $`5`$ and $`0`$. The form is a perfect square:

```math
x^2 - 4xy + 4y^2 = (x - 2y)^2
```

It is never negative, but it is zero along the whole line $`x = 2y`$, for example at $`(2, 1)`$. Its graph is a trough.

### Exercise 10

**The two leading minors.**

```math
D_1 = 1, \qquad D_2 = 4 - c^2
```

**Positive definite.** Both minors must be positive. The first always is. The second is positive when $`c^2 \lt 4`$, that is, when

```math
-2 \lt c \lt 2
```

**Positive semidefinite.** When $`c = 2`$ or $`c = -2`$ the determinant is zero. The trace is $`5`$, so the eigenvalues are $`5`$ and $`0`$: none is negative, and one is zero. The quadratic form is then a perfect square,

```math
x^2 \pm 4xy + 4y^2 = (x \pm 2y)^2
```

which is never negative but vanishes along a line.

**Indefinite.** When $`c \gt 2`$ or $`c \lt -2`$ the determinant is negative. The determinant is the product of the two eigenvalues, so they have opposite signs.

**The picture.** As $`|c|`$ grows from $`0`$, the bowl that is the graph of $`\mathbf{x}^TS\mathbf{x}`$ opens out in one direction. It flattens into a trough when $`|c| = 2`$, and beyond that it turns down into a saddle. The entry off the diagonal is limited by the diagonal: positive definiteness requires $`c^2 \lt (1)(4)`$.

### Exercise 11

**(a)** *Compute.* The entries of $`A^TA`$ are the dot products of the columns $`(1, 1, 1)`$ and $`(0, 1, 2)`$ of $`A`$:

```math
S = A^TA = \begin{bmatrix} 3 & 3 \\ 3 & 5 \end{bmatrix}
```

*Test.* The leading minors are $`3`$ and $`15 - 9 = 6`$. Both are positive, so $`S`$ is positive definite.

**(b)** *The sum of squares.* Since $`S = A^TA`$,

```math
\begin{aligned}
\mathbf{x}^TS\mathbf{x} &= \mathbf{x}^TA^TA\mathbf{x} \\
&= (A\mathbf{x})^T(A\mathbf{x}) = \|A\mathbf{x}\|^2
\end{aligned}
```

For $`\mathbf{x} = (x, y)`$ the vector $`A\mathbf{x}`$ is $`(x,\ x + y,\ x + 2y)`$, so

```math
\mathbf{x}^TS\mathbf{x} = x^2 + (x + y)^2 + (x + 2y)^2
```

*Check by expanding.*

```math
\begin{aligned}
&x^2 + (x^2 + 2xy + y^2) + (x^2 + 4xy + 4y^2) \\
&\qquad= 3x^2 + 6xy + 5y^2
\end{aligned}
```

That is the quadratic form of $`S`$, with $`3`$ and $`5`$ from the diagonal and twice the entry $`3`$ as the coefficient of $`xy`$.

*Why it is positive.* A sum of squares is never negative. It is zero only when all three squares are zero, $`x = 0`$ and $`x + y = 0`$ and $`x + 2y = 0`$, and that forces $`x = y = 0`$. In the language of matrices: $`\|A\mathbf{x}\|^2 = 0`$ only when $`A\mathbf{x} = \mathbf{0}`$, and the independent columns of $`A`$ allow that only for $`\mathbf{x} = \mathbf{0}`$.

**(c)** *No.* The dot products of the columns $`(1, 1, 1)`$ and $`(2, 2, 2)`$ give

```math
B^TB = \begin{bmatrix} 3 & 6 \\ 6 & 12 \end{bmatrix}
```

Its determinant is $`36 - 36 = 0`$, so it is not positive definite. It is positive semidefinite. Since $`B\mathbf{x} = (x + 2y)\,(1, 1, 1)`$,

```math
\mathbf{x}^TB^TB\mathbf{x} = \|B\mathbf{x}\|^2 = 3(x + 2y)^2
```

This is never negative, but it is zero for the nonzero vector $`(2, -1)`$, which lies in the null space of $`B`$. The columns of $`B`$ are dependent, and that is what goes wrong.

**The rule.** A matrix of the form $`A^TA`$ is always positive semidefinite. It is positive definite exactly when the columns of $`A`$ are independent.

### Exercise 12

**(a)** *The critical point.* Set both first partial derivatives equal to zero:

```math
\begin{aligned}
f_x &= 2x + y - 3 = 0 \\
f_y &= x + 2y - 3 = 0
\end{aligned}
```

Subtract twice the second equation from the first. That gives $`-3y + 3 = 0`$, so $`y = 1`$, and then $`x = 3 - 2y = 1`$. The critical point is $`(1, 1)`$.

*The matrix of second derivatives.* Its entries are $`f_{xx} = 2`$, $`f_{xy} = 1`$ and $`f_{yy} = 2`$:

```math
S = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}
```

*The test.* The leading minors are $`2`$ and $`4 - 1 = 3`$. Both are positive, so $`S`$ is positive definite, and the critical point is a minimum.

*The minimum value.*

```math
f(1, 1) = 1 + 1 + 1 - 3 - 3 = -3
```

**(b)** *The critical point.*

```math
\begin{aligned}
g_x &= 2x + 4y = 0 \\
g_y &= 4x + 2y = 0
\end{aligned}
```

The matrix of this system has the determinant $`4 - 16 = -12`$, which is not zero, so the only solution is $`(0, 0)`$.

*The matrix of second derivatives.*

```math
S = \begin{bmatrix} 2 & 4 \\ 4 & 2 \end{bmatrix}
```

*The test.* The determinant is $`4 - 16 = -12`$, which is negative. So the eigenvalues have opposite signs; they are $`6`$ and $`-2`$. The matrix is indefinite, not positive definite, and the critical point is not a minimum.

*Seen directly.* The value at the critical point is $`g(0, 0) = 0`$, and close to it the function takes both signs:

```math
g(t, t) = 6t^2 \gt 0, \qquad g(t, -t) = -2t^2 \lt 0
```

for every $`t \neq 0`$, however small. The origin is a saddle point.

### Exercise 13

**The matrix of the quadratic form.** The coefficient of $`xy`$ is $`8`$, so the entries off the diagonal are $`4`$:

```math
S = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix}
```

**Its eigenvalues and eigenvectors.** The trace is $`10`$ and the determinant is $`25 - 16 = 9`$, so

```math
\lambda^2 - 10\lambda + 9 = (\lambda - 9)(\lambda - 1) = 0
```

For $`\lambda_1 = 9`$, both rows of $`S - 9I`$ say $`v_1 = v_2`$. For $`\lambda_2 = 1`$, both rows of $`S - I`$ say $`v_1 = -v_2`$. The unit eigenvectors are

```math
\mathbf{q}_1 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix}, \qquad \mathbf{q}_2 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ -1 \end{bmatrix}
```

**The equation in the new coordinates.** Let $`y_1`$ and $`y_2`$ be the coordinates of a point along $`\mathbf{q}_1`$ and $`\mathbf{q}_2`$. In those coordinates $`\mathbf{x}^TS\mathbf{x} = \lambda_1y_1^2 + \lambda_2y_2^2`$, so the curve is

```math
9y_1^2 + y_2^2 = 1
```

This is an ellipse. Both eigenvalues are positive, which is to say that $`S`$ is positive definite.

**The axes.** Setting $`y_2 = 0`$ gives $`y_1 = \pm\tfrac{1}{3}`$, and setting $`y_1 = 0`$ gives $`y_2 = \pm 1`$.

The short axis lies along $`(1, 1)`$, with half-length $`\tfrac{1}{\sqrt{9}} = \tfrac{1}{3}`$.

The long axis lies along $`(1, -1)`$, with half-length $`\tfrac{1}{\sqrt{1}} = 1`$.

In general the half-lengths are $`1/\sqrt{\lambda}`$, so the large eigenvalue goes with the short axis.

*Check.* The end of the long axis is the point $`(\tfrac{1}{\sqrt{2}}, -\tfrac{1}{\sqrt{2}})`$, where $`x^2 = y^2 = \tfrac{1}{2}`$ and $`xy = -\tfrac{1}{2}`$:

```math
5\left(\tfrac{1}{2}\right) + 8\left(-\tfrac{1}{2}\right) + 5\left(\tfrac{1}{2}\right) = 1
```

The end of the short axis is the point $`\tfrac{1}{3\sqrt{2}}(1, 1)`$, where $`x^2 = y^2 = xy = \tfrac{1}{18}`$:

```math
\frac{5 + 8 + 5}{18} = 1
```

**The area.** An ellipse with the half-axes $`a`$ and $`b`$ encloses the area $`\pi ab`$. Here

```math
\text{area} = \pi \cdot \tfrac{1}{3} \cdot 1 = \frac{\pi}{3}
```

This is $`\pi/\sqrt{\det(S)}`$, because the product of the two half-lengths is $`1/\sqrt{\lambda_1\lambda_2}`$.

## Section 6.3: Singular Value Decomposition (SVD)

### Exercise 14

**Step 1: the matrix $`A^TA`$.**

```math
\begin{aligned}
A^TA &= \begin{bmatrix} 3 & 4 \\ 0 & 5 \end{bmatrix}\begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix} \\[6pt]
&= \begin{bmatrix} 25 & 20 \\ 20 & 25 \end{bmatrix}
\end{aligned}
```

**Step 2: its eigenvalues and eigenvectors.** The trace is $`50`$ and the determinant is $`625 - 400 = 225`$, so

```math
\lambda^2 - 50\lambda + 225 = (\lambda - 45)(\lambda - 5) = 0
```

For $`\lambda_1 = 45`$, both rows of $`A^TA - 45I`$ say $`v_1 = v_2`$. For $`\lambda_2 = 5`$, both rows of $`A^TA - 5I`$ say $`v_1 = -v_2`$. The unit eigenvectors, in the order of decreasing eigenvalue, are

```math
\mathbf{v}_1 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix}, \qquad \mathbf{v}_2 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ -1 \end{bmatrix}
```

**Step 3: the singular values** are the square roots of those eigenvalues:

```math
\sigma_1 = \sqrt{45} = 3\sqrt{5}, \qquad \sigma_2 = \sqrt{5}
```

**Step 4: the vectors $`\mathbf{u}_i = A\mathbf{v}_i/\sigma_i`$.** First multiply by $`A`$:

```math
A\mathbf{v}_1 = \frac{1}{\sqrt{2}}\begin{bmatrix} 3 \\ 9 \end{bmatrix}, \qquad A\mathbf{v}_2 = \frac{1}{\sqrt{2}}\begin{bmatrix} 3 \\ -1 \end{bmatrix}
```

Then divide by the singular values. Since $`\sqrt{2} \cdot 3\sqrt{5} = 3\sqrt{10}`$,

```math
\mathbf{u}_1 = \frac{1}{3\sqrt{10}}\begin{bmatrix} 3 \\ 9 \end{bmatrix} = \frac{1}{\sqrt{10}}\begin{bmatrix} 1 \\ 3 \end{bmatrix}
```

and since $`\sqrt{2} \cdot \sqrt{5} = \sqrt{10}`$,

```math
\mathbf{u}_2 = \frac{1}{\sqrt{10}}\begin{bmatrix} 3 \\ -1 \end{bmatrix}
```

They come out orthonormal with no further effort: $`(1)(3) + (3)(-1) = 0`$, and each of $`(1, 3)`$ and $`(3, -1)`$ has length $`\sqrt{10}`$.

**Step 5: assemble.** The $`\mathbf{u}`$'s are the columns of $`U`$, the singular values are on the diagonal of $`\Sigma`$, and the $`\mathbf{v}`$'s are the columns of $`V`$:

```math
\begin{gathered}
U = \frac{1}{\sqrt{10}}\begin{bmatrix} 1 & 3 \\ 3 & -1 \end{bmatrix} \\[8pt]
\Sigma = \begin{bmatrix} 3\sqrt{5} & 0 \\ 0 & \sqrt{5} \end{bmatrix} \\[8pt]
V = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}
\end{gathered}
```

**Step 6: check.** Write $`A = U\Sigma V^T`$ as the sum $`\sigma_1\mathbf{u}_1\mathbf{v}_1^T + \sigma_2\mathbf{u}_2\mathbf{v}_2^T`$. Since $`\sqrt{10}\sqrt{2} = 2\sqrt{5}`$, the numbers in front of the two terms are

```math
\frac{3\sqrt{5}}{2\sqrt{5}} = \frac{3}{2}, \qquad \frac{\sqrt{5}}{2\sqrt{5}} = \frac{1}{2}
```

The column $`(1, 3)`$ times the row $`(1, 1)`$, and the column $`(3, -1)`$ times the row $`(1, -1)`$, give

```math
\begin{aligned}
A &= \frac{3}{2}\begin{bmatrix} 1 & 1 \\ 3 & 3 \end{bmatrix} + \frac{1}{2}\begin{bmatrix} 3 & -3 \\ -1 & 1 \end{bmatrix} \\[6pt]
&= \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}
\end{aligned}
```

*Two more checks.* The product of the singular values is $`3\sqrt{5} \cdot \sqrt{5} = 15`$, which is $`|\det(A)|`$. And the sum of their squares is $`45 + 5 = 50`$, which is the sum of the squares of the entries of $`A`$, $`9 + 0 + 16 + 25`$.

### Exercise 15

**(a)** *The eigenvalues.* The matrix is diagonal, so its eigenvalues are its diagonal entries, $`2`$ and $`-3`$.

*The singular values* are the square roots of the eigenvalues of $`A^TA`$:

```math
A^TA = \begin{bmatrix} 4 & 0 \\ 0 & 9 \end{bmatrix}
```

Its eigenvalues are $`9`$ and $`4`$. Singular values are listed in decreasing order, and they are never negative:

```math
\sigma_1 = 3, \qquad \sigma_2 = 2
```

So the eigenvalues are $`2`$ and $`-3`$, and the singular values are $`3`$ and $`2`$: the absolute values of the eigenvalues, in order of size.

**(b)** *Follow the recipe.* The eigenvectors of $`A^TA`$, in the order of decreasing eigenvalue, are $`\mathbf{v}_1 = (0, 1)`$ for $`9`$ and $`\mathbf{v}_2 = (1, 0)`$ for $`4`$. Then

```math
\begin{aligned}
\mathbf{u}_1 &= \frac{A\mathbf{v}_1}{3} = \frac{1}{3}\begin{bmatrix} 0 \\ -3 \end{bmatrix} = \begin{bmatrix} 0 \\ -1 \end{bmatrix} \\[6pt]
\mathbf{u}_2 &= \frac{A\mathbf{v}_2}{2} = \frac{1}{2}\begin{bmatrix} 2 \\ 0 \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}
\end{aligned}
```

So one singular value decomposition is

```math
A = \underbrace{\begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}}_{U}\ \underbrace{\begin{bmatrix} 3 & 0 \\ 0 & 2 \end{bmatrix}}_{\Sigma}\ \underbrace{\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}}_{V^T}
```

*Check.* Multiply the first two factors, and then the third:

```math
\begin{aligned}
U\Sigma &= \begin{bmatrix} 0 & 2 \\ -3 & 0 \end{bmatrix} \\[6pt]
(U\Sigma)V^T &= \begin{bmatrix} 2 & 0 \\ 0 & -3 \end{bmatrix}
\end{aligned}
```

The minus sign of the eigenvalue $`-3`$ cannot go into $`\Sigma`$. It has been absorbed into $`U`$, where $`\mathbf{u}_1 = -\mathbf{v}_1`$.

**(c)** *Absolute values.* If $`A`$ is symmetric, then $`A^TA = A^2`$, and the eigenvalues of $`A^2`$ are the squares $`\lambda_i^2`$. So

```math
\sigma_i = \sqrt{\lambda_i^2} = |\lambda_i|
```

The singular values of a symmetric matrix are the absolute values of its eigenvalues. They are equal to the eigenvalues exactly when no eigenvalue is negative, that is, when the matrix is positive semidefinite. For a matrix that is not symmetric there is no such simple relation.

### Exercise 16

**(a)** *See the pattern.* Both columns of $`A`$ are multiples of $`(1, 2, 2)`$: they are $`1`$ times it and $`2`$ times it. So $`A`$ is a column times a row:

```math
A = \begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix}\begin{bmatrix} 1 & 2 \end{bmatrix}
```

*Make the two vectors unit vectors.* Their lengths are $`\sqrt{1 + 4 + 4} = 3`$ and $`\sqrt{1 + 4} = \sqrt{5}`$:

```math
\mathbf{u}_1 = \frac{1}{3}\begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix}, \qquad \mathbf{v}_1 = \frac{1}{\sqrt{5}}\begin{bmatrix} 1 \\ 2 \end{bmatrix}
```

The two lengths that were divided out multiply to give the singular value:

```math
A = 3\sqrt{5}\;\mathbf{u}_1\mathbf{v}_1^T, \qquad \sigma_1 = 3\sqrt{5}
```

*Check.* The matrix $`A^TA`$ has the rows $`(9, 18)`$ and $`(18, 36)`$. Its trace is $`45`$ and its determinant is $`0`$, so its eigenvalues are $`45`$ and $`0`$, and $`\sqrt{45} = 3\sqrt{5}`$.

**(b)** *The two subspaces of $`\mathbb{R}^2`$.*

The row space is the line through $`\mathbf{v}_1 = \tfrac{1}{\sqrt{5}}(1, 2)`$.

The null space is the perpendicular line, through

```math
\mathbf{v}_2 = \frac{1}{\sqrt{5}}\begin{bmatrix} 2 \\ -1 \end{bmatrix}
```

Indeed each row of $`A`$ is a multiple of $`(1, 2)`$, and $`(1)(2) + (2)(-1) = 0`$.

*The two subspaces of $`\mathbb{R}^3`$.*

The column space is the line through $`\mathbf{u}_1 = \tfrac{1}{3}(1, 2, 2)`$.

The left null space is the plane perpendicular to that line, $`y_1 + 2y_2 + 2y_3 = 0`$. An orthonormal basis for it is

```math
\mathbf{u}_2 = \frac{1}{3}\begin{bmatrix} 2 \\ 1 \\ -2 \end{bmatrix}, \qquad \mathbf{u}_3 = \frac{1}{3}\begin{bmatrix} 2 \\ -2 \\ 1 \end{bmatrix}
```

*Check.* The three vectors $`(1, 2, 2)`$, $`(2, 1, -2)`$ and $`(2, -2, 1)`$ are mutually perpendicular, and each has length $`3`$:

```math
\begin{aligned}
(1, 2, 2)\cdot(2, 1, -2) &= 2 + 2 - 4 = 0 \\
(1, 2, 2)\cdot(2, -2, 1) &= 2 - 4 + 2 = 0 \\
(2, 1, -2)\cdot(2, -2, 1) &= 4 - 2 - 2 = 0
\end{aligned}
```

**The full decomposition.** These vectors fill out the matrices of $`A = U\Sigma V^T`$: the columns of $`U`$ are $`\mathbf{u}_1, \mathbf{u}_2, \mathbf{u}_3`$, the columns of $`V`$ are $`\mathbf{v}_1, \mathbf{v}_2`$, and $`\Sigma`$ is the $`3 \times 2`$ matrix whose only nonzero entry is $`3\sqrt{5}`$, in its top left corner.

The dimensions fit: $`1 + 1 = 2`$ in $`\mathbb{R}^2`$, and $`1 + 2 = 3`$ in $`\mathbb{R}^3`$. Other choices of $`\mathbf{u}_2`$ and $`\mathbf{u}_3`$ are possible, since any orthonormal basis of the plane will do.

### Exercise 17

**The best rank-$`1`$ approximation.** The singular value decomposition writes $`A`$ as a sum of rank-$`1`$ pieces, one for each singular value, in order of importance:

```math
A = \sigma_1\,\mathbf{u}_1\mathbf{v}_1^T + \sigma_2\,\mathbf{u}_2\mathbf{v}_2^T + \sigma_3\,\mathbf{u}_3\mathbf{v}_3^T
```

By the Eckart-Young-Mirsky Theorem, the best rank-$`1`$ approximation keeps only the first piece:

```math
A_1 = \sigma_1\,\mathbf{u}_1\mathbf{v}_1^T
```

**The error.** What is left out is the rest of the sum:

```math
A - A_1 = \sigma_2\,\mathbf{u}_2\mathbf{v}_2^T + \sigma_3\,\mathbf{u}_3\mathbf{v}_3^T
```

The singular values of this matrix are $`\sigma_2`$ and $`\sigma_3`$.

**Its Frobenius norm.** The Frobenius norm of a matrix is the square root of the sum of the squares of its singular values:

```math
\begin{aligned}
\Vert A - A_1 \Vert_F &= \sqrt{\sigma_2^2 + \sigma_3^2} \\
&= \sqrt{3^2 + 1^2} \\
&= \sqrt{10}
\end{aligned}
```

The error is $`\sqrt{10} \approx 3.16`$.

**How good is the approximation?** Compare the error with the size of $`A`$ itself:

```math
\Vert A \Vert_F = \sqrt{10^2 + 3^2 + 1^2} = \sqrt{110} \approx 10.49
```

The single piece $`A_1`$ leaves out about $`30\%`$ of the norm of $`A`$, since $`\sqrt{10/110} \approx 0.30`$. In terms of squares, it captures $`\dfrac{100}{110} \approx 91\%`$ of the sum $`\sigma_1^2 + \sigma_2^2 + \sigma_3^2`$.

### Exercise 18

**The best rank-one approximation** keeps the first term of the sum $`A = \sigma_1\mathbf{u}_1\mathbf{v}_1^T + \sigma_2\mathbf{u}_2\mathbf{v}_2^T`$. That is the Eckart–Young–Mirsky theorem. Exercise 14 found the first term:

```math
\begin{aligned}
A_1 &= \sigma_1\mathbf{u}_1\mathbf{v}_1^T = \frac{3}{2}\begin{bmatrix} 1 & 1 \\ 3 & 3 \end{bmatrix} \\[6pt]
&= \begin{bmatrix} 1.5 & 1.5 \\ 4.5 & 4.5 \end{bmatrix}
\end{aligned}
```

It has rank one, since its second row is $`3`$ times its first.

**The error** is the term that was dropped:

```math
\begin{aligned}
A - A_1 &= \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix} - \begin{bmatrix} 1.5 & 1.5 \\ 4.5 & 4.5 \end{bmatrix} \\[6pt]
&= \begin{bmatrix} 1.5 & -1.5 \\ -0.5 & 0.5 \end{bmatrix}
\end{aligned}
```

**Its Frobenius norm** is the square root of the sum of the squares of its entries:

```math
\begin{aligned}
\|A - A_1\|_F^2 &= 1.5^2 + 1.5^2 + 0.5^2 + 0.5^2 \\
&= 2.25 + 2.25 + 0.25 + 0.25 \\
&= 5
\end{aligned}
```

so

```math
\|A - A_1\|_F = \sqrt{5} = \sigma_2
```

as the theorem says.

**The whole budget.** The squares of the entries of $`A`$ add up to $`9 + 0 + 16 + 25 = 50`$, which is $`\sigma_1^2 + \sigma_2^2 = 45 + 5`$. The approximation $`A_1`$ accounts for $`45`$ of the $`50`$, and the error accounts for the remaining $`5`$. No matrix of rank one comes closer to $`A`$.

### Exercise 19

**(a)** *One number for each pixel.*

```math
600 \times 800 = 480{,}000
```

**(b)** *Count what one term needs.* A term $`\sigma_i\mathbf{u}_i\mathbf{v}_i^T`$ is determined by one singular value, a vector $`\mathbf{u}_i`$ with $`600`$ components and a vector $`\mathbf{v}_i`$ with $`800`$ components:

```math
1 + 600 + 800 = 1401
```

So the rank-$`k`$ approximation takes $`1401\,k`$ numbers. For $`k = 20`$ that is

```math
1401 \times 20 = 28{,}020
```

As a fraction of the full image,

```math
\frac{28{,}020}{480{,}000} \approx 0.058
```

which is about $`5.8\%`$.

**(c)** *Use the two formulas for the Frobenius norm.* The square of $`\|A\|_F`$ is the sum of all the $`\sigma_i^2`$. By the Eckart–Young–Mirsky theorem, the square of the error $`\|A - A_{20}\|_F`$ is the sum of the $`\sigma_i^2`$ that were dropped, those with $`i \gt 20`$. If the first $`20`$ account for $`99\%`$ of the total, the rest account for $`1\%`$:

```math
\frac{\|A - A_{20}\|_F^2}{\|A\|_F^2} = 0.01
```

Take square roots:

```math
\frac{\|A - A_{20}\|_F}{\|A\|_F} = \sqrt{0.01} = 0.1
```

The relative error is $`10\%`$, at less than $`6\%`$ of the storage.

Notice the square root. Keeping $`99\%`$ of the sum of the squares does not mean an accuracy of $`99\%`$.

### Exercise 20

**(a)** *The eigenvalues first.* The trace is $`2`$ and the determinant is $`1 - 0.9801 = 0.0199`$, so

```math
\lambda^2 - 2\lambda + 0.0199 = (\lambda - 1.99)(\lambda - 0.01) = 0
```

The eigenvalue $`1.99`$ has the eigenvector $`(1, 1)`$, because each row of $`A`$ adds up to $`1.99`$. The eigenvalue $`0.01`$ has the eigenvector $`(1, -1)`$, because $`1 - 0.99 = 0.01`$.

*The singular values.* The matrix is symmetric and its eigenvalues are positive, so its singular values are its eigenvalues:

```math
\sigma_1 = 1.99, \qquad \sigma_2 = 0.01
```

*The condition number.*

```math
\frac{\sigma_1}{\sigma_2} = \frac{1.99}{0.01} = 199
```

That is large. The matrix is close to the singular matrix whose entries are all $`1`$.

**(b)** *The first right-hand side.* The vector $`\mathbf{b} = (1.99, 1.99)`$ is $`1.99`$ times the eigenvector $`(1, 1)`$, so the solution is that eigenvector:

```math
\mathbf{x} = \begin{bmatrix} 1 \\ 1 \end{bmatrix}
```

*The second.* The new right-hand side is $`\mathbf{b}' = \mathbf{b} + (0.01, -0.01)`$. The added vector is $`0.01`$ times the other eigenvector $`(1, -1)`$, so it is $`A`$ times $`(1, -1)`$. Therefore

```math
\mathbf{x}' = \begin{bmatrix} 1 \\ 1 \end{bmatrix} + \begin{bmatrix} 1 \\ -1 \end{bmatrix} = \begin{bmatrix} 2 \\ 0 \end{bmatrix}
```

*Check.* The matrix sends $`(2, 0)`$ to twice its first column, $`(2, 1.98)`$.

**(c)** *The change in the data.* The right-hand side changed by $`(0.01, -0.01)`$. Relative to the size of $`\mathbf{b}`$,

```math
\frac{\|\mathbf{b}' - \mathbf{b}\|}{\|\mathbf{b}\|} = \frac{0.01\sqrt{2}}{1.99\sqrt{2}} = \frac{0.01}{1.99} \approx 0.005
```

That is half of one percent.

*The change in the solution.* The solution changed by $`(1, -1)`$. Relative to the size of $`\mathbf{x}`$,

```math
\frac{\|\mathbf{x}' - \mathbf{x}\|}{\|\mathbf{x}\|} = \frac{\sqrt{2}}{\sqrt{2}} = 1
```

That is one hundred percent.

*The ratio.*

```math
1 \div \frac{0.01}{1.99} = 199
```

It is exactly the condition number. A change of half a percent in the data changed the answer completely: the relative error was magnified $`199`$ times.

*Why exactly.* The vector $`\mathbf{b}`$ lies along the direction that $`A`$ stretches the most, by $`\sigma_1`$, so the solution is as short as it can be for a right-hand side of that size. The change in $`\mathbf{b}`$ lies along the direction that $`A`$ stretches the least, by $`\sigma_2`$, so solving magnifies it by $`1/\sigma_2`$. This is the worst case. The condition number is the largest factor by which a relative error in $`\mathbf{b}`$ can be magnified in $`\mathbf{x}`$.
