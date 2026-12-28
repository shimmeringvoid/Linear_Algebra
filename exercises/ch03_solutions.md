# Chapter 3 Solutions

## Section 3.1: Orthogonality of the Four Fundamental Subspaces

### Exercise 1

**(a)** *The lengths.* The square of the length of a vector is the sum of the squares of its components:

```math
\begin{aligned}
\|\mathbf{u}\|^2 &= 4 + 9 + 36 = 49 \\
\|\mathbf{v}\|^2 &= 9 + 36 + 4 = 49
\end{aligned}
```

Take square roots. Both vectors have length $`7`$:

```math
\|\mathbf{u}\| = 7, \qquad \|\mathbf{v}\| = 7
```

**(b)** *The dot product.* Multiply matching components and add:

```math
\begin{aligned}
\mathbf{u}^T\mathbf{v} &= (2)(3) + (3)(-6) + (6)(2) \\
&= 6 - 18 + 12 \\
&= 0
\end{aligned}
```

The dot product is zero, so the vectors are orthogonal.

**(c)** *Pythagoras.* The sum of the two vectors is

```math
\mathbf{u} + \mathbf{v} = (5, -3, 8)
```

and the square of its length is

```math
\|\mathbf{u} + \mathbf{v}\|^2 = 25 + 9 + 64 = 98
```

The squares of the two lengths add up to the same number:

```math
\|\mathbf{u}\|^2 + \|\mathbf{v}\|^2 = 49 + 49 = 98
```

This had to happen. Expanding the square of a sum gives

```math
\|\mathbf{u} + \mathbf{v}\|^2 = \|\mathbf{u}\|^2 + 2\,\mathbf{u}^T\mathbf{v} + \|\mathbf{v}\|^2
```

and the middle term is zero exactly when the vectors are orthogonal.

**(d)** *The unit vector.* Divide $`\mathbf{u}`$ by its length:

```math
\frac{\mathbf{u}}{\|\mathbf{u}\|} = \frac{1}{7}\begin{bmatrix} 2 \\ 3 \\ 6 \end{bmatrix} = \begin{bmatrix} 2/7 \\ 3/7 \\ 6/7 \end{bmatrix}
```

*Check.* The square of its length is

```math
\frac{4 + 9 + 36}{49} = 1
```

### Exercise 2

**(a)** *Set the dot product to zero.*

```math
\begin{aligned}
\mathbf{x}^T\mathbf{y} &= (c)(c) + (2)(-3) + (1)(2) \\
&= c^2 - 4
\end{aligned}
```

The vectors are orthogonal exactly when this is zero:

```math
c^2 = 4 \qquad\Longrightarrow\qquad c = 2 \ \text{ or } \ c = -2
```

*Check.* With $`c = 2`$ the vectors are $`(2, 2, 1)`$ and $`(2, -3, 2)`$. With $`c = -2`$ they are $`(-2, 2, 1)`$ and $`(-2, -3, 2)`$. In both cases the dot product is

```math
4 - 6 + 2 = 0
```

**(b)** *No.* Two nonzero vectors are parallel when one is a multiple of the other, $`\mathbf{x} = k\,\mathbf{y}`$. Compare the second components, and then the third:

```math
2 = -3k \qquad\text{and}\qquad 1 = 2k
```

The first equation requires $`k = -\tfrac{2}{3}`$, and the second requires $`k = \tfrac{1}{2}`$. No number $`k`$ does both. So the vectors are never parallel, whatever the value of $`c`$.

### Exercise 3

**Turn the question into a null space.** A vector $`\mathbf{x}`$ is in $`V^\perp`$ when it is orthogonal to the two vectors that span $`V`$, because then it is orthogonal to every combination of them. Put those two vectors into the rows of a matrix:

```math
A = \begin{bmatrix} 1 & 1 & 1 & 1 \\ 1 & 2 & 3 & 4 \end{bmatrix}
```

The two conditions together say $`A\mathbf{x} = \mathbf{0}`$. So $`V`$ is the row space of $`A`$, and $`V^\perp`$ is its null space.

**Reduce.** Subtract row 1 from row 2. Then subtract the new row 2 from row 1:

```math
\begin{aligned}
A &\longrightarrow \begin{bmatrix} 1 & 1 & 1 & 1 \\ 0 & 1 & 2 & 3 \end{bmatrix} \\[6pt]
&\longrightarrow \begin{bmatrix} 1 & 0 & -1 & -2 \\ 0 & 1 & 2 & 3 \end{bmatrix}
\end{aligned}
```

**The special solutions.** The free variables are $`x_3`$ and $`x_4`$, and the two rows give

```math
\begin{aligned}
x_1 &= x_3 + 2x_4 \\
x_2 &= -2x_3 - 3x_4
\end{aligned}
```

Setting $`(x_3, x_4)`$ to $`(1, 0)`$ and then to $`(0, 1)`$ gives a basis for $`V^\perp`$:

```math
\begin{bmatrix} 1 \\ -2 \\ 1 \\ 0 \end{bmatrix}, \qquad \begin{bmatrix} 2 \\ -3 \\ 0 \\ 1 \end{bmatrix}
```

**The dimension** of $`V^\perp`$ is $`2`$. The dimensions of $`V`$ and $`V^\perp`$ add up to the dimension of the whole space, $`2 + 2 = 4`$.

*Check.* Each basis vector is orthogonal to $`(1, 1, 1, 1)`$ and to $`(1, 2, 3, 4)`$. The four dot products are

```math
\begin{aligned}
1 - 2 + 1 + 0 &= 0 \\
1 - 4 + 3 + 0 &= 0 \\
2 - 3 + 0 + 1 &= 0 \\
2 - 6 + 0 + 4 &= 0
\end{aligned}
```

### Exercise 4

**Step 1: reduce.** Row 2 is twice row 1, so one row operation finishes the elimination:

```math
A \longrightarrow \begin{bmatrix} 1 & 2 & 3 \\ 0 & 0 & 0 \end{bmatrix}
```

There is one pivot, so the rank is $`r = 1`$.

**Step 2: the two subspaces of $`\mathbb{R}^3`$.**

*The row space* is spanned by the one nonzero row. A basis is $`(1, 2, 3)`$.

*The null space.* The single equation is $`x_1 + 2x_2 + 3x_3 = 0`$, with $`x_2`$ and $`x_3`$ free. The two special solutions are a basis:

```math
\begin{bmatrix} -2 \\ 1 \\ 0 \end{bmatrix}, \qquad \begin{bmatrix} -3 \\ 0 \\ 1 \end{bmatrix}
```

**Step 3: the two subspaces of $`\mathbb{R}^2`$.**

*The column space.* The pivot column of $`A`$ is its first column. A basis is $`(1, 2)`$.

*The left null space* consists of the vectors $`\mathbf{y}`$ with $`A^T\mathbf{y} = \mathbf{0}`$. Each of the three equations in that system is a multiple of

```math
y_1 + 2y_2 = 0
```

so a basis is $`(-2, 1)`$. It records the combination of the rows of $`A`$ that gives zero: row 2 minus twice row 1.

**Step 4: the right angles.** In $`\mathbb{R}^3`$, the basis vector of the row space is orthogonal to both basis vectors of the null space:

```math
\begin{aligned}
(1, 2, 3)\cdot(-2, 1, 0) &= -2 + 2 + 0 = 0 \\
(1, 2, 3)\cdot(-3, 0, 1) &= -3 + 0 + 3 = 0
\end{aligned}
```

In $`\mathbb{R}^2`$, the basis vector of the column space is orthogonal to the basis vector of the left null space:

```math
(1, 2)\cdot(-2, 1) = -2 + 2 = 0
```

**The dimensions fit as well.** In $`\mathbb{R}^3`$ the row space is a line and the null space is the plane perpendicular to it, and $`1 + 2 = 3`$. In $`\mathbb{R}^2`$ the column space and the left null space are perpendicular lines, and $`1 + 1 = 2`$.

### Exercise 5

**(a)** *The null space.* The matrix is already in reduced form, with pivots in columns 1 and 2 and with $`x_3`$ free. The equations $`A\mathbf{x} = \mathbf{0}`$ are

```math
\begin{aligned}
x_1 + x_3 &= 0 \\
x_2 + x_3 &= 0
\end{aligned}
```

Setting $`x_3 = 1`$ gives $`x_1 = -1`$ and $`x_2 = -1`$. A basis for the null space is the single vector

```math
\mathbf{n} = \begin{bmatrix} -1 \\ -1 \\ 1 \end{bmatrix}
```

**(b)** *The null space part* is a multiple of $`\mathbf{n}`$, say $`\mathbf{x}_n = k\,\mathbf{n}`$. What is left over, $`\mathbf{x} - k\,\mathbf{n}`$, has to lie in the row space, and the row space is the orthogonal complement of the null space. So the leftover must be orthogonal to $`\mathbf{n}`$:

```math
\mathbf{n}^T(\mathbf{x} - k\,\mathbf{n}) = 0
```

The two dot products that appear are

```math
\begin{aligned}
\mathbf{n}^T\mathbf{x} &= -3 - 3 + 0 = -6 \\
\mathbf{n}^T\mathbf{n} &= 1 + 1 + 1 = 3
\end{aligned}
```

so the condition reads

```math
-6 - 3k = 0 \qquad\Longrightarrow\qquad k = -2
```

Therefore

```math
\mathbf{x}_n = -2\begin{bmatrix} -1 \\ -1 \\ 1 \end{bmatrix} = \begin{bmatrix} 2 \\ 2 \\ -2 \end{bmatrix}
```

*The row space part* is what remains:

```math
\mathbf{x}_r = \begin{bmatrix} 3 \\ 3 \\ 0 \end{bmatrix} - \begin{bmatrix} 2 \\ 2 \\ -2 \end{bmatrix} = \begin{bmatrix} 1 \\ 1 \\ 2 \end{bmatrix}
```

It really is in the row space, because it is the sum of the two rows of $`A`$:

```math
(1, 0, 1) + (0, 1, 1) = (1, 1, 2)
```

**(c)** *Orthogonality.*

```math
\mathbf{x}_r^T\mathbf{x}_n = 2 + 2 - 4 = 0
```

*The two products.*

```math
\begin{aligned}
A\mathbf{x} &= \begin{bmatrix} 3 + 0 + 0 \\ 0 + 3 + 0 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \end{bmatrix} \\[6pt]
A\mathbf{x}_r &= \begin{bmatrix} 1 + 0 + 2 \\ 0 + 1 + 2 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \end{bmatrix}
\end{aligned}
```

They agree because $`A\mathbf{x}_n = \mathbf{0}`$. The matrix does not see the null space part of a vector at all.

### Exercise 6

**(a)** *True.* Take any combination $`c\,\mathbf{v} + d\,\mathbf{w}`$. The dot product can be taken term by term, so

```math
\begin{aligned}
\mathbf{u}^T(c\,\mathbf{v} + d\,\mathbf{w}) &= c\,\mathbf{u}^T\mathbf{v} + d\,\mathbf{u}^T\mathbf{w} \\
&= 0 + 0 = 0
\end{aligned}
```

This is why it is enough to test a basis. A vector that is orthogonal to a set of vectors spanning a subspace is orthogonal to the whole subspace.

**(b)** *False.* For two subspaces to be orthogonal, every vector of one must be orthogonal to every vector of the other. The vector $`(0, 1, 0)`$ lies in both planes, and it is not orthogonal to itself:

```math
(0, 1, 0)\cdot(0, 1, 0) = 1 \neq 0
```

Two planes through the origin in $`\mathbb{R}^3`$ always share a line, so they can never be orthogonal subspaces. Two walls of a room meet at a right angle, but they are not orthogonal in this sense.

**(c)** *True.* Let $`\mathbf{x}`$ be a solution, so that $`\mathbf{b} = A\mathbf{x}`$. Then

```math
\begin{aligned}
\mathbf{y}^T\mathbf{b} &= \mathbf{y}^TA\mathbf{x} = (A^T\mathbf{y})^T\mathbf{x} \\
&= \mathbf{0}^T\mathbf{x} = 0
\end{aligned}
```

In words: $`\mathbf{b}`$ is in the column space, $`\mathbf{y}`$ is in the left null space, and those two subspaces are orthogonal.

**(d)** *False.* The null space is orthogonal to the *rows* of $`A`$, not to its columns. The equation $`A\mathbf{x} = \mathbf{0}`$ says that each row has dot product zero with $`\mathbf{x}`$. For a counterexample take

```math
A = \begin{bmatrix} 1 & -1 \\ 1 & -1 \end{bmatrix}
```

The vector $`\mathbf{x} = (1, 1)`$ is in the null space, since $`1 - 1 = 0`$ in both rows. But the first column of $`A`$ is $`(1, 1)`$, and

```math
(1, 1)\cdot(1, 1) = 2 \neq 0
```

The statement does hold when $`A`$ is symmetric, because then the columns are the rows.

## Section 3.2: Orthogonal Projections & Least Squares

### Exercise 7

**Step 1: the number $`\hat{x}`$.** The projection is the multiple $`\hat{x}\,\mathbf{a}`$ of $`\mathbf{a}`$ that leaves an error perpendicular to $`\mathbf{a}`$. That happens when

```math
\hat{x} = \frac{\mathbf{a}^T\mathbf{b}}{\mathbf{a}^T\mathbf{a}}
```

The two dot products are

```math
\begin{aligned}
\mathbf{a}^T\mathbf{b} &= 2 + 3 + 4 = 9 \\
\mathbf{a}^T\mathbf{a} &= 1 + 1 + 1 = 3
\end{aligned}
```

so

```math
\hat{x} = \frac{9}{3} = 3
```

**Step 2: the projection and the error.** The projection is $`3`$ times $`\mathbf{a}`$:

```math
\mathbf{p} = 3\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \\ 3 \end{bmatrix}
```

The error is what is left of $`\mathbf{b}`$:

```math
\mathbf{e} = \begin{bmatrix} 2 \\ 3 \\ 4 \end{bmatrix} - \begin{bmatrix} 3 \\ 3 \\ 3 \end{bmatrix} = \begin{bmatrix} -1 \\ 0 \\ 1 \end{bmatrix}
```

**Step 3: the right angle.**

```math
\mathbf{a}^T\mathbf{e} = -1 + 0 + 1 = 0
```

So $`\mathbf{e}`$ is perpendicular to $`\mathbf{a}`$.

**Step 4: the projection matrix.** The product $`\mathbf{a}\mathbf{a}^T`$ is a column times a row. Here it is the $`3 \times 3`$ matrix whose entries are all $`1`$. Dividing by $`\mathbf{a}^T\mathbf{a} = 3`$,

```math
P = \frac{\mathbf{a}\mathbf{a}^T}{\mathbf{a}^T\mathbf{a}} = \frac{1}{3}\begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix}
```

*Check.* Each entry of $`P\mathbf{b}`$ is one third of the sum of the entries of $`\mathbf{b}`$, which is $`9`$:

```math
P\mathbf{b} = \frac{1}{3}\begin{bmatrix} 9 \\ 9 \\ 9 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \\ 3 \end{bmatrix}
```

That is $`\mathbf{p}`$ again.

**What it means.** Projecting onto the line through $`(1, 1, 1)`$ replaces every component of $`\mathbf{b}`$ by the average of the components. And the right triangle with the sides $`\mathbf{p}`$, $`\mathbf{e}`$ and $`\mathbf{b}`$ obeys Pythagoras:

```math
\|\mathbf{p}\|^2 + \|\mathbf{e}\|^2 = 27 + 2 = 29 = \|\mathbf{b}\|^2
```

### Exercise 8

**(a)** *Two things to check.* A matrix is a projection matrix when it equals its own square and its own transpose. Test $`I - P`$, using $`P^2 = P`$ and $`P^T = P`$.

*The square.*

```math
\begin{aligned}
(I - P)^2 &= I - 2P + P^2 \\
&= I - 2P + P \\
&= I - P
\end{aligned}
```

*The transpose.*

```math
(I - P)^T = I^T - P^T = I - P
```

Both conditions hold, so $`I - P`$ is a projection matrix.

**(b)** *Onto the orthogonal complement $`V^\perp`$.* For any vector $`\mathbf{b}`$,

```math
(I - P)\mathbf{b} = \mathbf{b} - P\mathbf{b} = \mathbf{b} - \mathbf{p} = \mathbf{e}
```

This is the error of the projection onto $`V`$, and the error is perpendicular to $`V`$. So $`I - P`$ sends every vector into $`V^\perp`$. And a vector that is already in $`V^\perp`$ has the projection $`P\mathbf{b} = \mathbf{0}`$, so $`I - P`$ leaves it alone. That is exactly what projecting onto $`V^\perp`$ means.

Together the two projections split every vector into its two perpendicular parts:

```math
\mathbf{b} = P\mathbf{b} + (I - P)\mathbf{b} = \mathbf{p} + \mathbf{e}
```

**(c)** *The example.* The matrix $`P`$ of Exercise 7 projects onto the line through $`(1, 1, 1)`$. Subtract it from the identity:

```math
I - P = \frac{1}{3}\begin{bmatrix} 2 & -1 & -1 \\ -1 & 2 & -1 \\ -1 & -1 & 2 \end{bmatrix}
```

Apply it to $`\mathbf{b} = (2, 3, 4)`$:

```math
\begin{aligned}
(I - P)\mathbf{b} &= \frac{1}{3}\begin{bmatrix} 4 - 3 - 4 \\ -2 + 6 - 4 \\ -2 - 3 + 8 \end{bmatrix} \\[6pt]
&= \frac{1}{3}\begin{bmatrix} -3 \\ 0 \\ 3 \end{bmatrix} = \begin{bmatrix} -1 \\ 0 \\ 1 \end{bmatrix}
\end{aligned}
```

That is the error $`\mathbf{e}`$ found in Exercise 7. It lies in the plane $`x + y + z = 0`$, which is the orthogonal complement of the line: $`-1 + 0 + 1 = 0`$.

### Exercise 9

**Step 1: the normal equations.** Compute $`A^TA`$ and $`A^T\mathbf{b}`$. Every entry is a dot product of the columns $`(1, 1, 1)`$ and $`(0, 1, 2)`$ with each other or with $`\mathbf{b}`$.

```math
A^TA = \begin{bmatrix} 3 & 3 \\ 3 & 5 \end{bmatrix}, \qquad A^T\mathbf{b} = \begin{bmatrix} 6 \\ 0 \end{bmatrix}
```

So $`A^TA\hat{\mathbf{x}} = A^T\mathbf{b}`$ is the system

```math
\begin{aligned}
3\hat{x}_1 + 3\hat{x}_2 &= 6 \\
3\hat{x}_1 + 5\hat{x}_2 &= 0
\end{aligned}
```

**Step 2: solve.** Subtract the first equation from the second:

```math
2\hat{x}_2 = -6 \qquad\Longrightarrow\qquad \hat{x}_2 = -3
```

Then the first equation reads $`3\hat{x}_1 - 9 = 6`$, so

```math
\hat{x}_1 = 5
```

**Step 3: the projection and the error.** The projection is the combination of the columns with these coefficients:

```math
\mathbf{p} = 5\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} - 3\begin{bmatrix} 0 \\ 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 5 \\ 2 \\ -1 \end{bmatrix}
```

The error is what is left of $`\mathbf{b}`$:

```math
\mathbf{e} = \begin{bmatrix} 6 \\ 0 \\ 0 \end{bmatrix} - \begin{bmatrix} 5 \\ 2 \\ -1 \end{bmatrix} = \begin{bmatrix} 1 \\ -2 \\ 1 \end{bmatrix}
```

**Step 4: the right angles.**

```math
\begin{aligned}
(1, 1, 1)\cdot(1, -2, 1) &= 1 - 2 + 1 = 0 \\
(0, 1, 2)\cdot(1, -2, 1) &= 0 - 2 + 2 = 0
\end{aligned}
```

The error is orthogonal to both columns, so it is orthogonal to the whole column space.

**The same problem in other words.** This is the problem of fitting a line $`C + Dt`$ to the three points $`(0, 6)`$, $`(1, 0)`$ and $`(2, 0)`$. The best line is $`5 - 3t`$. At $`t = 0, 1, 2`$ it has the heights $`5`$, $`2`$, $`-1`$, and it misses the three points by $`1`$, $`-2`$, $`1`$.

### Exercise 10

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

### Exercise 11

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

### Exercise 12

**(a)** *The system.* The four equations $`C = 10.2`$, $`C = 9.9`$, $`C = 10.1`$, $`C = 9.8`$ have one unknown, so the matrix $`A`$ has a single column, of ones:

```math
\begin{bmatrix} 1 \\ 1 \\ 1 \\ 1 \end{bmatrix}\begin{bmatrix} C \end{bmatrix} = \begin{bmatrix} 10.2 \\ 9.9 \\ 10.1 \\ 9.8 \end{bmatrix}
```

No single number equals four different measurements, so there is no exact solution.

*The normal equation.* With one column, $`A^TA`$ and $`A^T\mathbf{b}`$ are numbers:

```math
\begin{aligned}
A^TA &= 1 + 1 + 1 + 1 = 4 \\
A^T\mathbf{b} &= 10.2 + 9.9 + 10.1 + 9.8 = 40
\end{aligned}
```

So the normal equation is $`4\,\hat{C} = 40`$, and

```math
\hat{C} = 10
```

The best estimate of the length is $`10`$ centimeters, the average of the four measurements.

*Check.* The errors are

```math
\mathbf{e} = (0.2,\ -0.1,\ 0.1,\ -0.2)
```

They add up to zero, which says that $`\mathbf{e}`$ is orthogonal to the column of ones.

**(b)** *The same computation with $`m`$ measurements.* Now $`A`$ is a column of $`m`$ ones, and

```math
\begin{aligned}
A^TA &= m \\
A^T\mathbf{b} &= b_1 + b_2 + \dots + b_m
\end{aligned}
```

The normal equation $`m\,\hat{C} = b_1 + \dots + b_m`$ gives

```math
\hat{C} = \frac{b_1 + b_2 + \dots + b_m}{m}
```

which is the average.

So the familiar average is a least-squares answer. Of all numbers $`C`$, it is the one that makes the sum of the squares of the misses, $`(b_1 - C)^2 + \dots + (b_m - C)^2`$, as small as possible.

### Exercise 13

**Step 1: the equations.** The model asks for one number $`c`$ that satisfies three equations, one for each measurement:

```math
\begin{aligned}
1\,c &= 2.1 \\
2\,c &= 3.8 \\
3\,c &= 6.1
\end{aligned}
```

This is $`\mathbf{a}\,c = \mathbf{y}`$, with the forces $`\mathbf{a} = (1, 2, 3)`$ and the measured extensions $`\mathbf{y} = (2.1, 3.8, 6.1)`$. The three equations ask for $`c = 2.1`$, for $`c = 1.9`$ and for $`c \approx 2.03`$, so there is no exact solution.

**Step 2: least squares.** With a single column, the normal equation is the formula for projecting onto a line:

```math
\hat{c} = \frac{\mathbf{a}^T\mathbf{y}}{\mathbf{a}^T\mathbf{a}}
```

The two dot products are

```math
\begin{aligned}
\mathbf{a}^T\mathbf{y} &= 2.1 + 7.6 + 18.3 = 28 \\
\mathbf{a}^T\mathbf{a} &= 1 + 4 + 9 = 14
\end{aligned}
```

so

```math
\hat{c} = \frac{28}{14} = 2
```

The spring stretches $`2`$ centimeters for each newton.

**Step 3: the predictions and the misses.** The fitted model predicts the extensions $`\hat{c}\,\mathbf{a}`$:

```math
\mathbf{p} = 2\,(1, 2, 3) = (2, 4, 6)
```

The measurements miss these predictions by

```math
\mathbf{e} = \mathbf{y} - \mathbf{p} = (0.1,\ -0.2,\ 0.1)
```

centimeters.

*Check.* The error is orthogonal to $`\mathbf{a}`$:

```math
\begin{aligned}
\mathbf{a}^T\mathbf{e} &= (1)(0.1) + (2)(-0.2) + (3)(0.1) \\
&= 0.1 - 0.4 + 0.3 = 0
\end{aligned}
```

**A remark.** The answer is not the plain average of the three ratios $`y/F`$, which are $`2.1`$, $`1.9`$ and about $`2.03`$; their average is about $`2.01`$. Least squares gives more weight to the measurements made with the larger forces.

### Exercise 14

**(a)** *The wrong step* is the second equality, which replaces $`(A^TA)^{-1}`$ by $`A^{-1}(A^T)^{-1}`$.

The rule $`(BC)^{-1} = C^{-1}B^{-1}`$ holds only when $`B`$ and $`C`$ are each square and invertible. In a projection problem $`A`$ is usually rectangular, with more rows than columns, and a rectangular matrix has no inverse. The product $`A^TA`$ is square, and it is invertible when the columns of $`A`$ are independent. But its two factors are not invertible, so its inverse cannot be split.

**(b)** *A small example.* Let $`A`$ have the single column $`(1, 1)`$. Then $`A^TA`$ is the number $`1 + 1 = 2`$, and

```math
\begin{aligned}
P &= A(A^TA)^{-1}A^T \\[4pt]
&= \frac{1}{2}\begin{bmatrix} 1 \\ 1 \end{bmatrix}\begin{bmatrix} 1 & 1 \end{bmatrix} = \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}
\end{aligned}
```

This is not the identity. For instance, it moves the vector $`(1, 0)`$:

```math
P\begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 1/2 \\ 1/2 \end{bmatrix}
```

The result is the point of the line through $`(1, 1)`$ that is closest to $`(1, 0)`$.

**(c)** *When $`A`$ is square and invertible.* Then $`A^{-1}`$ and $`(A^T)^{-1}`$ do exist, every step of the student's computation is correct, and $`P = I`$.

This makes sense. The columns of an invertible $`n \times n`$ matrix span all of $`\mathbb{R}^n`$, so every vector is already in the column space, and projecting onto the whole space changes nothing.

## Section 3.3: Gram-Schmidt & $`A = QR`$ Factorization

### Exercise 15

**(a)** *The dot products of the columns.* Leave the factor $`\tfrac{1}{3}`$ aside for a moment, and work with the columns $`(1, 2, 2)`$, $`(2, 1, -2)`$ and $`(2, -2, 1)`$ of the matrix of whole numbers.

Different columns are orthogonal:

```math
\begin{aligned}
(1, 2, 2)\cdot(2, 1, -2) &= 2 + 2 - 4 = 0 \\
(1, 2, 2)\cdot(2, -2, 1) &= 2 - 4 + 2 = 0 \\
(2, 1, -2)\cdot(2, -2, 1) &= 4 - 2 - 2 = 0
\end{aligned}
```

Each column has length $`3`$, because the squares of its entries add up to $`9`$:

```math
\begin{aligned}
1 + 4 + 4 &= 9 \\
4 + 1 + 4 &= 9 \\
4 + 4 + 1 &= 9
\end{aligned}
```

So after the division by $`3`$, the columns of $`Q`$ are perpendicular unit vectors. They are orthonormal, which says $`Q^TQ = I`$, and since $`Q`$ is square it is an orthogonal matrix.

**(b)** *Use the transpose.* For an orthogonal matrix, $`Q^{-1} = Q^T`$. Multiply $`Q\mathbf{x} = \mathbf{b}`$ on the left by $`Q^T`$:

```math
\mathbf{x} = Q^T\mathbf{b}
```

This particular matrix is symmetric, so $`Q^T = Q`$. Multiplying it by $`\mathbf{b} = (9, 0, 0)`$ picks out $`9`$ times its first column:

```math
\mathbf{x} = 9 \cdot \frac{1}{3}\begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix} = \begin{bmatrix} 3 \\ 6 \\ 6 \end{bmatrix}
```

*Check.*

```math
\begin{aligned}
Q\mathbf{x} &= \frac{1}{3}\begin{bmatrix} 3 + 12 + 12 \\ 6 + 6 - 12 \\ 6 - 12 + 6 \end{bmatrix} \\[6pt]
&= \frac{1}{3}\begin{bmatrix} 27 \\ 0 \\ 0 \end{bmatrix} = \begin{bmatrix} 9 \\ 0 \\ 0 \end{bmatrix}
\end{aligned}
```

**(c)** *The lengths.*

```math
\begin{aligned}
\|\mathbf{x}\|^2 &= 9 + 36 + 36 = 81 \\
\|\mathbf{b}\|^2 &= 81 + 0 + 0 = 81
\end{aligned}
```

Both vectors have length $`9`$. An orthogonal matrix never changes the length of a vector.

### Exercise 16

**Step 1: the first direction.** The first vector only needs to be scaled to length $`1`$. Its length is

```math
\|\mathbf{a}_1\| = \sqrt{9 + 16} = 5
```

so

```math
\mathbf{q}_1 = \frac{1}{5}\begin{bmatrix} 3 \\ 4 \end{bmatrix}
```

**Step 2: remove that direction from $`\mathbf{a}_2`$.** The component of $`\mathbf{a}_2`$ along $`\mathbf{q}_1`$ is

```math
\mathbf{q}_1^T\mathbf{a}_2 = \frac{1}{5}(15 + 0) = 3
```

Subtract $`3\,\mathbf{q}_1`$ from $`\mathbf{a}_2`$:

```math
\mathbf{w}_2 = \begin{bmatrix} 5 \\ 0 \end{bmatrix} - \frac{3}{5}\begin{bmatrix} 3 \\ 4 \end{bmatrix} = \frac{1}{5}\begin{bmatrix} 16 \\ -12 \end{bmatrix}
```

**Step 3: scale to length $`1`$.** The length of $`\mathbf{w}_2`$ is

```math
\|\mathbf{w}_2\| = \frac{1}{5}\sqrt{256 + 144} = \frac{20}{5} = 4
```

so

```math
\mathbf{q}_2 = \frac{\mathbf{w}_2}{4} = \frac{1}{5}\begin{bmatrix} 4 \\ -3 \end{bmatrix}
```

*Check.* The two results are perpendicular, since $`(3)(4) + (4)(-3) = 0`$.

**Step 4: the factorization.** The matrix $`Q`$ has the columns $`\mathbf{q}_1`$ and $`\mathbf{q}_2`$. The entries of $`R`$ are the numbers found along the way:

```math
\begin{aligned}
r_{11} &= \|\mathbf{a}_1\| = 5 \\
r_{12} &= \mathbf{q}_1^T\mathbf{a}_2 = 3 \\
r_{22} &= \|\mathbf{w}_2\| = 4
\end{aligned}
```

So $`A = QR`$ with

```math
Q = \frac{1}{5}\begin{bmatrix} 3 & 4 \\ 4 & -3 \end{bmatrix}, \qquad R = \begin{bmatrix} 5 & 3 \\ 0 & 4 \end{bmatrix}
```

*Check.* Multiply $`Q`$ by $`R`$ one column at a time. The first column of $`QR`$ is $`5\,\mathbf{q}_1`$, and the second is $`3\,\mathbf{q}_1 + 4\,\mathbf{q}_2`$:

```math
\begin{aligned}
5\,\mathbf{q}_1 &= \begin{bmatrix} 3 \\ 4 \end{bmatrix} \\[6pt]
3\,\mathbf{q}_1 + 4\,\mathbf{q}_2 &= \frac{1}{5}\begin{bmatrix} 9 + 16 \\ 12 - 12 \end{bmatrix} = \begin{bmatrix} 5 \\ 0 \end{bmatrix}
\end{aligned}
```

These are $`\mathbf{a}_1`$ and $`\mathbf{a}_2`$.

### Exercise 17

Call the columns $`\mathbf{a}_1 = (2, 2, 1)`$, $`\mathbf{a}_2 = (0, 3, 3)`$ and $`\mathbf{a}_3 = (3, 3, 6)`$.

**Step 1: the first direction.** The length of $`\mathbf{a}_1`$ is $`\sqrt{4 + 4 + 1} = 3`$, so

```math
\mathbf{q}_1 = \frac{1}{3}\begin{bmatrix} 2 \\ 2 \\ 1 \end{bmatrix}
```

**Step 2: the second direction.** The component of $`\mathbf{a}_2`$ along $`\mathbf{q}_1`$ is

```math
\mathbf{q}_1^T\mathbf{a}_2 = \tfrac{1}{3}(0 + 6 + 3) = 3
```

Remove it:

```math
\begin{aligned}
\mathbf{w}_2 &= \mathbf{a}_2 - 3\,\mathbf{q}_1 \\[4pt]
&= \begin{bmatrix} 0 \\ 3 \\ 3 \end{bmatrix} - \begin{bmatrix} 2 \\ 2 \\ 1 \end{bmatrix} = \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix}
\end{aligned}
```

The length of $`\mathbf{w}_2`$ is $`\sqrt{4 + 1 + 4} = 3`$, so

```math
\mathbf{q}_2 = \frac{1}{3}\begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix}
```

**Step 3: the third direction.** The components of $`\mathbf{a}_3`$ along the two directions already found are

```math
\begin{aligned}
\mathbf{q}_1^T\mathbf{a}_3 &= \tfrac{1}{3}(6 + 6 + 6) = 6 \\
\mathbf{q}_2^T\mathbf{a}_3 &= \tfrac{1}{3}(-6 + 3 + 12) = 3
\end{aligned}
```

Remove both:

```math
\begin{aligned}
\mathbf{w}_3 &= \mathbf{a}_3 - 6\,\mathbf{q}_1 - 3\,\mathbf{q}_2 \\[4pt]
&= \begin{bmatrix} 3 \\ 3 \\ 6 \end{bmatrix} - \begin{bmatrix} 4 \\ 4 \\ 2 \end{bmatrix} - \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 1 \\ -2 \\ 2 \end{bmatrix}
\end{aligned}
```

The length of $`\mathbf{w}_3`$ is $`\sqrt{1 + 4 + 4} = 3`$, so

```math
\mathbf{q}_3 = \frac{1}{3}\begin{bmatrix} 1 \\ -2 \\ 2 \end{bmatrix}
```

**Step 4: the factorization.** The three $`\mathbf{q}`$'s are the columns of $`Q`$. The numbers computed along the way fill $`R`$: the lengths $`3`$, $`3`$, $`3`$ go on the diagonal, and the components $`3`$, $`6`$, $`3`$ go above it.

```math
\begin{gathered}
Q = \frac{1}{3}\begin{bmatrix} 2 & -2 & 1 \\ 2 & 1 & -2 \\ 1 & 2 & 2 \end{bmatrix} \\[8pt]
R = \begin{bmatrix} 3 & 3 & 6 \\ 0 & 3 & 3 \\ 0 & 0 & 3 \end{bmatrix}
\end{gathered}
```

*Check.* Each column of $`QR`$ is a combination of the $`\mathbf{q}`$'s, with the coefficients standing in the matching column of $`R`$. The first column is $`3\,\mathbf{q}_1 = (2, 2, 1)`$, which is $`\mathbf{a}_1`$. The second is $`3\,\mathbf{q}_1 + 3\,\mathbf{q}_2`$:

```math
\begin{bmatrix} 2 \\ 2 \\ 1 \end{bmatrix} + \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 0 \\ 3 \\ 3 \end{bmatrix}
```

The third is $`6\,\mathbf{q}_1 + 3\,\mathbf{q}_2 + 3\,\mathbf{q}_3`$:

```math
\begin{bmatrix} 4 \\ 4 \\ 2 \end{bmatrix} + \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix} + \begin{bmatrix} 1 \\ -2 \\ 2 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \\ 6 \end{bmatrix}
```

These are $`\mathbf{a}_2`$ and $`\mathbf{a}_3`$.

### Exercise 18

**(a)** *The right-hand side $`Q^T\mathbf{b}`$.* Its entries are the dot products of the columns of $`Q`$ with $`\mathbf{b} = (9, 0, 0)`$:

```math
\begin{aligned}
\mathbf{q}_1^T\mathbf{b} &= \tfrac{1}{3}(18 + 0 + 0) = 6 \\
\mathbf{q}_2^T\mathbf{b} &= \tfrac{1}{3}(-18 + 0 + 0) = -6
\end{aligned}
```

*The triangular system* $`R\hat{\mathbf{x}} = Q^T\mathbf{b}`$ is

```math
\begin{aligned}
3\hat{x}_1 + 3\hat{x}_2 &= 6 \\
3\hat{x}_2 &= -6
\end{aligned}
```

Solve it from the bottom up. The second equation gives $`\hat{x}_2 = -2`$. Then the first reads $`3\hat{x}_1 - 6 = 6`$, so $`\hat{x}_1 = 4`$:

```math
\hat{\mathbf{x}} = \begin{bmatrix} 4 \\ -2 \end{bmatrix}
```

**(b)** *The projection* is the combination of the columns of $`A`$ with these coefficients:

```math
\mathbf{p} = 4\begin{bmatrix} 2 \\ 2 \\ 1 \end{bmatrix} - 2\begin{bmatrix} 0 \\ 3 \\ 3 \end{bmatrix} = \begin{bmatrix} 8 \\ 2 \\ -2 \end{bmatrix}
```

*The error* is what is left of $`\mathbf{b}`$:

```math
\mathbf{e} = \begin{bmatrix} 9 \\ 0 \\ 0 \end{bmatrix} - \begin{bmatrix} 8 \\ 2 \\ -2 \end{bmatrix} = \begin{bmatrix} 1 \\ -2 \\ 2 \end{bmatrix}
```

*Check.* The error is orthogonal to both columns of $`A`$:

```math
\begin{aligned}
(2, 2, 1)\cdot(1, -2, 2) &= 2 - 4 + 2 = 0 \\
(0, 3, 3)\cdot(1, -2, 2) &= 0 - 6 + 6 = 0
\end{aligned}
```

**(c)** *The normal equations.* The entries of $`A^TA`$ and $`A^T\mathbf{b}`$ are the dot products of the columns $`(2, 2, 1)`$ and $`(0, 3, 3)`$ with each other and with $`\mathbf{b}`$:

```math
A^TA = \begin{bmatrix} 9 & 9 \\ 9 & 18 \end{bmatrix}, \qquad A^T\mathbf{b} = \begin{bmatrix} 18 \\ 0 \end{bmatrix}
```

So the normal equations are

```math
\begin{aligned}
9\hat{x}_1 + 9\hat{x}_2 &= 18 \\
9\hat{x}_1 + 18\hat{x}_2 &= 0
\end{aligned}
```

Subtract the first equation from the second:

```math
9\hat{x}_2 = -18 \qquad\Longrightarrow\qquad \hat{x}_2 = -2
```

Then the first equation reads $`9\hat{x}_1 - 18 = 18`$, so $`\hat{x}_1 = 4`$. The answer is the same.

**Why $`QR`$ is the better route.** The two systems are related by $`A^TA = R^TR`$. Forming $`A^TA`$ multiplies the numbers of the problem together, and elimination then has to undo that work. With $`A = QR`$ the system is triangular from the start, and it needs only back substitution.

### Exercise 19

Each proof uses the one fact $`Q^TQ = I`$, together with the rule $`(AB)^T = B^TA^T`$ for the transpose of a product.

**(a)** *Lengths.* The square of the length of $`Q\mathbf{x}`$ is the dot product of $`Q\mathbf{x}`$ with itself:

```math
\begin{aligned}
\|Q\mathbf{x}\|^2 &= (Q\mathbf{x})^T(Q\mathbf{x}) \\
&= \mathbf{x}^TQ^TQ\,\mathbf{x} \\
&= \mathbf{x}^TI\,\mathbf{x} \\
&= \mathbf{x}^T\mathbf{x} = \|\mathbf{x}\|^2
\end{aligned}
```

A length is never negative, so taking square roots gives $`\|Q\mathbf{x}\| = \|\mathbf{x}\|`$.

**(b)** *Dot products.* This is the same computation with two different vectors:

```math
\begin{aligned}
(Q\mathbf{x})^T(Q\mathbf{y}) &= \mathbf{x}^TQ^TQ\,\mathbf{y} \\
&= \mathbf{x}^TI\,\mathbf{y} \\
&= \mathbf{x}^T\mathbf{y}
\end{aligned}
```

In particular, if $`\mathbf{x}^T\mathbf{y} = 0`$ then $`(Q\mathbf{x})^T(Q\mathbf{y}) = 0`$, so perpendicular vectors stay perpendicular. Part (a) is the special case $`\mathbf{y} = \mathbf{x}`$.

**(c)** *Products.* The product $`Q_1Q_2`$ is square, so it is enough to show that its transpose times itself is the identity:

```math
\begin{aligned}
(Q_1Q_2)^T(Q_1Q_2) &= Q_2^TQ_1^TQ_1Q_2 \\
&= Q_2^T\,I\,Q_2 \\
&= Q_2^TQ_2 = I
\end{aligned}
```

So $`Q_1Q_2`$ is orthogonal.

Geometrically this is clear: if neither step changes lengths, then doing one after the other does not change lengths either. A rotation followed by a reflection, for example, is again an orthogonal matrix.

### Exercise 20

Throughout, $`\mathbf{u}^T\mathbf{u} = 1`$, because $`\mathbf{u}`$ is a unit vector. Keep the two kinds of product apart: $`\mathbf{u}^T\mathbf{u}`$ is a number, and $`\mathbf{u}\mathbf{u}^T`$ is an $`n \times n`$ matrix.

**(a)** *Symmetric.* The transpose of $`\mathbf{u}\mathbf{u}^T`$ is $`(\mathbf{u}^T)^T\mathbf{u}^T = \mathbf{u}\mathbf{u}^T`$, so

```math
H^T = I - 2(\mathbf{u}\mathbf{u}^T)^T = I - 2\mathbf{u}\mathbf{u}^T = H
```

*Orthogonal.* Since $`H^T = H`$, the product $`H^TH`$ is $`H^2`$. Multiply out:

```math
\begin{aligned}
H^2 &= (I - 2\mathbf{u}\mathbf{u}^T)(I - 2\mathbf{u}\mathbf{u}^T) \\
&= I - 4\mathbf{u}\mathbf{u}^T + 4\mathbf{u}(\mathbf{u}^T\mathbf{u})\mathbf{u}^T \\
&= I - 4\mathbf{u}\mathbf{u}^T + 4\mathbf{u}\mathbf{u}^T \\
&= I
\end{aligned}
```

The third line used $`\mathbf{u}^T\mathbf{u} = 1`$. So $`H^TH = H^2 = I`$. The matrix $`H`$ is orthogonal, and it is its own inverse.

**(b)** *What $`H`$ does to $`\mathbf{u}`$.*

```math
\begin{aligned}
H\mathbf{u} &= \mathbf{u} - 2\mathbf{u}(\mathbf{u}^T\mathbf{u}) \\
&= \mathbf{u} - 2\mathbf{u} = -\mathbf{u}
\end{aligned}
```

*What $`H`$ does to a vector orthogonal to $`\mathbf{u}`$.* If $`\mathbf{u}^T\mathbf{v} = 0`$, then

```math
H\mathbf{v} = \mathbf{v} - 2\mathbf{u}(\mathbf{u}^T\mathbf{v}) = \mathbf{v}
```

*In words.* The matrix $`H`$ reverses the direction of $`\mathbf{u}`$ and leaves everything perpendicular to $`\mathbf{u}`$ fixed. That is a reflection. The mirror is the set of vectors perpendicular to $`\mathbf{u}`$, a line in the plane or a plane in space, and every vector is sent to its mirror image. Reflecting twice returns every vector to where it started, which is the statement $`H^2 = I`$.

**(c)** *The matrix.* With $`\mathbf{u} = (\tfrac{3}{5}, \tfrac{4}{5})`$, the matrix $`\mathbf{u}\mathbf{u}^T`$ has the entries $`u_iu_j`$:

```math
\mathbf{u}\mathbf{u}^T = \frac{1}{25}\begin{bmatrix} 9 & 12 \\ 12 & 16 \end{bmatrix}
```

Then

```math
\begin{aligned}
H &= I - \frac{2}{25}\begin{bmatrix} 9 & 12 \\ 12 & 16 \end{bmatrix} \\[6pt]
&= \frac{1}{25}\begin{bmatrix} 25 - 18 & -24 \\ -24 & 25 - 32 \end{bmatrix} \\[6pt]
&= \frac{1}{25}\begin{bmatrix} 7 & -24 \\ -24 & -7 \end{bmatrix}
\end{aligned}
```

*Check on $`(3, 4)`$,* which is $`5\mathbf{u}`$ and so should be reversed:

```math
\begin{aligned}
H\begin{bmatrix} 3 \\ 4 \end{bmatrix} &= \frac{1}{25}\begin{bmatrix} 21 - 96 \\ -72 - 28 \end{bmatrix} \\[6pt]
&= \frac{1}{25}\begin{bmatrix} -75 \\ -100 \end{bmatrix} = \begin{bmatrix} -3 \\ -4 \end{bmatrix}
\end{aligned}
```

*Check on $`(4, -3)`$,* which is perpendicular to $`\mathbf{u}`$ and so should stay where it is:

```math
\begin{aligned}
H\begin{bmatrix} 4 \\ -3 \end{bmatrix} &= \frac{1}{25}\begin{bmatrix} 28 + 72 \\ -96 + 21 \end{bmatrix} \\[6pt]
&= \frac{1}{25}\begin{bmatrix} 100 \\ -75 \end{bmatrix} = \begin{bmatrix} 4 \\ -3 \end{bmatrix}
\end{aligned}
```

The mirror of this reflection is the line through $`(4, -3)`$.
