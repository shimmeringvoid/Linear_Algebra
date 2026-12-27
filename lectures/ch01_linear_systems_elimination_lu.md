# Chapter 1: Systems of Linear Equations, Column Picture & $`A = LU`$

**Course:** Open-Source Linear Algebra (Math B6E — Strang Sequence)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** CC BY 4.0

---

## 1.1 Row Picture vs. Column Picture

Linear algebra starts from a problem everyone has met: several linear equations in several unknowns. Here are two equations in two unknowns.

```math
\begin{aligned} 2x - y &= 1 \\ x + y &= 5 \end{aligned}
```

There are two ways to look at this system, and the difference between them is the first big idea of the course.

### The row picture

Read the system one **row** at a time. Each equation is the equation of a line in the $`xy`$-plane, and a solution is a point that lies on both lines. The lines $`2x - y = 1`$ and $`x + y = 5`$ cross at the single point $`(2, 3)`$, so $`x = 2`$, $`y = 3`$ is the one and only solution.

![Two lines in the plane, 2x minus y equals 1 and x plus y equals 5, crossing at the point (2, 3).](../figures/la-row-picture.svg)

*Figure. The row picture of the system 2x − y = 1, x + y = 5: each equation is a line, and the solution (2, 3) is the point where the lines cross.*

With three unknowns each equation describes a plane in space, and three planes usually meet in one point. With $`n`$ unknowns each equation describes a *hyperplane* in $`\mathbb{R}^n`$, a flat set of dimension $`n - 1`$. The row picture is always the same: the solution set is the intersection of all the hyperplanes. Beyond three dimensions, though, nobody can watch the planes intersect, and we need a second way to think.

### The column picture

Now read the same system one **column** at a time. The two equations are a single vector equation:

```math
x\begin{bmatrix} 2 \\ 1 \end{bmatrix} + y\begin{bmatrix} -1 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 5 \end{bmatrix}
```

The unknowns $`x`$ and $`y`$ multiply the column vectors $`(2, 1)`$ and $`(-1, 1)`$, and the question has changed: *which combination of the columns produces the vector on the right-hand side?* A sum of multiples such as $`x\mathbf{a}_1 + y\mathbf{a}_2`$ is called a **linear combination** of $`\mathbf{a}_1`$ and $`\mathbf{a}_2`$. Here the right combination takes $`2`$ of the first column and $`3`$ of the second:

```math
2\begin{bmatrix} 2 \\ 1 \end{bmatrix} + 3\begin{bmatrix} -1 \\ 1 \end{bmatrix} = \begin{bmatrix} 4 - 3 \\ 2 + 3 \end{bmatrix} = \begin{bmatrix} 1 \\ 5 \end{bmatrix}
```

These are the same numbers $`x = 2`$, $`y = 3`$ as before, found by asking a different question.

![Vectors in the plane: two copies of the column (2, 1) followed by three copies of the column (minus 1, 1) reach the vector b = (1, 5).](../figures/la-column-picture.svg)

*Figure. The column picture of the same system: the question is which combination of the columns (2, 1) and (−1, 1) produces b = (1, 5). Two of the first plus three of the second does it.*

The column picture is the one that grows with the subject. Adding vectors and multiplying them by numbers are the two basic operations of linear algebra, and they work the same way in two dimensions or two thousand.

### The matrix form $`A\mathbf{x} = \mathbf{b}`$

Collect the coefficients into a **matrix** $`A`$, the unknowns into a vector $`\mathbf{x}`$, and the right-hand sides into a vector $`\mathbf{b}`$:

```math
A = \begin{bmatrix} 2 & -1 \\ 1 & 1 \end{bmatrix}, \qquad \mathbf{x} = \begin{bmatrix} x \\ y \end{bmatrix}, \qquad \mathbf{b} = \begin{bmatrix} 1 \\ 5 \end{bmatrix}
```

The system is then written $`A\mathbf{x} = \mathbf{b}`$. For that to mean anything we have to say what a matrix times a vector is, and the column picture supplies the definition: **$`A\mathbf{x}`$ is the combination of the columns of $`A`$ whose coefficients are the components of $`\mathbf{x}`$.**

> **Two pictures of one system.** A linear system $`A\mathbf{x} = \mathbf{b}`$ has two complementary geometric interpretations:
>
> * **Row Picture:** Each row equation defines a hyperplane; the solution $`\mathbf{x}`$ is their intersection.
>
> * **Column Picture (Strang's central viewpoint):** $`A\mathbf{x} = x_1\mathbf{a}_1 + x_2\mathbf{a}_2 + \dots + x_n\mathbf{a}_n = \mathbf{b}`$ asks for a **linear combination of the columns** of $`A`$ that produces $`\mathbf{b}`$.

There is a second way to compute the same product, a row at a time: each component of $`A\mathbf{x}`$ is the **dot product** of one row of $`A`$ with $`\mathbf{x}`$. Both ways give the same vector. Think in columns; compute, most of the time, in rows.

#### Example 1: A matrix times a vector, two ways

Multiply the matrix $`A`$ below by the vector $`\mathbf{x} = (1, 2, 3)`$.

```math
A = \begin{bmatrix} 2 & 1 & -1 \\ 4 & 5 & -3 \\ -2 & 5 & 3 \end{bmatrix}
```

*By columns*, $`A\mathbf{x}`$ is one of the first column, plus two of the second, plus three of the third:

```math
A\mathbf{x} = 1\begin{bmatrix} 2 \\ 4 \\ -2 \end{bmatrix} + 2\begin{bmatrix} 1 \\ 5 \\ 5 \end{bmatrix} + 3\begin{bmatrix} -1 \\ -3 \\ 3 \end{bmatrix} = \begin{bmatrix} 1 \\ 5 \\ 17 \end{bmatrix}
```

*By rows*, each component is a dot product:

```math
A\mathbf{x} = \begin{bmatrix} (2)(1) + (1)(2) + (-1)(3) \\ (4)(1) + (5)(2) + (-3)(3) \\ (-2)(1) + (5)(2) + (3)(3) \end{bmatrix} = \begin{bmatrix} 1 \\ 5 \\ 17 \end{bmatrix}
```

We will meet this matrix again: it is the running example of the chapter.

### When does $`A\mathbf{x} = \mathbf{b}`$ have a solution?

The column picture answers at once: **exactly when $`\mathbf{b}`$ is a linear combination of the columns of $`A`$.** In the $`2 \times 2`$ system above, the two columns point in different directions, so their combinations fill the whole plane, and every $`\mathbf{b}`$ is reached in exactly one way. A square matrix with this property is called **invertible**, or **nonsingular**.

Things go wrong when the columns do not point in enough different directions.

#### Example 2: A singular system

In the system

```math
\begin{aligned} x + 2y &= 3 \\ 2x + 4y &= 6 \end{aligned}
```

the second equation is twice the first. In the row picture the two lines are the *same* line, and every point on it is a solution: $`x = 3 - 2t`$, $`y = t`$ for any number $`t`$. Change the $`6`$ to $`10`$ and the second line becomes parallel to the first. The lines never meet, and the system has no solution at all.

The column picture shows the same thing from the other side. The columns $`(1, 2)`$ and $`(2, 4)`$ lie along one line through the origin, because the second is twice the first. Every combination of them stays on that line. The vector $`\mathbf{b} = (3, 6)`$ is on the line, and it can be produced in many ways; the vector $`\mathbf{b} = (3, 10)`$ is off the line, and no combination reaches it.

![Two parallel lines in the plane. One is x plus 2y equals 3, which is also 2x plus 4y equals 6; the other is 2x plus 4y equals 10.](../figures/la-singular-system.svg)

*Figure. A singular system. The equations x + 2y = 3 and 2x + 4y = 6 describe the same line, so every point on it is a solution. Change the 6 to 10 and the second line is parallel to the first: the two never meet, and there is no solution.*

These are the only possibilities. A linear system has **exactly one solution, no solution, or infinitely many**, never exactly two: if $`\mathbf{x}`$ and $`\mathbf{x}'`$ both solve $`A\mathbf{x} = \mathbf{b}`$, then so does every point $`\mathbf{x} + t(\mathbf{x}' - \mathbf{x})`$ on the line through them. A square matrix whose columns fail to reach every $`\mathbf{b}`$, like the one in this example, is called **singular**.

## 1.2 Gaussian Elimination, REF & RREF

Pictures explain what a solution *is*. They do not compute it. The method that does is **elimination**: subtract multiples of one equation from the others until the system is so simple that it can be solved from the bottom up. It is the method you would invent yourself, done in a fixed order, and it is what a computer does too.

#### Example 3: Elimination, step by step

Solve the system whose matrix is the $`A`$ of Example 1:

```math
\begin{aligned} 2x + y - z &= 1 \\ 4x + 5y - 3z &= 5 \\ -2x + 5y + 3z &= 17 \end{aligned}
```

*Step 1.* Use the first equation to remove $`x`$ from the other two. Subtract $`2`$ times equation 1 from equation 2, and subtract $`-1`$ times equation 1 from equation 3 (that is, add it):

```math
\begin{aligned} 2x + y - z &= 1 \\ 3y - z &= 3 \\ 6y + 2z &= 18 \end{aligned}
```

*Step 2.* Use the new second equation to remove $`y`$ from the third. Subtract $`2`$ times equation 2 from equation 3:

```math
\begin{aligned} 2x + y - z &= 1 \\ 3y - z &= 3 \\ 4z &= 12 \end{aligned}
```

The system is now **triangular**, and it is solved from the bottom up by **back substitution**. The last equation gives $`z = 3`$. Then $`3y - 3 = 3`$ gives $`y = 2`$, and $`2x + 2 - 3 = 1`$ gives $`x = 1`$. The solution is $`\mathbf{x} = (1, 2, 3)`$, the vector of Example 1.

### Pivots and multipliers

Two sets of numbers from Example 3 deserve names.

The **pivots** are the coefficients that did the eliminating: the first nonzero entry in each row of the triangular system. Here they are $`2`$, $`3`$ and $`4`$.

The **multipliers** say how many times a pivot row was subtracted. The multiplier $`\ell_{ij}`$ is the one used to eliminate the entry in row $`i`$, column $`j`$:

```math
\ell_{ij} = \frac{\text{entry to eliminate in row } i}{\text{pivot in row } j}
```

In Example 3 the multipliers were $`\ell_{21} = 4/2 = 2`$, then $`\ell_{31} = -2/2 = -1`$, then $`\ell_{32} = 6/3 = 2`$. We will want these three numbers again in Section 1.3.

### When elimination breaks down

A pivot is something we divide by, so **zero is never a pivot**. If a zero turns up in a pivot position, one of two things is true.

* **The trouble is curable.** There is a nonzero entry lower down in the same column. Exchange the two rows and continue. In the system $`0x + 2y = 4`$, $`3x - y = 1`$ the first pivot position holds a zero, but exchanging the equations puts $`3`$ there.

* **The trouble is permanent.** Every entry below is zero too, so this column has no pivot, and the matrix is singular. Subtracting twice the first equation from the second in Example 2 leaves $`0 = 0`$, an equation that says nothing (infinitely many solutions), or $`0 = 4`$ when the right-hand side is $`10`$ (no solution).

So elimination also decides the question of Section 1.1: a square system of $`n`$ equations has exactly one solution precisely when elimination, with row exchanges where they are needed, produces $`n`$ nonzero pivots.

### Elimination with matrices

The unknowns $`x, y, z`$ are only placeholders, so we may as well work on the numbers alone. Attach $`\mathbf{b}`$ to $`A`$ as an extra column to make the **augmented matrix** $`[A \mid \mathbf{b}]`$, and operate on its rows. Example 3 becomes

```math
\left[\begin{array}{ccc|c} 2 & 1 & -1 & 1 \\ 4 & 5 & -3 & 5 \\ -2 & 5 & 3 & 17 \end{array}\right] \longrightarrow \left[\begin{array}{ccc|c} 2 & 1 & -1 & 1 \\ 0 & 3 & -1 & 3 \\ 0 & 6 & 2 & 18 \end{array}\right] \longrightarrow \left[\begin{array}{ccc|c} 2 & 1 & -1 & 1 \\ 0 & 3 & -1 & 3 \\ 0 & 0 & 4 & 12 \end{array}\right]
```

Three kinds of **elementary row operation** are allowed, and none of them changes the set of solutions: exchanging two rows, multiplying a row by a nonzero number, and adding a multiple of one row to another (row replacement).

Each operation is itself a multiplication by a matrix. The first step above, "subtract $`2`$ times row 1 from row 2", is multiplication on the left by the **elimination matrix** $`E_{21}`$, which is the identity matrix with the extra entry $`-\ell_{21} = -2`$ in row 2, column 1:

```math
E_{21} = \begin{bmatrix} 1 & 0 & 0 \\ -2 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \qquad E_{21}A = \begin{bmatrix} 2 & 1 & -1 \\ 0 & 3 & -1 \\ -2 & 5 & 3 \end{bmatrix}
```

This uses the rule for multiplying two matrices: **each column of $`EA`$ is $`E`$ times the corresponding column of $`A`$.** Equivalently, the entry in row $`i`$, column $`j`$ of $`EA`$ is the dot product of row $`i`$ of $`E`$ with column $`j`$ of $`A`$. Matrix multiplication is associative, $`(AB)C = A(BC)`$, but it is not commutative: $`AB`$ and $`BA`$ are usually different, so the order of the factors always matters.

### Echelon forms: REF and RREF

Elementary row operations (row swaps, nonzero scaling, row replacement) reduce $`[A \mid \mathbf{b}]`$ to **Row Echelon Form (REF)** $`U`$ and **Reduced Row Echelon Form (RREF)** $`R`$.

> **Definition (Echelon forms).** A matrix is in **row echelon form** when its zero rows, if it has any, are at the bottom, and the first nonzero entry of each row (its **pivot**) lies to the right of the pivot in the row above. It is in **reduced row echelon form** when, in addition, every pivot is $`1`$ and is the sole nonzero entry in its column.

Forward elimination stops at the echelon form $`U`$, a staircase with the pivots on its steps. Carrying on upward, clearing the entries above each pivot and dividing each row by its pivot, is called **Gauss–Jordan elimination**, and it ends at $`R`$. A matrix has many echelon forms, depending on the choices made along the way, but only one reduced echelon form. For an invertible square matrix that reduced form is the identity matrix, $`R = I`$.

#### Example 4: From $`U`$ to $`R`$

Continue Example 3 upward. Divide row 3 by its pivot $`4`$, and add the new row 3 to rows 1 and 2 to clear the third column. Then divide row 2 by its pivot $`3`$, subtract it from row 1, and divide row 1 by $`2`$:

```math
\left[\begin{array}{ccc|c} 2 & 1 & -1 & 1 \\ 0 & 3 & -1 & 3 \\ 0 & 0 & 4 & 12 \end{array}\right] \longrightarrow \left[\begin{array}{ccc|c} 2 & 1 & 0 & 4 \\ 0 & 3 & 0 & 6 \\ 0 & 0 & 1 & 3 \end{array}\right] \longrightarrow \left[\begin{array}{ccc|c} 1 & 0 & 0 & 1 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 3 \end{array}\right]
```

The left block has become the identity, so no back substitution is left to do: the last column *is* the solution $`(1, 2, 3)`$.

### Inverse matrices and Gauss–Jordan

The **inverse** of a square matrix $`A`$ is the matrix $`A^{-1}`$ that undoes it:

```math
A^{-1}A = I \qquad \text{and} \qquad AA^{-1} = I
```

Not every square matrix has one. An inverse exists exactly when elimination finds $`n`$ pivots, and then $`A\mathbf{x} = \mathbf{b}`$ has the single solution $`\mathbf{x} = A^{-1}\mathbf{b}`$. The inverse of a product comes in reverse order, $`(AB)^{-1} = B^{-1}A^{-1}`$, for the reason that socks go on before shoes and come off after them.

To *compute* an inverse, notice that $`AA^{-1} = I`$ is $`n`$ linear systems at once: column $`j`$ of $`A^{-1}`$ is the solution of $`A\mathbf{x} = \mathbf{e}_j`$, where $`\mathbf{e}_j`$ is column $`j`$ of $`I`$. Gauss–Jordan elimination solves all $`n`$ systems together.

> **Gauss–Jordan inversion.** $`[A \mid I_n] \xrightarrow{\text{RREF}} [I_n \mid A^{-1}]`$ whenever $`A`$ is invertible.

#### Example 5: An inverse by Gauss–Jordan

Find the inverse of

```math
A = \begin{bmatrix} 1 & 2 & 0 \\ 1 & 3 & 1 \\ 0 & 1 & 2 \end{bmatrix}
```

Put $`I`$ beside $`A`$ and eliminate downward: subtract row 1 from row 2, then the new row 2 from row 3.

```math
\left[\begin{array}{ccc|ccc} 1 & 2 & 0 & 1 & 0 & 0 \\ 1 & 3 & 1 & 0 & 1 & 0 \\ 0 & 1 & 2 & 0 & 0 & 1 \end{array}\right] \longrightarrow \left[\begin{array}{ccc|ccc} 1 & 2 & 0 & 1 & 0 & 0 \\ 0 & 1 & 1 & -1 & 1 & 0 \\ 0 & 0 & 1 & 1 & -1 & 1 \end{array}\right]
```

All three pivots are $`1`$, so the matrix is invertible. Now eliminate upward: subtract row 3 from row 2, then twice the new row 2 from row 1.

```math
\longrightarrow \left[\begin{array}{ccc|ccc} 1 & 0 & 0 & 5 & -4 & 2 \\ 0 & 1 & 0 & -2 & 2 & -1 \\ 0 & 0 & 1 & 1 & -1 & 1 \end{array}\right], \qquad \text{so} \qquad A^{-1} = \begin{bmatrix} 5 & -4 & 2 \\ -2 & 2 & -1 \\ 1 & -1 & 1 \end{bmatrix}
```

It is always worth a check. The first row of $`A`$ times the columns of $`A^{-1}`$ gives $`5 - 4 = 1`$, then $`-4 + 4 = 0`$, then $`2 - 2 = 0`$: the first row of $`I`$, as it should be.

For a $`2 \times 2`$ matrix the same process, carried out with letters, gives a formula worth knowing by heart:

```math
\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \frac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix} \qquad (ad - bc \neq 0)
```

The number $`ad - bc`$ is the *determinant* of the matrix, the subject of Chapter 4.

## 1.3 Matrix Factorization: $`A = LU`$ and $`PA = LU`$

Elimination is more than a way to solve one system. Looked at as a whole, it *factors* the matrix $`A`$ into two triangular matrices, and that factorization is how linear systems are solved in practice.

### Where $`L`$ and $`U`$ come from

The three steps of Example 3 were three multiplications by elimination matrices, and together they took $`A`$ to the upper-triangular matrix $`U`$:

```math
E_{32}E_{31}E_{21}A = U
```

Each step is easy to undo. Subtracting $`2`$ times row 1 from row 2 is undone by *adding* $`2`$ times row 1 to row 2, so $`E_{21}^{-1}`$ is the identity with $`+\ell_{21}`$ in place of $`-\ell_{21}`$. Undo the three steps in reverse order and $`A`$ comes back:

```math
A = E_{21}^{-1}E_{31}^{-1}E_{32}^{-1}\,U = LU
```

For the matrix of Example 3 the product of the three inverses, and the factorization, are

```math
\underbrace{\begin{bmatrix} 2 & 1 & -1 \\ 4 & 5 & -3 \\ -2 & 5 & 3 \end{bmatrix}}_{A} = \underbrace{\begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ -1 & 2 & 1 \end{bmatrix}}_{L}\ \underbrace{\begin{bmatrix} 2 & 1 & -1 \\ 0 & 3 & -1 \\ 0 & 0 & 4 \end{bmatrix}}_{U}
```

Look at $`L`$. Below its diagonal of ones sit exactly the multipliers $`\ell_{21} = 2`$, $`\ell_{31} = -1`$, $`\ell_{32} = 2`$, each in the position of the entry it eliminated. Nothing had to be computed: elimination writes $`L`$ down as it goes. And $`U`$ carries the pivots $`2`$, $`3`$, $`4`$ on its diagonal.

> **Factorization (A = LU).** When no row exchanges are needed, forward elimination factors $`A`$ into a unit lower-triangular multiplier matrix $`L`$ and an upper-triangular pivot matrix $`U`$:
>
> ```math
> A = LU \quad \text{(with pivoting: } PA = LU\text{)}
> ```

![Three squares: a full matrix A equals a lower-triangular matrix L, with ones on its diagonal, times an upper-triangular matrix U, with the pivots on its diagonal.](../figures/la-lu-shapes.svg)

*Figure. The shape of A = LU. Elimination records its multipliers below the diagonal of L, whose diagonal is all ones, and leaves the pivots on the diagonal of U.*

It is a small miracle that the multipliers drop into $`L`$ untouched, and it happens only in this order. The product in the *forward* order, $`E_{32}E_{31}E_{21} = L^{-1}`$, is messier:

```math
E_{32}E_{31}E_{21} = \begin{bmatrix} 1 & 0 & 0 \\ -2 & 1 & 0 \\ 5 & -2 & 1 \end{bmatrix}
```

The $`5`$ in the corner is not a multiplier. It appears because row 3 was changed by a row 2 that had itself already been changed by row 1. This is why we keep $`L`$ and never $`L^{-1}`$.

### Solving with $`L`$ and $`U`$

Solving $`A\mathbf{x} = \mathbf{b}`$ then splits into two fast triangular solves: $`L\mathbf{c} = \mathbf{b}`$ (forward substitution) followed by $`U\mathbf{x} = \mathbf{c}`$ (back substitution). The reason is one line: if $`U\mathbf{x} = \mathbf{c}`$ and $`L\mathbf{c} = \mathbf{b}`$, then $`A\mathbf{x} = L(U\mathbf{x}) = L\mathbf{c} = \mathbf{b}`$.

#### Example 6: Two right-hand sides, one factorization

With $`L`$ and $`U`$ as above, solve $`A\mathbf{x} = \mathbf{b}`$ for $`\mathbf{b} = (1, 5, 17)`$ and again for $`\mathbf{b} = (2, 0, -6)`$.

For $`\mathbf{b} = (1, 5, 17)`$, forward substitution in $`L\mathbf{c} = \mathbf{b}`$ works from the top down: $`c_1 = 1`$; then $`2c_1 + c_2 = 5`$ gives $`c_2 = 3`$; then $`-c_1 + 2c_2 + c_3 = 17`$ gives $`c_3 = 12`$. Back substitution in $`U\mathbf{x} = \mathbf{c}`$ is the bottom-up solve of Example 3, and it gives $`\mathbf{x} = (1, 2, 3)`$ again.

For $`\mathbf{b} = (2, 0, -6)`$ there is no need to eliminate a second time. Forward: $`c_1 = 2`$, then $`c_2 = 0 - 2(2) = -4`$, then $`c_3 = -6 + 2 - 2(-4) = 4`$. Back: $`4z = 4`$ gives $`z = 1`$, then $`3y - 1 = -4`$ gives $`y = -1`$, then $`2x - 1 - 1 = 2`$ gives $`x = 2`$. So $`\mathbf{x} = (2, -1, 1)`$.

This is the practical point of the factorization. For an $`n \times n`$ matrix, elimination costs about $`n^3/3`$ multiplications, while each triangular solve costs only about $`n^2/2`$. For $`n = 1000`$ that is a third of a billion against half a million. Factor once, and every further right-hand side is nearly free.

### Row exchanges: $`PA = LU`$

When a zero appears in a pivot position and a nonzero entry lies below it, rows must be exchanged. An exchange of rows is multiplication by a **permutation matrix** $`P`$: the identity matrix with its rows reordered. A permutation matrix is undone by its transpose, $`P^{-1} = P^T`$.

If we do all the row exchanges first, the reordered matrix $`PA`$ needs none, and it factors as before:

```math
PA = LU
```

Every invertible matrix has a factorization of this form. Here is the smallest example.

```math
A = \begin{bmatrix} 0 & 2 \\ 3 & -1 \end{bmatrix}, \qquad P = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}, \qquad PA = \begin{bmatrix} 3 & -1 \\ 0 & 2 \end{bmatrix}
```

After the exchange $`PA`$ is already upper triangular, so $`L = I`$ and $`U = PA`$. The worked example for this chapter carries out $`PA = LU`$ on a $`3 \times 3`$ matrix.

Two refinements are worth a sentence each. Dividing each row of $`U`$ by its pivot splits off a diagonal matrix $`D`$ of pivots, giving the more symmetric form $`A = LDU`$ with ones on both triangular diagonals. And when $`A`$ is itself symmetric, the two triangular factors turn out to be transposes of each other: $`A = LDL^T`$.

### A warning from the computer

On paper, with exact fractions, elimination never lies. A computer keeps only about sixteen significant digits, and two things can go wrong.

The first is curable. A pivot that is tiny, though not zero, produces enormous multipliers, and they magnify the rounding errors already present. The cure is **partial pivoting**: at each step exchange rows to bring the *largest* available entry of the column into the pivot position, even when the entry already there is not zero. Every serious program does this, which is why computed factorizations are $`PA = LU`$ rather than $`A = LU`$.

The second is built into the matrix. Some matrices are **ill-conditioned**: their columns are so nearly dependent that a tiny change in $`\mathbf{b}`$ produces a huge change in $`\mathbf{x}`$, and no method can help. The standard example is the **Hilbert matrix**, with entries $`1/(i + j - 1)`$:

```math
H_3 = \begin{bmatrix} 1 & \tfrac{1}{2} & \tfrac{1}{3} \\ \tfrac{1}{2} & \tfrac{1}{3} & \tfrac{1}{4} \\ \tfrac{1}{3} & \tfrac{1}{4} & \tfrac{1}{5} \end{bmatrix}
```

Every Hilbert matrix is invertible, but the **condition number**, which measures how much errors can be magnified, grows explosively with the size: about $`5 \times 10^2`$ for $`H_3`$, about $`1.6 \times 10^{13}`$ for $`H_{10}`$, and past $`10^{16}`$ by $`H_{12}`$, at which point sixteen-digit arithmetic can lose every correct digit. *(Explore $`A = LU`$ and Hilbert matrix conditioning in **Lab 1**.)*
