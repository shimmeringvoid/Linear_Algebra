# Chapter 5 Solutions

## Section 5.1: The Eigenvalue Problem

### Exercise 1

**Step 1: the characteristic equation.** Subtract $`\lambda`$ from the diagonal entries and take the determinant:

```math
\begin{aligned}
\det(A - \lambda I) &= \begin{vmatrix} 2 - \lambda & 3 \\ 4 & 1 - \lambda \end{vmatrix} \\[6pt]
&= (2 - \lambda)(1 - \lambda) - 12 \\
&= \lambda^2 - 3\lambda - 10 \\
&= (\lambda - 5)(\lambda + 2)
\end{aligned}
```

The eigenvalues are $`\lambda_1 = 5`$ and $`\lambda_2 = -2`$.

**Step 2: the eigenvector for $`\lambda_1 = 5`$.** Solve $`(A - 5I)\mathbf{v} = \mathbf{0}`$:

```math
A - 5I = \begin{bmatrix} -3 & 3 \\ 4 & -4 \end{bmatrix}
```

Both rows say $`v_1 = v_2`$. So

```math
\mathbf{v}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}
```

**Step 3: the eigenvector for $`\lambda_2 = -2`$.** Solve $`(A + 2I)\mathbf{v} = \mathbf{0}`$:

```math
A + 2I = \begin{bmatrix} 4 & 3 \\ 4 & 3 \end{bmatrix}
```

Both rows say $`4v_1 + 3v_2 = 0`$. So

```math
\mathbf{v}_2 = \begin{bmatrix} 3 \\ -4 \end{bmatrix}
```

Any nonzero multiple of an eigenvector is an eigenvector for the same eigenvalue. These are the simplest choices.

*Check the eigenvectors.*

```math
\begin{aligned}
A\mathbf{v}_1 &= \begin{bmatrix} 2 + 3 \\ 4 + 1 \end{bmatrix} = \begin{bmatrix} 5 \\ 5 \end{bmatrix} = 5\,\mathbf{v}_1 \\[6pt]
A\mathbf{v}_2 &= \begin{bmatrix} 6 - 12 \\ 12 - 4 \end{bmatrix} = \begin{bmatrix} -6 \\ 8 \end{bmatrix} = -2\,\mathbf{v}_2
\end{aligned}
```

*Check the eigenvalues.* They add up to the trace, and they multiply to the determinant:

```math
\begin{aligned}
5 + (-2) &= 3 = 2 + 1 \\
(5)(-2) &= -10 = (2)(1) - (3)(4)
\end{aligned}
```

### Exercise 2

**The test.** A nonzero vector $`\mathbf{v}`$ is an eigenvector when $`A\mathbf{v}`$ is a multiple of $`\mathbf{v}`$. So multiply each vector by $`A`$ and look at the result.

*The vector $`(1, 1)`$.*

```math
A\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 4 \\ 4 \end{bmatrix} = 4\begin{bmatrix} 1 \\ 1 \end{bmatrix}
```

It is an eigenvector, with the eigenvalue $`4`$.

*The vector $`(2, 1)`$.*

```math
A\begin{bmatrix} 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 7 \\ 6 \end{bmatrix}
```

In a multiple of $`(2, 1)`$ the first component is twice the second, and $`7`$ is not twice $`6`$. It is not an eigenvector.

*The vector $`(1, -2)`$.*

```math
A\begin{bmatrix} 1 \\ -2 \end{bmatrix} = \begin{bmatrix} 3 - 2 \\ 2 - 4 \end{bmatrix} = \begin{bmatrix} 1 \\ -2 \end{bmatrix}
```

It is an eigenvector, with the eigenvalue $`1`$. The matrix leaves it exactly where it is.

*The vector $`(0, 0)`$.* It satisfies $`A\mathbf{0} = \lambda\mathbf{0}`$ for every number $`\lambda`$, which tells us nothing. The definition excludes it: an eigenvector must be nonzero.

*Check.* A $`2 \times 2`$ matrix has two eigenvalues, so $`4`$ and $`1`$ are all of them. They add up to $`5`$, the trace $`3 + 2`$, and they multiply to $`4`$, the determinant $`6 - 2`$.

### Exercise 3

**The eigenvalues.** For a triangular matrix, $`A - \lambda I`$ is triangular as well, and its determinant is the product of its diagonal entries:

```math
\det(A - \lambda I) = (2 - \lambda)(3 - \lambda)(5 - \lambda)
```

So the eigenvalues are the diagonal entries of $`A`$: $`2`$, $`3`$ and $`5`$.

**The eigenvector for $`\lambda = 2`$.**

```math
A - 2I = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 3 \end{bmatrix}
```

The three rows say $`v_2 = 0`$, then $`v_2 + v_3 = 0`$, then $`3v_3 = 0`$. So $`v_2 = v_3 = 0`$, and $`v_1`$ is free:

```math
\mathbf{v} = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}
```

**The eigenvector for $`\lambda = 3`$.**

```math
A - 3I = \begin{bmatrix} -1 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 2 \end{bmatrix}
```

The last two rows give $`v_3 = 0`$. The first row gives $`v_1 = v_2`$:

```math
\mathbf{v} = \begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix}
```

**The eigenvector for $`\lambda = 5`$.**

```math
A - 5I = \begin{bmatrix} -3 & 1 & 0 \\ 0 & -2 & 1 \\ 0 & 0 & 0 \end{bmatrix}
```

Now $`v_3`$ is free. The second row gives $`v_3 = 2v_2`$, and the first gives $`v_2 = 3v_1`$. Taking $`v_1 = 1`$,

```math
\mathbf{v} = \begin{bmatrix} 1 \\ 3 \\ 6 \end{bmatrix}
```

*Check the last one.*

```math
\begin{aligned}
A\begin{bmatrix} 1 \\ 3 \\ 6 \end{bmatrix} &= \begin{bmatrix} 2 + 3 \\ 9 + 6 \\ 30 \end{bmatrix} \\[6pt]
&= \begin{bmatrix} 5 \\ 15 \\ 30 \end{bmatrix} = 5\begin{bmatrix} 1 \\ 3 \\ 6 \end{bmatrix}
\end{aligned}
```

The three eigenvalues are different, so the three eigenvectors are independent.

### Exercise 4

**(a)** *Look at $`A - I`$.* Subtracting $`1`$ from each diagonal entry leaves the matrix whose entries are all $`1`$:

```math
A - I = \begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix}
```

Its three rows are equal, so it is singular. That makes $`\lambda = 1`$ an eigenvalue.

*The eigenspace* is the null space of $`A - I`$. All three rows give the same equation,

```math
v_1 + v_2 + v_3 = 0
```

with $`v_2`$ and $`v_3`$ free. The two special solutions are a basis:

```math
\begin{bmatrix} -1 \\ 1 \\ 0 \end{bmatrix}, \qquad \begin{bmatrix} -1 \\ 0 \\ 1 \end{bmatrix}
```

The eigenspace is a plane. The eigenvalue $`1`$ has two independent eigenvectors, so it counts twice.

**(b)** *Use the trace.* The three eigenvalues add up to the trace, which is $`2 + 2 + 2 = 6`$. Two of them are $`1`$ and $`1`$, so the third is

```math
\lambda = 6 - 1 - 1 = 4
```

*Its eigenvector.*

```math
A - 4I = \begin{bmatrix} -2 & 1 & 1 \\ 1 & -2 & 1 \\ 1 & 1 & -2 \end{bmatrix}
```

Each row adds up to zero, so the vector $`(1, 1, 1)`$ is in the null space:

```math
\mathbf{v} = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}
```

*Check.* Each row of $`A`$ adds up to $`4`$, so $`A`$ sends $`(1, 1, 1)`$ to $`(4, 4, 4)`$, which is $`4`$ times $`(1, 1, 1)`$.

*A second check.* The product of the eigenvalues should be the determinant. Expanding along the first row,

```math
\begin{aligned}
\det(A) &= 2(4 - 1) - 1(2 - 1) + 1(1 - 2) \\
&= 6 - 1 - 1 = 4
\end{aligned}
```

and $`(1)(1)(4) = 4`$ as well.

**What the answer shows.** The eigenvector $`(1, 1, 1)`$ is perpendicular to the plane $`v_1 + v_2 + v_3 = 0`$ that holds the other eigenvectors. That is no accident. The matrix is symmetric, and Chapter 6 shows that a symmetric matrix always has perpendicular eigenvectors.

### Exercise 5

**(a)** *The determinant is the product of the eigenvalues, and the trace is their sum.*

```math
\begin{aligned}
\det(A) &= (1)(2)(-3) = -6 \\
\operatorname{tr}(A) &= 1 + 2 - 3 = 0
\end{aligned}
```

**(b)** *Square each eigenvalue.* If $`A\mathbf{v} = \lambda\mathbf{v}`$, then

```math
A^2\mathbf{v} = A(\lambda\mathbf{v}) = \lambda\,A\mathbf{v} = \lambda^2\mathbf{v}
```

So $`A^2`$ has the same eigenvectors, with the eigenvalues $`1`$, $`4`$ and $`9`$.

**(c)** *Take reciprocals.* Multiply $`A\mathbf{v} = \lambda\mathbf{v}`$ by $`A^{-1}`$, and then divide by $`\lambda`$:

```math
\mathbf{v} = \lambda\,A^{-1}\mathbf{v} \qquad\Longrightarrow\qquad A^{-1}\mathbf{v} = \frac{1}{\lambda}\,\mathbf{v}
```

So $`A^{-1}`$ has the eigenvalues $`1`$, $`\tfrac{1}{2}`$ and $`-\tfrac{1}{3}`$. No eigenvalue of $`A`$ is zero, so $`A`$ is invertible and the division is allowed.

**(d)** *Add $`4`$ to each eigenvalue.*

```math
(A + 4I)\mathbf{v} = A\mathbf{v} + 4\mathbf{v} = (\lambda + 4)\mathbf{v}
```

So $`A + 4I`$ has the eigenvalues $`5`$, $`6`$ and $`1`$.

**(e)** *No.* By the same rule, $`A + 3I`$ has the eigenvalues $`4`$, $`5`$ and $`-3 + 3 = 0`$. A matrix with the eigenvalue $`0`$ is singular, because there is a nonzero vector $`\mathbf{v}`$ with $`(A + 3I)\mathbf{v} = \mathbf{0}`$. Its determinant is the product $`(4)(5)(0) = 0`$.

### Exercise 6

**(a)** *Think about what the projection does to each vector.*

A vector that lies in the plane is left alone, $`P\mathbf{v} = \mathbf{v}`$. So every nonzero vector of the plane is an eigenvector with the eigenvalue $`1`$. The plane has dimension $`2`$, so the eigenvalue $`1`$ counts twice, and its eigenspace is the plane itself.

A vector perpendicular to the plane is sent to zero, $`P\mathbf{v} = \mathbf{0} = 0\,\mathbf{v}`$. The perpendicular direction is that of the normal vector $`(1, 1, 1)`$. So $`0`$ is an eigenvalue, and its eigenspace is the line through $`(1, 1, 1)`$.

That makes three eigenvalues for a $`3 \times 3`$ matrix, so there are no others:

```math
\lambda = 1, \ 1, \ 0
```

**(b)** *Sum and product.*

```math
\begin{aligned}
\operatorname{tr}(P) &= 1 + 1 + 0 = 2 \\
\det(P) &= (1)(1)(0) = 0
\end{aligned}
```

The determinant is zero because a projection flattens space onto a plane, and that cannot be undone. The trace of a projection matrix is always the dimension of the subspace it projects onto.

*Check with the matrix itself.* The projection onto this plane is the identity minus the projection onto the line through $`(1, 1, 1)`$:

```math
P = \frac{1}{3}\begin{bmatrix} 2 & -1 & -1 \\ -1 & 2 & -1 \\ -1 & -1 & 2 \end{bmatrix}
```

Its diagonal entries add up to $`\tfrac{6}{3} = 2`$.

**(c)** *Use the eigenvalues of $`P`$.* If $`P\mathbf{v} = \lambda\mathbf{v}`$, then

```math
(2P - I)\mathbf{v} = 2\lambda\mathbf{v} - \mathbf{v} = (2\lambda - 1)\mathbf{v}
```

So the eigenvalues of the reflection are $`2(1) - 1 = 1`$, twice, and $`2(0) - 1 = -1`$:

```math
\lambda = 1, \ 1, \ -1
```

This is what a mirror does. Vectors in the plane of the mirror stay where they are, and the perpendicular direction is reversed.

*The determinant* is the product of the eigenvalues, $`(1)(1)(-1) = -1`$. A reflection does not change volumes, and it turns space inside out.

### Exercise 7

**(a)** *Test the two numbers.* A number $`\lambda`$ is an eigenvalue of $`A`$ exactly when $`\det(A - \lambda I) = 0`$.

```math
\begin{aligned}
\det(A - I) &= \begin{vmatrix} 0 & 2 \\ 3 & 3 \end{vmatrix} = -6 \\[6pt]
\det(A + 2I) &= \begin{vmatrix} 3 & 2 \\ 3 & 6 \end{vmatrix} = 12
\end{aligned}
```

Neither determinant is zero, so neither $`1`$ nor $`-2`$ is an eigenvalue of $`A`$.

*The true eigenvalues.* The characteristic equation is

```math
\begin{aligned}
\det(A - \lambda I) &= (1 - \lambda)(4 - \lambda) - 6 \\
&= \lambda^2 - 5\lambda - 2 = 0
\end{aligned}
```

and the quadratic formula gives

```math
\lambda = \frac{5 \pm \sqrt{25 + 8}}{2} = \frac{5 \pm \sqrt{33}}{2}
```

These are approximately $`5.37`$ and $`-0.37`$.

**(b)** *Row operations change the eigenvalues.* The numbers $`1`$ and $`-2`$ are the eigenvalues of $`U`$, because $`U`$ is triangular. But $`U`$ is a different matrix from $`A`$.

Elimination keeps the solutions of $`A\mathbf{x} = \mathbf{0}`$, and it keeps the row space. It does not keep the equation $`A\mathbf{v} = \lambda\mathbf{v}`$, in which the matrix stands on one side only. Eigenvalues have to come from the characteristic equation of $`A`$ itself.

**(c)** *The product.* The diagonal entries of $`U`$ are the pivots of $`A`$. No rows were exchanged, so their product is the determinant of $`A`$. The product of the eigenvalues is the determinant as well:

```math
\begin{aligned}
(1)(-2) &= -2 \\[4pt]
\frac{5 + \sqrt{33}}{2} \cdot \frac{5 - \sqrt{33}}{2} &= \frac{25 - 33}{4} = -2
\end{aligned}
```

Both equal $`\det(A) = 4 - 6 = -2`$. The sums are different, though. The pivots add up to $`-1`$, and the eigenvalues add up to the trace, $`5`$.

## Section 5.2: Diagonalization & Matrix Powers

### Exercise 8

**Step 1: the eigenvalues.**

```math
\begin{aligned}
\det(A - \lambda I) &= (1 - \lambda)(2 - \lambda) - 6 \\
&= \lambda^2 - 3\lambda - 4 \\
&= (\lambda - 4)(\lambda + 1)
\end{aligned}
```

So $`\lambda_1 = 4`$ and $`\lambda_2 = -1`$.

**Step 2: the eigenvectors.** For $`\lambda_1 = 4`$,

```math
A - 4I = \begin{bmatrix} -3 & 2 \\ 3 & -2 \end{bmatrix}
```

Both rows say $`3v_1 = 2v_2`$, so $`\mathbf{v}_1 = (2, 3)`$.

For $`\lambda_2 = -1`$,

```math
A + I = \begin{bmatrix} 2 & 2 \\ 3 & 3 \end{bmatrix}
```

Both rows say $`v_1 + v_2 = 0`$, so $`\mathbf{v}_2 = (1, -1)`$.

**Step 3: build $`P`$ and $`D`$.** The eigenvectors go into the columns of $`P`$, and the eigenvalues go on the diagonal of $`D`$ in the same order:

```math
P = \begin{bmatrix} 2 & 1 \\ 3 & -1 \end{bmatrix}, \qquad D = \begin{bmatrix} 4 & 0 \\ 0 & -1 \end{bmatrix}
```

**Step 4: the inverse of $`P`$.** The determinant of $`P`$ is $`-2 - 3 = -5`$, so

```math
P^{-1} = \frac{1}{-5}\begin{bmatrix} -1 & -1 \\ -3 & 2 \end{bmatrix} = \frac{1}{5}\begin{bmatrix} 1 & 1 \\ 3 & -2 \end{bmatrix}
```

**Step 5: check.** Multiplying $`P`$ by $`D`$ multiplies the columns of $`P`$ by $`4`$ and by $`-1`$:

```math
PD = \begin{bmatrix} 8 & -1 \\ 12 & 1 \end{bmatrix}
```

Then

```math
\begin{aligned}
PDP^{-1} &= \frac{1}{5}\begin{bmatrix} 8 & -1 \\ 12 & 1 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 3 & -2 \end{bmatrix} \\[6pt]
&= \frac{1}{5}\begin{bmatrix} 8 - 3 & 8 + 2 \\ 12 + 3 & 12 - 2 \end{bmatrix} \\[6pt]
&= \frac{1}{5}\begin{bmatrix} 5 & 10 \\ 15 & 10 \end{bmatrix} = \begin{bmatrix} 1 & 2 \\ 3 & 2 \end{bmatrix}
\end{aligned}
```

which is $`A`$.

**Other answers.** The eigenvectors can be scaled, and the two columns of $`P`$ can be listed in the other order, provided the diagonal of $`D`$ is reordered to match. Each such choice gives a correct diagonalization.

### Exercise 9

**Step 1: the rule $`A^k = PD^kP^{-1}`$.** In a power of $`A = PDP^{-1}`$, every inner pair $`P^{-1}P`$ cancels, so only $`D`$ is raised to the power. And a power of a diagonal matrix is found one entry at a time:

```math
D^k = \begin{bmatrix} 4^k & 0 \\ 0 & (-1)^k \end{bmatrix}
```

**Step 2: multiply out.** The product $`PD^k`$ multiplies the columns of $`P`$ by $`4^k`$ and by $`(-1)^k`$:

```math
PD^k = \begin{bmatrix} 2 \cdot 4^k & (-1)^k \\ 3 \cdot 4^k & -(-1)^k \end{bmatrix}
```

Multiplying on the right by the matrix $`P^{-1}`$ of Exercise 8, whose rows are $`\tfrac{1}{5}(1, 1)`$ and $`\tfrac{1}{5}(3, -2)`$, gives the four entries of $`A^k`$:

```math
\begin{aligned}
\text{row 1:}\quad & \tfrac{1}{5}\big(2 \cdot 4^k + 3(-1)^k\big), \\
& \tfrac{1}{5}\big(2 \cdot 4^k - 2(-1)^k\big) \\[6pt]
\text{row 2:}\quad & \tfrac{1}{5}\big(3 \cdot 4^k - 3(-1)^k\big), \\
& \tfrac{1}{5}\big(3 \cdot 4^k + 2(-1)^k\big)
\end{aligned}
```

**Step 3: collect the two powers.** Gather the terms with $`4^k`$ into one matrix and the terms with $`(-1)^k`$ into another:

```math
A^k = \frac{4^k}{5}\begin{bmatrix} 2 & 2 \\ 3 & 3 \end{bmatrix} + \frac{(-1)^k}{5}\begin{bmatrix} 3 & -2 \\ -3 & 2 \end{bmatrix}
```

*Check for $`k = 1`$.*

```math
\begin{aligned}
A^1 &= \frac{4}{5}\begin{bmatrix} 2 & 2 \\ 3 & 3 \end{bmatrix} - \frac{1}{5}\begin{bmatrix} 3 & -2 \\ -3 & 2 \end{bmatrix} \\[6pt]
&= \frac{1}{5}\begin{bmatrix} 5 & 10 \\ 15 & 10 \end{bmatrix} = \begin{bmatrix} 1 & 2 \\ 3 & 2 \end{bmatrix}
\end{aligned}
```

That is $`A`$.

**Step 4: the fourth power.** With $`k = 4`$, the powers are $`4^4 = 256`$ and $`(-1)^4 = 1`$:

```math
\begin{aligned}
A^4 &= \frac{256}{5}\begin{bmatrix} 2 & 2 \\ 3 & 3 \end{bmatrix} + \frac{1}{5}\begin{bmatrix} 3 & -2 \\ -3 & 2 \end{bmatrix} \\[6pt]
&= \frac{1}{5}\begin{bmatrix} 515 & 510 \\ 765 & 770 \end{bmatrix} \\[6pt]
&= \begin{bmatrix} 103 & 102 \\ 153 & 154 \end{bmatrix}
\end{aligned}
```

**Step 5: check by squaring.** First $`A^2`$:

```math
A^2 = \begin{bmatrix} 1 + 6 & 2 + 4 \\ 3 + 6 & 6 + 4 \end{bmatrix} = \begin{bmatrix} 7 & 6 \\ 9 & 10 \end{bmatrix}
```

Then its square:

```math
\begin{aligned}
(A^2)^2 &= \begin{bmatrix} 49 + 54 & 42 + 60 \\ 63 + 90 & 54 + 100 \end{bmatrix} \\[6pt]
&= \begin{bmatrix} 103 & 102 \\ 153 & 154 \end{bmatrix}
\end{aligned}
```

The two answers agree.

**What the formula shows.** For large $`k`$ the term with $`4^k`$ dominates. Each further multiplication by $`A`$ then multiplies every entry by about $`4`$, the larger eigenvalue.

### Exercise 10

A real $`2 \times 2`$ matrix can be diagonalized with real numbers exactly when it has two independent real eigenvectors.

**(a)** *No.* The matrix is triangular, so its eigenvalues are $`3`$ and $`3`$: one eigenvalue, repeated. Its eigenvectors solve $`(A - 3I)\mathbf{v} = \mathbf{0}`$, and

```math
A - 3I = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}
```

This says only that $`v_2 = 0`$. The eigenvectors are the multiples of $`(1, 0)`$. That is one line, where two independent directions are needed. There are not enough eigenvectors to fill the columns of an invertible matrix $`P`$.

**(b)** *Yes.* The eigenvalues $`3`$ and $`2`$ are different, and eigenvectors that belong to different eigenvalues are independent. They are $`(1, 0)`$ for $`\lambda = 3`$ and $`(1, -1)`$ for $`\lambda = 2`$, so one diagonalization is

```math
P = \begin{bmatrix} 1 & 1 \\ 0 & -1 \end{bmatrix}, \qquad D = \begin{bmatrix} 3 & 0 \\ 0 & 2 \end{bmatrix}
```

**(c)** *Yes.* The matrix is $`3I`$, which is diagonal already: take $`P = I`$ and $`D = 3I`$. It has the same repeated eigenvalue as the matrix of part (a). But now $`A - 3I`$ is the zero matrix, so every nonzero vector is an eigenvector, and two independent ones are easy to find.

Parts (a) and (c) show that a repeated eigenvalue settles nothing by itself. What matters is the number of independent eigenvectors.

**(d)** *Not with real numbers.* The characteristic equation is

```math
\det(A - \lambda I) = \begin{vmatrix} -\lambda & 1 \\ -1 & -\lambda \end{vmatrix} = \lambda^2 + 1 = 0
```

It has no real solution. Its roots are $`\lambda = i`$ and $`\lambda = -i`$.

Geometrically, the matrix turns the plane through $`90^\circ`$ clockwise. It moves every nonzero vector off its own line, so no real vector can be an eigenvector. If complex numbers are allowed, the two different eigenvalues $`i`$ and $`-i`$ do give a diagonalization.

### Exercise 11

**(a)** *False.* Invertibility asks whether $`0`$ is an eigenvalue. Diagonalizability asks whether there are enough eigenvectors. These are different questions. The matrix

```math
A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}
```

is invertible, since $`\det(A) = 1`$. But its only eigenvalue is $`1`$, and $`(A - I)\mathbf{v} = \mathbf{0}`$ says that $`v_2 = 0`$. Its eigenvectors fill only the line through $`(1, 0)`$, so it cannot be diagonalized.

**(b)** *False.* The matrix

```math
A = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}
```

is diagonal already, so it can certainly be diagonalized. But $`0`$ is one of its eigenvalues and its determinant is $`0`$, so it is not invertible.

**(c)** *True.* If $`A = PDP^{-1}`$, then

```math
A^2 = PDP^{-1}PDP^{-1} = PD^2P^{-1}
```

and $`D^2`$ is diagonal. The same matrix $`P`$ diagonalizes $`A^2`$. The eigenvectors are unchanged, and the eigenvalues are squared.

**(d)** *True.* The three eigenvalues are different, and eigenvectors that belong to different eigenvalues are independent. So the matrix has three independent eigenvectors, which is exactly what a $`3 \times 3`$ matrix needs.

### Exercise 12

**The idea.** Run the diagonalization backward. If the eigenvectors are the columns of $`P`$ and the eigenvalues are on the diagonal of $`D`$, then the matrix is $`A = PDP^{-1}`$.

**Step 1: the matrices $`P`$, $`D`$ and $`P^{-1}`$.**

```math
P = \begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix}, \qquad D = \begin{bmatrix} 2 & 0 \\ 0 & 5 \end{bmatrix}
```

The determinant of $`P`$ is $`2 - 1 = 1`$, so

```math
P^{-1} = \begin{bmatrix} 2 & -1 \\ -1 & 1 \end{bmatrix}
```

**Step 2: multiply.** The product $`PD`$ multiplies the columns of $`P`$ by $`2`$ and by $`5`$:

```math
PD = \begin{bmatrix} 2 & 5 \\ 2 & 10 \end{bmatrix}
```

Then

```math
\begin{aligned}
A &= \begin{bmatrix} 2 & 5 \\ 2 & 10 \end{bmatrix}\begin{bmatrix} 2 & -1 \\ -1 & 1 \end{bmatrix} \\[6pt]
&= \begin{bmatrix} 4 - 5 & -2 + 5 \\ 4 - 10 & -2 + 10 \end{bmatrix} \\[6pt]
&= \begin{bmatrix} -1 & 3 \\ -6 & 8 \end{bmatrix}
\end{aligned}
```

**Step 3: check.**

```math
\begin{aligned}
A\begin{bmatrix} 1 \\ 1 \end{bmatrix} &= \begin{bmatrix} -1 + 3 \\ -6 + 8 \end{bmatrix} = \begin{bmatrix} 2 \\ 2 \end{bmatrix} \\[6pt]
A\begin{bmatrix} 1 \\ 2 \end{bmatrix} &= \begin{bmatrix} -1 + 6 \\ -6 + 16 \end{bmatrix} = \begin{bmatrix} 5 \\ 10 \end{bmatrix}
\end{aligned}
```

The first result is $`2`$ times $`(1, 1)`$, and the second is $`5`$ times $`(1, 2)`$.

Also the trace is $`-1 + 8 = 7 = 2 + 5`$, and the determinant is $`-8 + 18 = 10 = (2)(5)`$.

**The answer is unique.** A matrix is determined by what it does to a basis, and the two eigenvectors are a basis of the plane.

### Exercise 13

**(a)** *The matrix.* The vector $`\mathbf{u}_{k+1} = (G_{k+2}, G_{k+1})`$ has to be computed from $`\mathbf{u}_k = (G_{k+1}, G_k)`$. Its first component uses the rule of the sequence, and its second component just copies:

```math
\begin{aligned}
G_{k+2} &= 1 \cdot G_{k+1} + 2 \cdot G_k \\
G_{k+1} &= 1 \cdot G_{k+1} + 0 \cdot G_k
\end{aligned}
```

The coefficients are the entries of the matrix:

```math
A = \begin{bmatrix} 1 & 2 \\ 1 & 0 \end{bmatrix}
```

The starting vector is $`\mathbf{u}_0 = (G_1, G_0) = (1, 0)`$.

**(b)** *The eigenvalues.*

```math
\begin{aligned}
\det(A - \lambda I) &= (1 - \lambda)(-\lambda) - 2 \\
&= \lambda^2 - \lambda - 2 \\
&= (\lambda - 2)(\lambda + 1)
\end{aligned}
```

So $`\lambda_1 = 2`$ and $`\lambda_2 = -1`$.

*The eigenvectors.* For $`\lambda_1 = 2`$,

```math
A - 2I = \begin{bmatrix} -1 & 2 \\ 1 & -2 \end{bmatrix}
```

gives $`v_1 = 2v_2`$, so $`\mathbf{v}_1 = (2, 1)`$. For $`\lambda_2 = -1`$,

```math
A + I = \begin{bmatrix} 2 & 2 \\ 1 & 1 \end{bmatrix}
```

gives $`v_1 = -v_2`$, so $`\mathbf{v}_2 = (1, -1)`$.

**(c)** *Step 1: write $`\mathbf{u}_0`$ in terms of the eigenvectors.* We need $`c_1(2, 1) + c_2(1, -1) = (1, 0)`$:

```math
\begin{aligned}
2c_1 + c_2 &= 1 \\
c_1 - c_2 &= 0
\end{aligned}
```

The second equation gives $`c_1 = c_2`$, and then the first gives $`3c_1 = 1`$. So $`c_1 = c_2 = \tfrac{1}{3}`$.

*Step 2: multiply each eigenvector by the power of its eigenvalue.*

```math
\mathbf{u}_k = \frac{2^k}{3}\begin{bmatrix} 2 \\ 1 \end{bmatrix} + \frac{(-1)^k}{3}\begin{bmatrix} 1 \\ -1 \end{bmatrix}
```

*Step 3: read off $`G_k`$.* It is the second component of $`\mathbf{u}_k`$:

```math
G_k = \frac{2^k - (-1)^k}{3}
```

*Check.*

```math
\begin{aligned}
G_0 &= \tfrac{1}{3}(1 - 1) = 0 \\
G_1 &= \tfrac{1}{3}(2 + 1) = 1 \\
G_2 &= \tfrac{1}{3}(4 - 1) = 1 \\
G_3 &= \tfrac{1}{3}(8 + 1) = 3 \\
G_4 &= \tfrac{1}{3}(16 - 1) = 5 \\
G_5 &= \tfrac{1}{3}(32 + 1) = 11 \\
G_6 &= \tfrac{1}{3}(64 - 1) = 21
\end{aligned}
```

These are the terms listed in the exercise.

**What the formula shows.** The numbers roughly double at each step, because the larger eigenvalue is $`2`$. The other eigenvalue, $`-1`$, contributes only the small correction $`\pm\tfrac{1}{3}`$, which is exactly what is needed to turn $`2^k/3`$ into a whole number.

## Section 5.3: Discrete Dynamical Systems & Markov Chains

### Exercise 14

**The eigenvalues.** They are the roots of the characteristic equation $`\det(M - \lambda I) = 0`$. For a $`2 \times 2`$ matrix this equation is

```math
\lambda^2 - \operatorname{tr}(M)\,\lambda + \det(M) = 0
```

*The trace and the determinant.*

```math
\begin{aligned}
\operatorname{tr}(M) &= 0.8 + 0.7 = 1.5 \\[4pt]
\det(M) &= (0.8)(0.7) - (0.3)(0.2) \\
&= 0.56 - 0.06 = 0.5
\end{aligned}
```

*The characteristic equation.*

```math
\lambda^2 - 1.5\,\lambda + 0.5 = 0
```

*Factor it.*

```math
(\lambda - 1)(\lambda - 0.5) = 0
```

So the eigenvalues are

```math
\lambda_1 = 1 \qquad\text{and}\qquad \lambda_2 = 0.5
```

An eigenvalue of $`1`$ was to be expected: every Markov matrix has one, because each of its columns adds up to $`1`$.

**The steady state.** The steady-state vector $`\mathbf{q}`$ is the eigenvector for $`\lambda_1 = 1`$, scaled so that its entries add up to $`1`$. It satisfies $`(M - I)\,\mathbf{q} = \mathbf{0}`$:

```math
\begin{bmatrix} -0.2 & 0.3 \\ 0.2 & -0.3 \end{bmatrix}
\begin{bmatrix} q_1 \\ q_2 \end{bmatrix}
=
\begin{bmatrix} 0 \\ 0 \end{bmatrix}
```

The two rows say the same thing. The first one gives

```math
-0.2\,q_1 + 0.3\,q_2 = 0 \qquad\Longrightarrow\qquad q_1 = 1.5\,q_2
```

*Make the entries add up to $`1`$.*

```math
\begin{aligned}
q_1 + q_2 &= 1 \\
1.5\,q_2 + q_2 &= 1 \\
2.5\,q_2 &= 1 \\
q_2 &= 0.4
\end{aligned}
```

Then $`q_1 = 1.5\,(0.4) = 0.6`$, and

```math
\mathbf{q} = \begin{bmatrix} 0.6 \\ 0.4 \end{bmatrix}
```

**Check.** Multiplying by $`M`$ leaves $`\mathbf{q}`$ unchanged:

```math
\begin{aligned}
M\mathbf{q} &= \begin{bmatrix} (0.8)(0.6) + (0.3)(0.4) \\ (0.2)(0.6) + (0.7)(0.4) \end{bmatrix} \\[6pt]
&= \begin{bmatrix} 0.48 + 0.12 \\ 0.12 + 0.28 \end{bmatrix} = \begin{bmatrix} 0.6 \\ 0.4 \end{bmatrix}
\end{aligned}
```

### Exercise 15

**The second eigenvector.** Exercise 14 found $`\lambda_1 = 1`$ with eigenvector $`\mathbf{q}`$. For $`\lambda_2 = 0.5`$, solve $`(M - 0.5\,I)\,\mathbf{v}_2 = \mathbf{0}`$:

```math
\begin{bmatrix} 0.3 & 0.3 \\ 0.2 & 0.2 \end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \end{bmatrix}
=
\begin{bmatrix} 0 \\ 0 \end{bmatrix}
\qquad\Longrightarrow\qquad
\mathbf{v}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}
```

**Powers of $`M`$.** With the eigenvectors in the columns of $`P`$ and the eigenvalues on the diagonal of $`D`$,

```math
M = PDP^{-1} \qquad\Longrightarrow\qquad M^k = PD^kP^{-1}
```

All the inner factors $`P^{-1}P`$ cancel. A power of a diagonal matrix is found entry by entry:

```math
D^k = \begin{bmatrix} 1^k & 0 \\ 0 & (0.5)^k \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & (0.5)^k \end{bmatrix}
```

**What happens to a starting vector.** Write the starting vector as a combination of the two eigenvectors:

```math
\mathbf{u}_0 = c_1\,\mathbf{q} + c_2\,\mathbf{v}_2
```

Each multiplication by $`M`$ multiplies each eigenvector by its eigenvalue. After $`k`$ steps,

```math
M^k\mathbf{u}_0 = c_1\,(1)^k\,\mathbf{q} + c_2\,(0.5)^k\,\mathbf{v}_2
```

**Let $`k \to \infty`$.** The first term never changes. The second is halved at every step and dies away:

```math
(0.5)^k \to 0 \qquad\Longrightarrow\qquad M^k\mathbf{u}_0 \to c_1\,\mathbf{q}
```

**Why $`c_1 = 1`$.** Add up the entries on both sides of $`\mathbf{u}_0 = c_1\,\mathbf{q} + c_2\,\mathbf{v}_2`$. The entries of $`\mathbf{u}_0`$ add up to $`1`$, because it is a probability vector. So do the entries of $`\mathbf{q}`$. The entries of $`\mathbf{v}_2`$ add up to $`1 - 1 = 0`$. Therefore

```math
1 = c_1\cdot 1 + c_2\cdot 0 \qquad\Longrightarrow\qquad c_1 = 1
```

**Conclusion.** For every starting probability vector,

```math
M^k\mathbf{u}_0 \to \mathbf{q} = \begin{bmatrix} 0.6 \\ 0.4 \end{bmatrix}
```

The steady state does not depend on where the chain starts. The eigenvalue $`0.5`$ sets the speed: the distance from the steady state is halved at every step.

### Exercise 16

The solution of $`\mathbf{u}_{k+1} = A\mathbf{u}_k`$ is $`\mathbf{u}_k = c_1\lambda_1^k\mathbf{v}_1 + c_2\lambda_2^k\mathbf{v}_2`$, so the sizes of the eigenvalues decide everything.

**(a)** *Approaches zero.* The matrix is triangular, so its eigenvalues are its diagonal entries, $`0.5`$ and $`0.9`$. Both are smaller than $`1`$ in absolute value, so both terms die away. From every starting point $`\mathbf{u}_k \to \mathbf{0}`$, and the system is stable. The decay is slow, because $`0.9^k`$ loses only a tenth of its size at each step.

**(b)** *Grows without bound.* The matrix is triangular, with the eigenvalues $`1.1`$ and $`0.4`$. The term with $`1.1^k`$ grows by $`10\%`$ at every step, so $`\mathbf{u}_k`$ grows without bound from almost every starting point. The only exceptions are the starting vectors with $`c_1 = 0`$. Those are the multiples of the other eigenvector, $`(0, 1)`$, and they shrink to zero.

**(c)** *Approaches a steady state.* The trace is $`1.2`$ and the determinant is $`0.36 - 0.16 = 0.2`$, so the characteristic equation is

```math
\lambda^2 - 1.2\lambda + 0.2 = (\lambda - 1)(\lambda - 0.2) = 0
```

The eigenvalues are $`1`$ and $`0.2`$. The term with $`0.2^k`$ dies away quickly, and the term with $`1^k`$ does not change. So $`\mathbf{u}_k`$ approaches a multiple of the eigenvector for $`\lambda = 1`$, which is $`(1, 1)`$:

```math
\mathbf{u}_k \to c_1\begin{bmatrix} 1 \\ 1 \end{bmatrix}
```

This is a Markov matrix. Its steady state shares the total equally between the two components.

**(d)** *None of these.* The characteristic equation is $`\lambda^2 - 1 = 0`$, so the eigenvalues are $`1`$ and $`-1`$. Neither term dies away, and the term with $`(-1)^k`$ changes sign at every step. The matrix exchanges the two components of a vector, so the sequence alternates between two states forever:

```math
\begin{bmatrix} a \\ b \end{bmatrix} \to \begin{bmatrix} b \\ a \end{bmatrix} \to \begin{bmatrix} a \\ b \end{bmatrix} \to \cdots
```

It does not grow and it does not die out. It settles down only if it starts with $`a = b`$. An eigenvalue of absolute value exactly $`1`$, other than $`1`$ itself, produces an oscillation that never fades.

### Exercise 17

**(a)** *The matrix.* Let the state be $`\mathbf{u} = (\text{bikes at A}, \text{bikes at B})`$. Each column of $`M`$ says where the bikes of one station go. Of the bikes at A, $`70\%`$ stay and $`30\%`$ move to B. Of the bikes at B, $`10\%`$ move to A and $`90\%`$ stay.

```math
M = \begin{bmatrix} 0.7 & 0.1 \\ 0.3 & 0.9 \end{bmatrix}
```

Each column adds up to $`1`$, as it must, because no bike is lost.

*The eigenvalues.* A Markov matrix always has the eigenvalue $`1`$. The trace is $`0.7 + 0.9 = 1.6`$, so the other eigenvalue is

```math
\lambda_2 = 1.6 - 1 = 0.6
```

*The steady state* solves $`(M - I)\mathbf{q} = \mathbf{0}`$, and

```math
M - I = \begin{bmatrix} -0.3 & 0.1 \\ 0.3 & -0.1 \end{bmatrix}
```

Both rows say $`q_2 = 3q_1`$. So the steady state is a multiple of $`(1, 3)`$: one quarter of the bikes at A, and three quarters at B. With $`200`$ bikes, the long-run numbers are

```math
50 \ \text{at A}, \qquad 150 \ \text{at B}
```

*Check.* In the steady state, as many bikes go from A to B as from B to A: $`30\%`$ of $`50`$ is $`15`$ bikes, and $`10\%`$ of $`150`$ is $`15`$ bikes.

**(b)** *The second eigenvector.* For $`\lambda_2 = 0.6`$,

```math
M - 0.6\,I = \begin{bmatrix} 0.1 & 0.1 \\ 0.3 & 0.3 \end{bmatrix}
```

so $`v_1 + v_2 = 0`$, and $`\mathbf{v}_2 = (1, -1)`$.

*Split the starting vector.* The part along the steady state must carry the whole total of $`200`$ bikes, so it is $`(50, 150)`$. The rest is

```math
\begin{bmatrix} 200 \\ 0 \end{bmatrix} - \begin{bmatrix} 50 \\ 150 \end{bmatrix} = \begin{bmatrix} 150 \\ -150 \end{bmatrix} = 150\begin{bmatrix} 1 \\ -1 \end{bmatrix}
```

*The formula.* Each day multiplies the first part by $`1`$ and the second part by $`0.6`$:

```math
\mathbf{u}_k = \begin{bmatrix} 50 \\ 150 \end{bmatrix} + 150\,(0.6)^k\begin{bmatrix} 1 \\ -1 \end{bmatrix}
```

*Check for $`k = 1`$.* Since $`150(0.6) = 90`$, the formula gives $`\mathbf{u}_1 = (140, 60)`$. Directly, $`70\%`$ of the $`200`$ bikes stay at A and $`30\%`$ move to B, which is $`(140, 60)`$.

*Check for $`k = 2`$.* Since $`150(0.36) = 54`$, the formula gives $`\mathbf{u}_2 = (104, 96)`$. Directly,

```math
M\begin{bmatrix} 140 \\ 60 \end{bmatrix} = \begin{bmatrix} 98 + 6 \\ 42 + 54 \end{bmatrix} = \begin{bmatrix} 104 \\ 96 \end{bmatrix}
```

**(c)** *The distance to the steady state.* After $`k`$ days station A has $`50 + 150(0.6)^k`$ bikes, which is $`150(0.6)^k`$ more than its long-run value. That excess is multiplied by $`0.6`$ every day. For $`k = 0, 1, \dots, 7`$ it is about

```math
150,\ \ 90,\ \ 54,\ \ 32.4,\ \ 19.4,\ \ 11.7,\ \ 7.0,\ \ 4.2
```

It first drops below $`5`$ on day $`7`$.

*With logarithms.* The condition $`150(0.6)^k \lt 5`$ says $`(0.6)^k \lt \tfrac{1}{30}`$, that is,

```math
k \gt \frac{\ln 30}{\ln(1/0.6)} \approx \frac{3.40}{0.51} \approx 6.7
```

So the first whole number of days is $`k = 7`$.

### Exercise 18

**(a)** *The matrix.* Number the rooms $`1`$, $`2`$, $`3`$. Column $`j`$ holds the probabilities of where the cleaner goes from room $`j`$: $`\tfrac{1}{2}`$ on the diagonal, for staying, and $`\tfrac{1}{4}`$ for each of the other two rooms.

```math
M = \begin{bmatrix} 1/2 & 1/4 & 1/4 \\ 1/4 & 1/2 & 1/4 \\ 1/4 & 1/4 & 1/2 \end{bmatrix}
```

No entry is negative, and each column adds up to $`\tfrac{1}{2} + \tfrac{1}{4} + \tfrac{1}{4} = 1`$. It is a Markov matrix.

**(b)** *Multiply.* Each *row* of $`M`$ adds up to $`1`$ as well. So multiplying $`M`$ by a vector whose components are all equal returns the same vector. Each component of $`M\mathbf{q}`$ is

```math
\tfrac{1}{3}\left(\tfrac{1}{2} + \tfrac{1}{4} + \tfrac{1}{4}\right) = \tfrac{1}{3}
```

So $`M\mathbf{q} = \mathbf{q}`$. The components of $`\mathbf{q}`$ are positive and add up to $`1`$, so $`\mathbf{q}`$ is the steady-state probability vector.

In the long run the cleaner spends one third of its time in each room, which is what the symmetry of the rules suggests.

**(c)** *Look at $`M - \tfrac{1}{4}I`$.* Subtracting $`\tfrac{1}{4}`$ from each diagonal entry leaves a matrix whose entries are all $`\tfrac{1}{4}`$:

```math
M - \tfrac{1}{4}I = \frac{1}{4}\begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix}
```

Its rows are equal, so it is singular, and $`\lambda = \tfrac{1}{4}`$ is an eigenvalue. Its null space is the plane $`v_1 + v_2 + v_3 = 0`$, which has dimension $`2`$, so this eigenvalue counts twice. Together with $`\lambda = 1`$ that makes three:

```math
\lambda = 1, \quad \tfrac{1}{4}, \quad \tfrac{1}{4}
```

*Check with the trace.* The eigenvalues add up to $`1 + \tfrac{1}{4} + \tfrac{1}{4} = \tfrac{3}{2}`$, and the diagonal entries of $`M`$ add up to $`\tfrac{1}{2} + \tfrac{1}{2} + \tfrac{1}{2} = \tfrac{3}{2}`$.

*How quickly.* Write a starting probability vector as $`\mathbf{u}_0 = \mathbf{q} + (\mathbf{u}_0 - \mathbf{q})`$. The components of $`\mathbf{u}_0 - \mathbf{q}`$ add up to $`1 - 1 = 0`$, so that vector lies in the plane of eigenvectors for $`\lambda = \tfrac{1}{4}`$. Therefore

```math
\mathbf{u}_k = \mathbf{q} + \left(\tfrac{1}{4}\right)^k(\mathbf{u}_0 - \mathbf{q})
```

The distance from the steady state is divided by $`4`$ every minute.

*An example.* If the cleaner starts in room 1, then $`\mathbf{u}_0 = (1, 0, 0)`$, and after one minute

```math
\begin{aligned}
\mathbf{u}_1 &= \begin{bmatrix} 1/3 \\ 1/3 \\ 1/3 \end{bmatrix} + \frac{1}{4}\begin{bmatrix} 2/3 \\ -1/3 \\ -1/3 \end{bmatrix} \\[6pt]
&= \begin{bmatrix} 1/2 \\ 1/4 \\ 1/4 \end{bmatrix}
\end{aligned}
```

That is the first column of $`M`$, as it should be. After five minutes each probability is within $`\tfrac{2}{3} \cdot 4^{-5} \approx 0.0007`$ of $`\tfrac{1}{3}`$.

### Exercise 19

Write $`\mathbf{1}`$ for the vector whose components are all $`1`$. The sum of the components of a vector $`\mathbf{u}`$ is then the dot product $`\mathbf{1}^T\mathbf{u}`$. And the statement "each column of $`M`$ adds up to $`1`$" says that the row $`\mathbf{1}^T`$ times $`M`$ is the row $`\mathbf{1}^T`$ again:

```math
\mathbf{1}^TM = \mathbf{1}^T
```

**(a)** *Proof.* The sum of the components of $`M\mathbf{u}`$ is

```math
\mathbf{1}^T(M\mathbf{u}) = (\mathbf{1}^TM)\mathbf{u} = \mathbf{1}^T\mathbf{u}
```

which is the sum of the components of $`\mathbf{u}`$.

In words: column $`j`$ of $`M`$ shares out the amount $`u_j`$ among the states, in fractions that add up to $`1`$. Nothing is created, and nothing is lost.

**(b)** *Proof.* Apply part (a) to the eigenvector $`\mathbf{v}`$. The components of $`M\mathbf{v}`$ add up to the same total as those of $`\mathbf{v}`$. But $`M\mathbf{v} = \lambda\mathbf{v}`$, whose components add up to $`\lambda`$ times that total:

```math
\mathbf{1}^T\mathbf{v} = \mathbf{1}^T(M\mathbf{v}) = \mathbf{1}^T(\lambda\mathbf{v}) = \lambda\,\mathbf{1}^T\mathbf{v}
```

Bring everything to one side:

```math
(1 - \lambda)\,\mathbf{1}^T\mathbf{v} = 0
```

Since $`\lambda \neq 1`$, the factor $`1 - \lambda`$ is not zero. So $`\mathbf{1}^T\mathbf{v} = 0`$: the components of $`\mathbf{v}`$ add up to zero.

**(c)** *Proof.* Add up the components on both sides of

```math
\mathbf{u}_0 = c_1\mathbf{q} + c_2\mathbf{v}_2 + \dots + c_n\mathbf{v}_n
```

The components of $`\mathbf{q}`$ add up to $`1`$. By part (b), the components of each of $`\mathbf{v}_2, \dots, \mathbf{v}_n`$ add up to $`0`$. So

```math
\mathbf{1}^T\mathbf{u}_0 = c_1(1) + c_2(0) + \dots + c_n(0) = c_1
```

*What it means.* When the other eigenvalues are smaller than $`1`$ in absolute value, $`M^k\mathbf{u}_0`$ approaches $`c_1\mathbf{q}`$. So the limit depends on the starting vector only through its total. Two starting distributions with the same total end at the same steady state, and a probability vector, whose total is $`1`$, always ends at $`\mathbf{q}`$ itself.

### Exercise 20

**(a)** *The eigenvalues.*

```math
\begin{aligned}
\det(A - \lambda I) &= (-\lambda)(0.5 - \lambda) - (3)(0.5) \\
&= \lambda^2 - 0.5\lambda - 1.5 \\
&= (\lambda - 1.5)(\lambda + 1)
\end{aligned}
```

So $`\lambda_1 = 1.5`$ and $`\lambda_2 = -1`$.

*The eigenvectors.* For $`\lambda_1 = 1.5`$,

```math
A - 1.5\,I = \begin{bmatrix} -1.5 & 3 \\ 0.5 & -1 \end{bmatrix}
```

Both rows say $`v_1 = 2v_2`$, so $`\mathbf{v}_1 = (2, 1)`$. For $`\lambda_2 = -1`$,

```math
A + I = \begin{bmatrix} 1 & 3 \\ 0.5 & 1.5 \end{bmatrix}
```

Both rows say $`v_1 = -3v_2`$, so $`\mathbf{v}_2 = (3, -1)`$.

**(b)** *Write $`\mathbf{u}_0`$ in terms of the eigenvectors.* We need $`c_1(2, 1) + c_2(3, -1) = (0, 100)`$:

```math
\begin{aligned}
2c_1 + 3c_2 &= 0 \\
c_1 - c_2 &= 100
\end{aligned}
```

The second equation gives $`c_1 = c_2 + 100`$. Substituting that into the first gives $`5c_2 + 200 = 0`$. So

```math
c_2 = -40, \qquad c_1 = 60
```

*The formula.*

```math
\mathbf{u}_k = 60\,(1.5)^k\begin{bmatrix} 2 \\ 1 \end{bmatrix} - 40\,(-1)^k\begin{bmatrix} 3 \\ -1 \end{bmatrix}
```

*Check for $`k = 1`$.* The two coefficients are $`60(1.5) = 90`$ and $`-40(-1) = 40`$:

```math
\mathbf{u}_1 = 90\begin{bmatrix} 2 \\ 1 \end{bmatrix} + 40\begin{bmatrix} 3 \\ -1 \end{bmatrix} = \begin{bmatrix} 300 \\ 50 \end{bmatrix}
```

Directly: the $`100`$ adults produce $`300`$ juveniles, and $`50`$ of the adults survive.

*Check for $`k = 2`$.* The two coefficients are $`60(2.25) = 135`$ and $`-40`$:

```math
\mathbf{u}_2 = 135\begin{bmatrix} 2 \\ 1 \end{bmatrix} - 40\begin{bmatrix} 3 \\ -1 \end{bmatrix} = \begin{bmatrix} 150 \\ 175 \end{bmatrix}
```

Directly: the $`50`$ adults produce $`150`$ juveniles, and the new adults are half of the $`300`$ juveniles plus half of the $`50`$ adults, $`150 + 25 = 175`$.

**(c)** *The long run.* The term with $`(1.5)^k`$ grows by half every year. The term with $`(-1)^k`$ only changes sign and stays the same size. So the first term takes over:

```math
\mathbf{u}_k \approx 60\,(1.5)^k\begin{bmatrix} 2 \\ 1 \end{bmatrix} \qquad\text{for large } k
```

*The growth factor* is the larger eigenvalue. In the long run the population is multiplied by $`1.5`$ each year, a growth of $`50\%`$.

*The ratio* of juveniles to adults approaches that of the eigenvector $`(2, 1)`$: two juveniles for every adult.

For instance, after ten years the formula gives about $`6800`$ juveniles and $`3500`$ adults, a ratio of about $`1.94`$.
