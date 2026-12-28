# Chapter 4 Solutions

## Section 4.1: Determinants & Volume Scaling

### Exercise 1

**The determinant.** For a $`2 \times 2`$ matrix, multiply the diagonal entries and subtract the product of the other two:

```math
\det\begin{bmatrix} a & b \\ c & d \end{bmatrix} = ad - bc
```

Here

```math
\det(A) = (3)(2) - (1)(1) = 6 - 1 = 5
```

**The scaling of areas.** A linear transformation of the plane multiplies every area by the absolute value of its determinant:

```math
\vert \det(A) \vert = 5
```

So $`T`$ scales areas by a factor of $`5`$.

**A picture of it.** The unit square, of area $`1`$, has sides $`\mathbf{e}_1`$ and $`\mathbf{e}_2`$. The transformation sends them to the columns of $`A`$:

```math
T(\mathbf{e}_1) = \begin{bmatrix} 3 \\ 1 \end{bmatrix}
\qquad\text{and}\qquad
T(\mathbf{e}_2) = \begin{bmatrix} 1 \\ 2 \end{bmatrix}
```

The square becomes the parallelogram with those two sides, and the area of that parallelogram is $`5`$. The determinant is positive, so the transformation does not flip the plane over.

### Exercise 2

**Step 1: exchange rows.** The entry in the first pivot position is $`0`$, so exchange rows 1 and 2:

```math
\begin{bmatrix} 0 & 2 & 1 \\ 1 & 1 & 2 \\ 2 & 4 & 7 \end{bmatrix} \longrightarrow \begin{bmatrix} 1 & 1 & 2 \\ 0 & 2 & 1 \\ 2 & 4 & 7 \end{bmatrix}
```

A row exchange reverses the sign of the determinant, so keep count: one exchange so far.

**Step 2: eliminate.** Subtract $`2`$ times row 1 from row 3. Then subtract the new row 2 from row 3:

```math
\begin{aligned}
&\longrightarrow \begin{bmatrix} 1 & 1 & 2 \\ 0 & 2 & 1 \\ 0 & 2 & 3 \end{bmatrix} \\[6pt]
&\longrightarrow \begin{bmatrix} 1 & 1 & 2 \\ 0 & 2 & 1 \\ 0 & 0 & 2 \end{bmatrix} = U
\end{aligned}
```

Subtracting a multiple of one row from another does not change the determinant.

**Step 3: multiply the pivots.** The determinant of the triangular matrix $`U`$ is the product of its diagonal entries:

```math
\det(U) = (1)(2)(2) = 4
```

**Step 4: account for the exchange.** There was one row exchange, an odd number, so the sign is reversed:

```math
\det(A) = -\det(U) = -4
```

*Check by cofactors along the first row.* The first entry of that row is $`0`$, so only two terms survive:

```math
\begin{aligned}
\det(A) &= -2\begin{vmatrix} 1 & 2 \\ 2 & 7 \end{vmatrix} + 1\begin{vmatrix} 1 & 1 \\ 2 & 4 \end{vmatrix} \\[6pt]
&= -2(7 - 4) + (4 - 2) \\
&= -6 + 2 = -4
\end{aligned}
```

### Exercise 3

**Choose the row.** Row 2 has only one nonzero entry, the $`3`$ in position $`(2, 2)`$. Expanding along row 2 leaves a single term. The sign that goes with position $`(i, j)`$ is $`(-1)^{i+j}`$, and for position $`(2, 2)`$ it is plus:

```math
\det(A) = 3\begin{vmatrix} 1 & 2 & 0 \\ 4 & 5 & 0 \\ 0 & 0 & 7 \end{vmatrix}
```

The $`3 \times 3`$ determinant is what is left of $`A`$ after row 2 and column 2 are deleted.

**Choose again.** In the $`3 \times 3`$ matrix, row 3 has only one nonzero entry, the $`7`$ in position $`(3, 3)`$, again with the sign plus:

```math
\begin{aligned}
\begin{vmatrix} 1 & 2 & 0 \\ 4 & 5 & 0 \\ 0 & 0 & 7 \end{vmatrix} &= 7\begin{vmatrix} 1 & 2 \\ 4 & 5 \end{vmatrix} \\[6pt]
&= 7(5 - 8) = -21
\end{aligned}
```

**Multiply.**

```math
\det(A) = 3(-21) = -63
```

**Why this was quick.** A full cofactor expansion of a $`4 \times 4`$ determinant has $`4! = 24`$ terms. The zeros removed all but one term at each stage.

*Check by another route.* Column 4 also has a single nonzero entry, the $`7`$ in position $`(4, 4)`$. Expanding along it first, and then along the row that holds the $`3`$,

```math
\begin{aligned}
\det(A) &= 7\begin{vmatrix} 1 & 0 & 2 \\ 0 & 3 & 0 \\ 4 & 0 & 5 \end{vmatrix} \\[6pt]
&= 7 \cdot 3\begin{vmatrix} 1 & 2 \\ 4 & 5 \end{vmatrix} \\[6pt]
&= 21(5 - 8) = -63
\end{aligned}
```

### Exercise 4

Three rules do all the work: the product rule $`\det(AB) = \det(A)\det(B)`$, the transpose rule $`\det(A^T) = \det(A)`$, and linearity in each row.

**(a)** *The product rule.*

```math
\det(AB) = \det(A)\det(B) = (3)(-2) = -6
```

**(b)** *The inverse.* Since $`AA^{-1} = I`$, the product rule gives $`\det(A)\det(A^{-1}) = \det(I) = 1`$. So

```math
\det(A^{-1}) = \frac{1}{\det(A)} = \frac{1}{3}
```

**(c)** *A multiple.* The matrix $`2A`$ has each of its three rows doubled. By linearity in each row separately, each doubling multiplies the determinant by $`2`$:

```math
\det(2A) = 2^3\det(A) = 8 \cdot 3 = 24
```

The answer is not $`2\det(A) = 6`$.

**(d)** *All three rules together.* Use the product rule, then the transpose rule, then part (b) applied to $`B`$:

```math
\begin{aligned}
\det(A^TB^{-1}) &= \det(A^T)\det(B^{-1}) \\[4pt]
&= \det(A) \cdot \frac{1}{\det(B)} \\[4pt]
&= 3 \cdot \frac{1}{-2} = -\frac{3}{2}
\end{aligned}
```

**(e)** *A power.* The product rule, used twice:

```math
\det(B^3) = \det(B)^3 = (-2)^3 = -8
```

### Exercise 5

**The plan.** A matrix is singular exactly when its determinant is zero. Find the determinant as a function of $`c`$ by elimination.

**Eliminate.** Subtract row 1 from row 2, and row 1 from row 3:

```math
A \longrightarrow \begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & c - 1 \\ 0 & 3 & c^2 - 1 \end{bmatrix}
```

Then subtract $`3`$ times row 2 from row 3. The new entry in the corner is

```math
\begin{aligned}
(c^2 - 1) - 3(c - 1) &= c^2 - 3c + 2 \\
&= (c - 1)(c - 2)
\end{aligned}
```

so the triangular form is

```math
U = \begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & c - 1 \\ 0 & 0 & (c - 1)(c - 2) \end{bmatrix}
```

**The determinant.** No rows were exchanged, so the determinant of $`A`$ is the product of the diagonal entries of $`U`$:

```math
\det(A) = (c - 1)(c - 2)
```

**Answer.** The matrix is singular for $`c = 1`$ and for $`c = 2`$, and for no other value of $`c`$.

**Why those two values.** The columns of $`A`$ are $`(1, 1, 1)`$, $`(1, 2, 4)`$ and $`(1, c, c^2)`$. When $`c = 1`$ the third column equals the first, and when $`c = 2`$ it equals the second. A matrix with two equal columns is singular.

### Exercise 6

**(a)** *The edges.* Two edges leave the vertex $`(0, 0)`$ and end at $`(4, 1)`$ and $`(2, 3)`$. The fourth vertex is their sum, $`(6, 4)`$. Put the two edge vectors into the columns of a matrix and take its determinant:

```math
\begin{vmatrix} 4 & 2 \\ 1 & 3 \end{vmatrix} = (4)(3) - (2)(1) = 10
```

The area of the parallelogram is the absolute value of the determinant, $`10`$.

**(b)** *Move one vertex to the origin.* Shifting a figure does not change its area. Subtract the vertex $`(1, 1)`$ from the other two vertices to get the two edges that leave it:

```math
\begin{aligned}
(5, 2) - (1, 1) &= (4, 1) \\
(3, 4) - (1, 1) &= (2, 3)
\end{aligned}
```

These are the edges of the parallelogram of part (a). A triangle is half of the parallelogram built on two of its edges, so

```math
\text{area} = \tfrac{1}{2}\,(10) = 5
```

The same recipe works for any triangle: subtract one vertex from the other two, put the two differences into a determinant, and take half of its absolute value.

### Exercise 7

**(a)** *The determinant.* Put the three edges into the columns of a matrix, and expand along the first row. The middle entry of that row is $`0`$, so two terms survive:

```math
\begin{aligned}
&\begin{vmatrix} 1 & 0 & 2 \\ 0 & 3 & 1 \\ 2 & 1 & 0 \end{vmatrix} \\[6pt]
&\quad= 1\begin{vmatrix} 3 & 1 \\ 1 & 0 \end{vmatrix} + 2\begin{vmatrix} 0 & 3 \\ 2 & 1 \end{vmatrix} \\[6pt]
&\quad= 1(0 - 1) + 2(0 - 6) \\
&\quad= -13
\end{aligned}
```

*The volume* is the absolute value, $`13`$. The minus sign says that the three edges, taken in this order, form a left-handed set. It has no effect on the volume.

**(b)** *The determinant.* With the three vectors as columns, expand along the first row:

```math
\begin{aligned}
&\begin{vmatrix} 1 & 4 & 7 \\ 2 & 5 & 8 \\ 3 & 6 & 9 \end{vmatrix} \\[6pt]
&\quad= 1(45 - 48) - 4(18 - 24) + 7(12 - 15) \\
&\quad= -3 + 24 - 21 \\
&\quad= 0
\end{aligned}
```

*What it says.* The box has volume zero: it is flat. The three vectors are dependent, since the middle one is the average of the other two,

```math
\tfrac{1}{2}\big[(1, 2, 3) + (7, 8, 9)\big] = (4, 5, 6)
```

so all three lie in one plane. Three edges in one plane cannot enclose any volume.

### Exercise 8

**Step 1: the determinant of the coefficient matrix.**

```math
\det(A) = \begin{vmatrix} 3 & 2 \\ 1 & 4 \end{vmatrix} = 12 - 2 = 10
```

It is not zero, so the system has exactly one solution, and Cramer's rule applies.

**Step 2: replace one column at a time by the right-hand side.** For $`x`$, replace the first column by $`(7, 9)`$:

```math
x = \frac{1}{10}\begin{vmatrix} 7 & 2 \\ 9 & 4 \end{vmatrix} = \frac{28 - 18}{10} = 1
```

For $`y`$, replace the second column:

```math
y = \frac{1}{10}\begin{vmatrix} 3 & 7 \\ 1 & 9 \end{vmatrix} = \frac{27 - 7}{10} = 2
```

*Check.* Both equations hold: $`3(1) + 2(2) = 7`$ and $`1 + 4(2) = 9`$.

**Why not for 50 unknowns.** Cramer's rule asks for $`51`$ determinants of size $`50 \times 50`$: one for the coefficient matrix, and one for each unknown.

Computed by cofactors, a single determinant of that size has $`50!`$ terms, which is more than $`10^{64}`$. No computer will ever finish that sum.

Even if each determinant is computed by elimination, the rule needs $`51`$ eliminations where one is enough. A single elimination on the augmented matrix already solves the system.

Cramer's rule is valuable for what it shows, that each unknown is a ratio of two determinants, and for very small systems. It is not a method for large ones.

### Exercise 9

**Step 1: the cofactors.** The cofactor $`C_{ij}`$ is $`(-1)^{i+j}`$ times the determinant of what is left of $`A`$ when row $`i`$ and column $`j`$ are deleted. The signs follow a checkerboard pattern that starts with plus in the top left corner.

*Row 1.*

```math
\begin{aligned}
C_{11} &= +\begin{vmatrix} 1 & 1 \\ 1 & 3 \end{vmatrix} = 2 \\[6pt]
C_{12} &= -\begin{vmatrix} 1 & 1 \\ 0 & 3 \end{vmatrix} = -3 \\[6pt]
C_{13} &= +\begin{vmatrix} 1 & 1 \\ 0 & 1 \end{vmatrix} = 1
\end{aligned}
```

*Row 2.*

```math
\begin{aligned}
C_{21} &= -\begin{vmatrix} 1 & 0 \\ 1 & 3 \end{vmatrix} = -3 \\[6pt]
C_{22} &= +\begin{vmatrix} 2 & 0 \\ 0 & 3 \end{vmatrix} = 6 \\[6pt]
C_{23} &= -\begin{vmatrix} 2 & 1 \\ 0 & 1 \end{vmatrix} = -2
\end{aligned}
```

*Row 3.*

```math
\begin{aligned}
C_{31} &= +\begin{vmatrix} 1 & 0 \\ 1 & 1 \end{vmatrix} = 1 \\[6pt]
C_{32} &= -\begin{vmatrix} 2 & 0 \\ 1 & 1 \end{vmatrix} = -2 \\[6pt]
C_{33} &= +\begin{vmatrix} 2 & 1 \\ 1 & 1 \end{vmatrix} = 1
\end{aligned}
```

**Step 2: the determinant.** Expand along the first row, using the cofactors already found:

```math
\det(A) = 2(2) + 1(-3) + 0(1) = 1
```

**Step 3: the inverse.** The matrix of cofactors is

```math
C = \begin{bmatrix} 2 & -3 & 1 \\ -3 & 6 & -2 \\ 1 & -2 & 1 \end{bmatrix}
```

The formula uses its transpose. Here $`C`$ is symmetric, because $`A`$ is, so $`C^T = C`$. With $`\det(A) = 1`$ there is nothing to divide by:

```math
A^{-1} = \begin{bmatrix} 2 & -3 & 1 \\ -3 & 6 & -2 \\ 1 & -2 & 1 \end{bmatrix}
```

**Step 4: check.** Multiply $`A`$ by this matrix. The first row of $`A`$ is $`(2, 1, 0)`$, and its dot products with the three columns of $`A^{-1}`$ are

```math
\begin{aligned}
4 - 3 + 0 &= 1 \\
-6 + 6 + 0 &= 0 \\
2 - 2 + 0 &= 0
\end{aligned}
```

The second row of $`A`$ is $`(1, 1, 1)`$, and it gives

```math
\begin{aligned}
2 - 3 + 1 &= 0 \\
-3 + 6 - 2 &= 1 \\
1 - 2 + 1 &= 0
\end{aligned}
```

The third row of $`A`$ is $`(0, 1, 3)`$, and it gives

```math
\begin{aligned}
0 - 3 + 3 &= 0 \\
0 + 6 - 6 &= 0 \\
0 - 2 + 3 &= 1
\end{aligned}
```

The rows of the product are $`(1, 0, 0)`$, $`(0, 1, 0)`$ and $`(0, 0, 1)`$, so $`AA^{-1} = I`$.

### Exercise 10

**(a)** *False.* Take $`A = B = I`$, the $`2 \times 2`$ identity matrix. Then $`A + B = 2I`$, and the two sides are different:

```math
\begin{gathered}
\det(A + B) = \begin{vmatrix} 2 & 0 \\ 0 & 2 \end{vmatrix} = 4 \\[6pt]
\det(A) + \det(B) = 1 + 1 = 2
\end{gathered}
```

The determinant is linear in each row *separately*, with the other rows held fixed. It is not a linear function of the whole matrix.

**(b)** *True.* The matrix $`-A`$ has each of its three rows multiplied by $`-1`$, and each row contributes a factor of $`-1`$:

```math
\det(-A) = (-1)^3\det(A) = -\det(A)
```

For an $`n \times n`$ matrix the factor is $`(-1)^n`$. So the rule holds for every odd size, and for an even size it is replaced by $`\det(-A) = \det(A)`$.

**(c)** *False.* A zero determinant says that the rows are dependent, and there are many ways to be dependent. For example,

```math
\begin{vmatrix} 1 & 2 \\ 2 & 4 \end{vmatrix} = 4 - 4 = 0
```

The rows are not equal, and neither is zero. The second row is twice the first.

**(d)** *True.* The inverse is $`A^{-1} = C^T/\det(A)`$. Each cofactor is, up to its sign, a determinant of whole numbers. Such a determinant is a sum of products of whole numbers, so it is a whole number. Dividing by $`\det(A) = 1`$ changes nothing. So every entry of $`A^{-1}`$ is a whole number. The matrix of Exercise 9 is an example.

### Exercise 11

**(a)** *The proof.* Take the determinant of both sides of $`Q^TQ = I`$. By the product rule and then the transpose rule,

```math
\begin{aligned}
\det(Q^T)\det(Q) &= \det(I) \\
\det(Q)^2 &= 1
\end{aligned}
```

A number whose square is $`1`$ is either $`1`$ or $`-1`$.

*An example of each.* A rotation has determinant $`1`$:

```math
\begin{vmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{vmatrix} = \cos^2\theta + \sin^2\theta = 1
```

A reflection has determinant $`-1`$. For the reflection across the $`x`$-axis,

```math
\begin{vmatrix} 1 & 0 \\ 0 & -1 \end{vmatrix} = -1
```

This fits the geometry. An orthogonal matrix does not change lengths, so it does not change volumes, and $`|\det(Q)| = 1`$.

**(b)** *The proof.* Use the transpose rule, then $`A^T = -A`$, and then the fact that multiplying each of the three rows by $`-1`$ brings out the factor $`(-1)^3`$:

```math
\begin{aligned}
\det(A) &= \det(A^T) \\
&= \det(-A) \\
&= (-1)^3\det(A) \\
&= -\det(A)
\end{aligned}
```

So $`2\det(A) = 0`$, and $`\det(A) = 0`$.

*An example.* Expanding along the first row,

```math
\begin{aligned}
&\begin{vmatrix} 0 & 1 & 2 \\ -1 & 0 & 3 \\ -2 & -3 & 0 \end{vmatrix} \\[6pt]
&\quad= 0 - 1(0 + 6) + 2(3 - 0) \\
&\quad= -6 + 6 = 0
\end{aligned}
```

The same argument works for every odd size. It says nothing when the size is even: the $`2 \times 2`$ matrix with the rows $`(0, 1)`$ and $`(-1, 0)`$ is skew-symmetric, and its determinant is $`1`$.

## Section 4.2: Linear Transformations & Change of Basis

### Exercise 12

A map $`T`$ is linear when $`T(c\mathbf{u} + d\mathbf{v}) = cT(\mathbf{u}) + dT(\mathbf{v})`$ for all vectors and all numbers. Two consequences make quick tests: a linear map sends the zero vector to the zero vector, and it satisfies $`T(c\mathbf{u}) = cT(\mathbf{u})`$.

**(a)** *Linear.* Each output is a combination of $`x`$ and $`y`$ with constant coefficients, so $`T`$ is multiplication by a matrix:

```math
T\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 2x - y \\ x + 3y \end{bmatrix} = \begin{bmatrix} 2 & -1 \\ 1 & 3 \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix}
```

The columns of the matrix are $`T(1, 0) = (2, 1)`$ and $`T(0, 1) = (-1, 3)`$.

**(b)** *Not linear.* A linear map sends the zero vector to the zero vector, but

```math
T(0, 0) = (1, 0) \neq (0, 0)
```

This map is a shift of the plane, one unit to the right.

**(c)** *Not linear.* Doubling the input should double the output. But

```math
T(2, 0) = (4, 0) \qquad\text{while}\qquad 2\,T(1, 0) = (2, 0)
```

The square is the trouble.

**(d)** *Linear.* The map exchanges the two coordinates:

```math
T\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} y \\ x \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix}
```

Geometrically, it is the reflection across the line $`y = x`$.

### Exercise 13

**The standard matrix.** The columns of the standard matrix are the images of $`\mathbf{e}_1`$ and $`\mathbf{e}_2`$.

Rotating $`\mathbf{e}_1 = (1, 0)`$ counterclockwise by $`\theta`$ gives the point at angle $`\theta`$ on the unit circle. Rotating $`\mathbf{e}_2 = (0, 1)`$ gives the point at angle $`\theta + \dfrac{\pi}{2}`$:

```math
T(\mathbf{e}_1) = \begin{bmatrix} \cos\theta \\ \sin\theta \end{bmatrix}
\qquad\text{and}\qquad
T(\mathbf{e}_2) = \begin{bmatrix} -\sin\theta \\ \cos\theta \end{bmatrix}
```

So the rotation matrix is

```math
R_\theta = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}
```

**At $`\theta = \dfrac{\pi}{4}`$.** Both the sine and the cosine equal $`\dfrac{\sqrt{2}}{2}`$:

```math
R_{\pi/4} = \begin{bmatrix} \dfrac{\sqrt{2}}{2} & -\dfrac{\sqrt{2}}{2} \\[10pt] \dfrac{\sqrt{2}}{2} & \dfrac{\sqrt{2}}{2} \end{bmatrix}
= \frac{\sqrt{2}}{2}\begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}
```

**The determinant.**

```math
\begin{aligned}
\det\left(R_{\pi/4}\right) &= \frac{\sqrt{2}}{2}\cdot\frac{\sqrt{2}}{2} - \left(-\frac{\sqrt{2}}{2}\right)\cdot\frac{\sqrt{2}}{2} \\[4pt]
&= \frac{1}{2} + \frac{1}{2} \\[4pt]
&= 1
\end{aligned}
```

**Why it had to be $`1`$.** For any angle the same computation gives

```math
\det(R_\theta) = \cos^2\theta + \sin^2\theta = 1
```

A rotation moves shapes without stretching them or flipping them over, so it leaves every area unchanged.

### Exercise 14

**The idea.** The columns of the standard matrix are $`T(\mathbf{e}_1)`$ and $`T(\mathbf{e}_2)`$. We know what $`T`$ does to $`(1, 1)`$ and $`(1, -1)`$. So write $`\mathbf{e}_1`$ and $`\mathbf{e}_2`$ as combinations of those two vectors, and use linearity.

**Step 1: the combinations.** Add and subtract the two given vectors:

```math
\begin{aligned}
(1, 1) + (1, -1) &= (2, 0) = 2\,\mathbf{e}_1 \\
(1, 1) - (1, -1) &= (0, 2) = 2\,\mathbf{e}_2
\end{aligned}
```

**Step 2: apply $`T`$.** By linearity, $`T`$ of a sum is the sum of the images, and the factor $`2`$ can be divided out:

```math
\begin{aligned}
T(\mathbf{e}_1) &= \tfrac{1}{2}\big[(5, 2) + (1, 4)\big] = (3, 3) \\
T(\mathbf{e}_2) &= \tfrac{1}{2}\big[(5, 2) - (1, 4)\big] = (2, -1)
\end{aligned}
```

**Step 3: the matrix.** These two vectors are its columns:

```math
A = \begin{bmatrix} 3 & 2 \\ 3 & -1 \end{bmatrix}
```

*Check.*

```math
A\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 5 \\ 2 \end{bmatrix}, \qquad A\begin{bmatrix} 1 \\ -1 \end{bmatrix} = \begin{bmatrix} 1 \\ 4 \end{bmatrix}
```

**Step 4: the value $`T(3, 1)`$.**

```math
A\begin{bmatrix} 3 \\ 1 \end{bmatrix} = \begin{bmatrix} 9 + 2 \\ 9 - 1 \end{bmatrix} = \begin{bmatrix} 11 \\ 8 \end{bmatrix}
```

*A second way,* without the matrix. Since $`(3, 1) = 2\,(1, 1) + (1, -1)`$, linearity gives

```math
T(3, 1) = 2\,(5, 2) + (1, 4) = (11, 8)
```

A linear transformation is known completely once it is known on a basis.

### Exercise 15

In each part, the columns of the matrix are the images of $`\mathbf{e}_1 = (1, 0)`$ and $`\mathbf{e}_2 = (0, 1)`$.

**(a)** *The reflection across* $`y = x`$ exchanges the two coordinates. It sends $`(1, 0)`$ to $`(0, 1)`$ and $`(0, 1)`$ to $`(1, 0)`$:

```math
A = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}, \qquad \det(A) = 0 - 1 = -1
```

*The geometry.* A reflection does not change areas, so $`|\det(A)| = 1`$. It does turn the plane over, so that a counterclockwise loop becomes a clockwise one. The minus sign records that.

**(b)** *The projection onto the $`x`$-axis* keeps the $`x`$-coordinate and replaces the $`y`$-coordinate by zero. It sends $`(1, 0)`$ to itself and $`(0, 1)`$ to $`(0, 0)`$:

```math
A = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}, \qquad \det(A) = 0
```

*The geometry.* The whole plane is flattened onto a line, so every region is sent to a set of area zero. The determinant is zero, and the transformation cannot be undone: the matrix is not invertible.

**(c)** *The stretch* sends $`(1, 0)`$ to $`(3, 0)`$ and leaves $`(0, 1)`$ alone:

```math
A = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}, \qquad \det(A) = 3
```

*The geometry.* The unit square becomes a rectangle of width $`3`$ and height $`1`$. Every area is multiplied by $`3`$. The plane is not turned over, so the determinant is positive.

### Exercise 16

**(a)** *The two matrices.* The columns are the images of $`(1, 0)`$ and $`(0, 1)`$.

The rotation by $`90^\circ`$ counterclockwise sends $`(1, 0)`$ to $`(0, 1)`$, and $`(0, 1)`$ to $`(-1, 0)`$. The reflection across the $`x`$-axis keeps $`(1, 0)`$ and sends $`(0, 1)`$ to $`(0, -1)`$.

```math
R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}, \qquad S = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}
```

**(b)** *The order of the factors.* The transformation that is applied first stands on the right, next to the vector. "First $`S`$, then $`R`$" sends $`\mathbf{x}`$ to $`R(S\mathbf{x}) = (RS)\mathbf{x}`$.

*First $`S`$, then $`R`$:*

```math
\begin{aligned}
RS &= \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} \\[6pt]
&= \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}
\end{aligned}
```

*First $`R`$, then $`S`$:*

```math
\begin{aligned}
SR &= \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix} \\[6pt]
&= \begin{bmatrix} 0 & -1 \\ -1 & 0 \end{bmatrix}
\end{aligned}
```

*Check with one point.* Follow the point $`(1, 0)`$. Under "first $`S`$, then $`R`$" it stays at $`(1, 0)`$ and then turns to $`(0, 1)`$, which is the first column of $`RS`$. Under "first $`R`$, then $`S`$" it turns to $`(0, 1)`$ and is then reflected to $`(0, -1)`$, which is the first column of $`SR`$.

**(c)** *What they are.* The matrix $`RS`$ exchanges the two coordinates. It is the reflection across the line $`y = x`$.

The matrix $`SR`$ sends $`(x, y)`$ to $`(-y, -x)`$. It is the reflection across the line $`y = -x`$: it leaves $`(1, -1)`$ where it is, and it sends $`(1, 1)`$ to $`(-1, -1)`$.

Both products have the determinant $`(1)(-1) = -1`$. A rotation combined with one reflection turns the plane over once, in either order.

### Exercise 17

**(a)** *Apply $`T`$ to each basis vector,* and write the result in the same basis:

```math
\begin{aligned}
T(1) &= 1 \\
T(t) &= t + 1 \\
T(t^2) &= (t + 1)^2 = t^2 + 2t + 1
\end{aligned}
```

Listing the coefficients in the order $`1`$, $`t`$, $`t^2`$, these three results have the coordinates $`(1, 0, 0)`$, $`(1, 1, 0)`$ and $`(1, 2, 1)`$. Those are the columns of the matrix:

```math
M = \begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 2 \\ 0 & 0 & 1 \end{bmatrix}
```

**(b)** *With the matrix.* The polynomial $`p(t) = 3 - 2t + t^2`$ has the coordinates $`(3, -2, 1)`$, and

```math
M\begin{bmatrix} 3 \\ -2 \\ 1 \end{bmatrix} = \begin{bmatrix} 3 - 2 + 1 \\ -2 + 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 2 \\ 0 \\ 1 \end{bmatrix}
```

So $`T(p) = 2 + t^2`$.

*Directly.*

```math
\begin{aligned}
p(t + 1) &= 3 - 2(t + 1) + (t + 1)^2 \\
&= 3 - 2t - 2 + t^2 + 2t + 1 \\
&= 2 + t^2
\end{aligned}
```

The two answers agree.

**(c)** *Yes.* The matrix $`M`$ is triangular with ones on its diagonal, so $`\det(M) = 1`$. The determinant is not zero, so $`M`$ is invertible, and so is $`T`$.

The inverse transformation undoes the shift: it sends $`p(t)`$ to $`p(t - 1)`$. Its matrix is found in the same way, from $`1`$, $`t - 1`$ and $`(t - 1)^2 = t^2 - 2t + 1`$:

```math
M^{-1} = \begin{bmatrix} 1 & -1 & 1 \\ 0 & 1 & -2 \\ 0 & 0 & 1 \end{bmatrix}
```

*Check.* The rows of the product $`MM^{-1}`$ are

```math
\begin{aligned}
(1,\ -1 + 1,\ 1 - 2 + 1) &= (1, 0, 0) \\
(0,\ 1,\ -2 + 2) &= (0, 1, 0) \\
(0,\ 0,\ 1) &= (0, 0, 1)
\end{aligned}
```

### Exercise 18

**Step 1: the change of basis matrix.** Its columns are the new basis vectors:

```math
P = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}
```

**Step 2: its inverse.** For a $`2 \times 2`$ matrix, exchange the two diagonal entries, change the signs of the other two, and divide by the determinant. Here the determinant is $`-1 - 1 = -2`$:

```math
P^{-1} = \frac{1}{-2}\begin{bmatrix} -1 & -1 \\ -1 & 1 \end{bmatrix} = \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}
```

**Step 3: the product $`AP`$.** Its columns are $`A\mathbf{b}_1`$ and $`A\mathbf{b}_2`$:

```math
AP = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} = \begin{bmatrix} 3 & -1 \\ 3 & 1 \end{bmatrix}
```

**Step 4: the product $`P^{-1}AP`$.**

```math
\begin{aligned}
A' &= \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}\begin{bmatrix} 3 & -1 \\ 3 & 1 \end{bmatrix} \\[6pt]
&= \frac{1}{2}\begin{bmatrix} 6 & 0 \\ 0 & -2 \end{bmatrix} = \begin{bmatrix} 3 & 0 \\ 0 & -1 \end{bmatrix}
\end{aligned}
```

**What it says.** In the new basis the matrix is diagonal. Its columns say that $`T`$ multiplies $`\mathbf{b}_1`$ by $`3`$ and multiplies $`\mathbf{b}_2`$ by $`-1`$, and indeed

```math
A\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 3 \\ 3 \end{bmatrix}, \qquad A\begin{bmatrix} 1 \\ -1 \end{bmatrix} = \begin{bmatrix} -1 \\ 1 \end{bmatrix}
```

So $`T`$ stretches the plane by a factor of $`3`$ along the line through $`(1, 1)`$, and it reverses the perpendicular direction $`(1, -1)`$. That description was hidden in the original matrix. Finding a basis that makes a matrix diagonal is the subject of Chapter 5.

*Check with the invariants.* Similar matrices have the same trace and the same determinant. The trace is $`1 + 1 = 2`$ for $`A`$ and $`3 - 1 = 2`$ for $`A'`$. The determinant is $`1 - 4 = -3`$ for $`A`$ and $`(3)(-1) = -3`$ for $`A'`$.

### Exercise 19

**(a)** *Take determinants.* By the product rule,

```math
\det(B) = \det(P^{-1})\det(A)\det(P)
```

These are three numbers, and numbers can be multiplied in any order. The first and the last multiply to $`1`$, because $`\det(P^{-1})\det(P) = \det(P^{-1}P) = \det(I) = 1`$. So

```math
\det(B) = \det(A)
```

**(b)** *Multiply $`B`$ by itself.* In the middle of the product, $`P`$ meets $`P^{-1}`$ and the pair cancels:

```math
\begin{aligned}
B^2 &= (P^{-1}AP)(P^{-1}AP) \\
&= P^{-1}A\,(PP^{-1})\,AP \\
&= P^{-1}A\,I\,AP \\
&= P^{-1}A^2P
\end{aligned}
```

So $`B^2`$ comes from $`A^2`$ by the same change of basis, which is what it means for $`A^2`$ and $`B^2`$ to be similar. The same cancellation gives $`B^k = P^{-1}A^kP`$ for every power $`k`$.

**(c)** *Compare the invariants.* Similar matrices have the same trace and the same determinant. The traces of the two matrices are

```math
1 + 4 = 5 \qquad\text{and}\qquad 2 + 3 = 5
```

and their determinants are

```math
4 - 6 = -2 \qquad\text{and}\qquad 6 - 0 = 6
```

The traces agree, but the determinants do not. By part (a), the two matrices cannot be similar.

The example carries a warning. Agreement of one invariant proves nothing. Invariants can show that two matrices are *not* similar. To show that two matrices *are* similar, one has to produce a matrix $`P`$.

### Exercise 20

**(a)** *The ellipse.* The matrix sends a point $`(u, v)`$ to

```math
\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 3 & 0 \\ 0 & 2 \end{bmatrix}\begin{bmatrix} u \\ v \end{bmatrix} = \begin{bmatrix} 3u \\ 2v \end{bmatrix}
```

So $`u = x/3`$ and $`v = y/2`$. The condition $`u^2 + v^2 \le 1`$ that describes the disk becomes

```math
\frac{x^2}{9} + \frac{y^2}{4} \le 1
```

The unit circle is sent to the ellipse $`x^2/9 + y^2/4 = 1`$, whose half-axes are $`3`$ and $`2`$.

**(b)** *The area.* A matrix multiplies the area of every region by $`|\det(A)|`$, not only the area of the unit square. Here

```math
\det(A) = (3)(2) = 6
```

The unit disk has area $`\pi`$, so the region inside the ellipse has area

```math
6\pi
```

**(c)** *In general.* Take $`a`$ and $`b`$ positive. The ellipse $`x^2/a^2 + y^2/b^2 = 1`$ is the image of the unit circle under the diagonal matrix with the entries $`a`$ and $`b`$, whose determinant is $`ab`$. So the area inside the ellipse is

```math
\pi ab
```

When $`a = b = r`$ this is the area $`\pi r^2`$ of a circle. The determinant gave the area of an ellipse with no integration at all.
