# Chapter 1 Solutions

## Section 1.1: Row Picture vs. Column Picture

### Exercise 1

**The row picture.** Each equation describes a line in the $`xy`$-plane.

The line $`x + y = 5`$ passes through $`(5, 0)`$ and $`(0, 5)`$. The line $`x - y = 1`$ passes through $`(1, 0)`$ and $`(0, -1)`$. The two lines have different slopes, so they cross at exactly one point, and that point is the solution.

**The column picture.** Collect the coefficients of $`x`$ into one column and the coefficients of $`y`$ into another:

```math
x\begin{bmatrix} 1 \\ 1 \end{bmatrix} + y\begin{bmatrix} 1 \\ -1 \end{bmatrix} = \begin{bmatrix} 5 \\ 1 \end{bmatrix}
```

Now the question is different: which combination of the two column vectors produces the vector $`(5, 1)`$?

**Solve.** Add the two equations, which eliminates $`y`$:

```math
2x = 6 \qquad\Longrightarrow\qquad x = 3
```

Then the first equation gives

```math
y = 5 - 3 = 2
```

**Check in both pictures.** The point $`(3, 2)`$ lies on both lines, since $`3 + 2 = 5`$ and $`3 - 2 = 1`$. And three copies of the first column plus two of the second give the right-hand side:

```math
3\begin{bmatrix} 1 \\ 1 \end{bmatrix} + 2\begin{bmatrix} 1 \\ -1 \end{bmatrix} = \begin{bmatrix} 3 + 2 \\ 3 - 2 \end{bmatrix} = \begin{bmatrix} 5 \\ 1 \end{bmatrix}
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

### Exercise 3

**By rows.** Each entry of $`A\mathbf{x}`$ is the dot product of one row of $`A`$ with $`\mathbf{x}`$:

```math
\begin{aligned}
\text{row 1:} &\quad (2)(1) + (-1)(2) + (0)(-1) = 0 \\
\text{row 2:} &\quad (1)(1) + (3)(2) + (4)(-1) = 3
\end{aligned}
```

So

```math
A\mathbf{x} = \begin{bmatrix} 0 \\ 3 \end{bmatrix}
```

**By columns.** The same product is a combination of the three columns of $`A`$, with the entries of $`\mathbf{x}`$ as the weights:

```math
A\mathbf{x} = 1\begin{bmatrix} 2 \\ 1 \end{bmatrix} + 2\begin{bmatrix} -1 \\ 3 \end{bmatrix} - 1\begin{bmatrix} 0 \\ 4 \end{bmatrix}
```

Add the three vectors, one component at a time:

```math
A\mathbf{x} = \begin{bmatrix} 2 - 2 - 0 \\ 1 + 6 - 4 \end{bmatrix} = \begin{bmatrix} 0 \\ 3 \end{bmatrix}
```

The two methods do the same six multiplications in a different order, so they must agree.

### Exercise 4

**Which right-hand sides are reachable.** In the column picture, $`A\mathbf{x}`$ is a combination of the two columns:

```math
A\mathbf{x} = x_1\begin{bmatrix} 1 \\ 2 \end{bmatrix} + x_2\begin{bmatrix} 2 \\ 4 \end{bmatrix}
```

The second column is twice the first, so this is

```math
A\mathbf{x} = (x_1 + 2x_2)\begin{bmatrix} 1 \\ 2 \end{bmatrix}
```

Every combination is a multiple of $`(1, 2)`$. So $`A\mathbf{x} = \mathbf{b}`$ is solvable exactly when $`\mathbf{b}`$ is a multiple of $`(1, 2)`$, that is, when $`b_2 = 2b_1`$.

**Geometrically.** The reachable vectors form the line through the origin in the direction $`(1, 2)`$. Two columns usually reach the whole plane, but these two point in the same direction, so they reach only a line.

**For $`\mathbf{b} = (3, 6)`$.** This is $`3`$ times $`(1, 2)`$, so it is on the line. The system reduces to the single equation

```math
x_1 + 2x_2 = 3
```

which has **infinitely many solutions**: choose $`x_2 = t`$ freely and take $`x_1 = 3 - 2t`$.

**For $`\mathbf{b} = (3, 5)`$.** Here $`b_2 \neq 2b_1`$, so $`\mathbf{b}`$ is off the line, and there is **no solution**.

In the row picture the two cases look like this: the lines $`x_1 + 2x_2 = 3`$ and $`2x_1 + 4x_2 = 6`$ are the same line, while $`x_1 + 2x_2 = 3`$ and $`2x_1 + 4x_2 = 5`$ are parallel and never meet.

### Exercise 5

Eliminate $`x`$ first. Subtract $`2`$ times the first equation from the second:

```math
\begin{aligned}
(c - 4)\,y &= 6 - 6 \\
(c - 4)\,y &= 0
\end{aligned}
```

Everything depends on whether $`c - 4`$ is zero.

**(a)** If $`c \neq 4`$, divide by $`c - 4`$ to get $`y = 0`$. Then the first equation gives $`x = 3`$. There is **exactly one solution**,

```math
(x, y) = (3, 0)
```

and it is the same for every such $`c`$.

**(b)** If $`c = 4`$, the equation $`(c - 4)\,y = 0`$ becomes $`0 = 0`$, which says nothing. The second equation is just twice the first. Any $`y = t`$ is allowed, with $`x = 3 - 2t`$, so there are **infinitely many solutions**. The two lines coincide.

**(c)** With $`c = 4`$ and the right-hand side $`7`$, the same elimination step gives

```math
0\cdot y = 7 - 6 = 1
```

which is impossible. There is **no solution**. The lines $`x + 2y = 3`$ and $`2x + 4y = 7`$ are parallel.

### Exercise 6

**Set up.** Let $`a`$ be the number of scoops of feed A and $`b`$ the number of scoops of feed B. Each scoop of A contributes the vector $`(2, 1)`$ of protein and fat, and each scoop of B contributes $`(1, 3)`$. The target is $`(8, 9)`$:

```math
a\begin{bmatrix} 2 \\ 1 \end{bmatrix} + b\begin{bmatrix} 1 \\ 3 \end{bmatrix} = \begin{bmatrix} 8 \\ 9 \end{bmatrix}
```

This is the column picture: find the combination of the two feed vectors that hits the target.

**The two equations.** Reading across the rows, the first is the protein and the second is the fat:

```math
\begin{aligned}
2a + b &= 8 \\
a + 3b &= 9
\end{aligned}
```

**Solve.** From the first equation, $`b = 8 - 2a`$. Substitute into the second:

```math
\begin{aligned}
a + 3(8 - 2a) &= 9 \\
24 - 5a &= 9 \\
a &= 3
\end{aligned}
```

Then $`b = 8 - 2(3) = 2`$.

**Answer.** Use $`3`$ scoops of feed A and $`2`$ scoops of feed B.

**Check.** Protein: $`2(3) + 1(2) = 8`$. Fat: $`1(3) + 3(2) = 9`$.

## Section 1.2: Gaussian Elimination, REF & RREF

### Exercise 7

**Clear the first column.** The first pivot is the coefficient $`1`$ of $`x`$ in the first equation. The multipliers are

```math
\ell_{21} = \frac{2}{1} = 2 \qquad\text{and}\qquad \ell_{31} = \frac{3}{1} = 3
```

Subtract $`2`$ times equation 1 from equation 2, and $`3`$ times equation 1 from equation 3:

```math
\begin{aligned}
x + 2y + z &= 8 \\
y + z &= 5 \\
-5y - 4z &= -22
\end{aligned}
```

**Clear the second column.** The second pivot is the coefficient $`1`$ of $`y`$ in the new second equation. The multiplier is

```math
\ell_{32} = \frac{-5}{1} = -5
```

Subtract $`-5`$ times equation 2 from equation 3, which means adding $`5`$ times equation 2:

```math
\begin{aligned}
x + 2y + z &= 8 \\
y + z &= 5 \\
z &= 3
\end{aligned}
```

The third pivot is the coefficient $`1`$ of $`z`$.

**Back substitution.** Work from the last equation up:

```math
\begin{aligned}
z &= 3 \\
y &= 5 - z = 2 \\
x &= 8 - 2y - z = 8 - 4 - 3 = 1
\end{aligned}
```

**Answer.** The solution is $`(x, y, z) = (1, 2, 3)`$. The pivots are $`1, 1, 1`$ and the multipliers are $`2, 3, -5`$.

**Check.** In the third original equation, $`3(1) + 2 - 3 = 2`$.

### Exercise 8

**(a)** *Curable.* The first equation has no $`x`$, so there is a zero where the first pivot should be. But the second equation does contain $`x`$. Exchange the two equations:

```math
\begin{aligned}
3x + y &= 5 \\
2y &= 4
\end{aligned}
```

Now the system is already triangular, with pivots $`3`$ and $`2`$. Back substitution gives

```math
y = 2 \qquad\text{and}\qquad x = \frac{5 - 2}{3} = 1
```

There is exactly one solution, $`(1, 2)`$.

**(b)** *Permanent, with no solution.* Subtract $`2`$ times the first equation from the second:

```math
0 = 7 - 6 = 1
```

The second pivot position holds a zero, and there is no equation below to exchange with. The equation $`0 = 1`$ is impossible, so the system has **no solution**.

**(c)** *Permanent, with infinitely many solutions.* The same step now gives

```math
0 = 6 - 6 = 0
```

Again there is no second pivot, but this time the leftover equation is true. The second equation was twice the first and carries no new information. Choose $`y = t`$ freely; then

```math
x = 3 - 2t
```

There are **infinitely many solutions**.

In (b) and (c) the matrix is the same and it is singular. Whether a singular system has no solution or infinitely many depends on the right-hand side.

### Exercise 9

**(a)** An elimination matrix is the identity matrix with one extra entry: the negative of the multiplier, in the position that is being cleared.

```math
E_{21} = \begin{bmatrix} 1 & 0 & 0 \\ -3 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}
\qquad
E_{32} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & -2 & 1 \end{bmatrix}
```

**(b)** Apply $`E_{21}`$ first. It subtracts $`3`$ times row 1 from row 2:

```math
E_{21}A = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 2 & 2 \\ 0 & 4 & 5 \end{bmatrix}
```

Then apply $`E_{32}`$. It subtracts $`2`$ times the new row 2 from row 3:

```math
E_{32}E_{21}A = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 2 & 2 \\ 0 & 0 & 1 \end{bmatrix}
```

Every entry below the diagonal is zero, so the result is upper triangular.

**(c)** Multiply the two elimination matrices. The product $`E_{32}E_{21}`$ applies the row operation of $`E_{32}`$ to the matrix $`E_{21}`$, so its third row is row 3 of $`E_{21}`$ minus $`2`$ times row 2 of $`E_{21}`$:

```math
\begin{bmatrix} 0 & 0 & 1 \end{bmatrix} - 2\begin{bmatrix} -3 & 1 & 0 \end{bmatrix} = \begin{bmatrix} 6 & -2 & 1 \end{bmatrix}
```

The first two rows are unchanged:

```math
E = E_{32}E_{21} = \begin{bmatrix} 1 & 0 & 0 \\ -3 & 1 & 0 \\ 6 & -2 & 1 \end{bmatrix}
```

The entry $`6`$ in the lower left corner is not a multiplier. It is the product $`(-2)(-3)`$, and it appears because row 3 received a multiple of a row that had already been changed.

**Looking ahead.** The inverse of $`E`$ is tidier. It holds the multipliers $`3`$ and $`2`$ and nothing else:

```math
E^{-1} = \begin{bmatrix} 1 & 0 & 0 \\ 3 & 1 & 0 \\ 0 & 2 & 1 \end{bmatrix}
```

That matrix is the $`L`$ of Section 1.3.

### Exercise 10

Recall the rules. In **row echelon form**, any zero rows are at the bottom, and each pivot lies to the right of the pivot in the row above. **Reduced** row echelon form asks for two more things: every pivot equals $`1`$, and every other entry in a pivot column is $`0`$.

**(a)** *Reduced row echelon form.* The pivots are the $`1`$ in column 1 and the $`1`$ in column 3. They step down to the right, the zero row is at the bottom, and each pivot is the only nonzero entry in its column.

**(b)** *Row echelon form, but not reduced.* The pivots are the $`2`$ and the $`5`$, which step down to the right, and the zero row is at the bottom. But the pivots are not $`1`$, and the entry $`3`$ above the pivot $`5`$ is not zero.

**(c)** *Neither.* The zero row sits above a nonzero row. Exchanging rows 2 and 3 would put it in reduced row echelon form.

**(d)** *Neither.* The pivot of row 1 is in column 2, and the pivot of row 2 is in column 1, to its left. The pivots step the wrong way. Exchanging the two rows would put it in reduced row echelon form.

### Exercise 11

**The augmented matrix.**

```math
\left[\begin{array}{ccc|c} 1 & 2 & -1 & 1 \\ 2 & 4 & 1 & 5 \end{array}\right]
```

**Clear below the first pivot.** Subtract $`2`$ times row 1 from row 2:

```math
\left[\begin{array}{ccc|c} 1 & 2 & -1 & 1 \\ 0 & 0 & 3 & 3 \end{array}\right]
```

The second column has no pivot. The second pivot is the $`3`$ in the third column.

**Make the pivot $`1`$.** Divide row 2 by $`3`$:

```math
\left[\begin{array}{ccc|c} 1 & 2 & -1 & 1 \\ 0 & 0 & 1 & 1 \end{array}\right]
```

**Clear above the second pivot.** Add row 2 to row 1:

```math
\left[\begin{array}{ccc|c} 1 & 2 & 0 & 2 \\ 0 & 0 & 1 & 1 \end{array}\right]
```

This is the reduced row echelon form.

**Read off the solutions.** The pivot columns belong to $`x`$ and $`z`$, so those are the pivot variables. The variable $`y`$ has no pivot, so it is free. The two rows say

```math
\begin{aligned}
x + 2y &= 2 \\
z &= 1
\end{aligned}
```

Let $`y = t`$ be any number. Then $`x = 2 - 2t`$ and $`z = 1`$:

```math
\begin{bmatrix} x \\ y \\ z \end{bmatrix} = \begin{bmatrix} 2 \\ 0 \\ 1 \end{bmatrix} + t\begin{bmatrix} -2 \\ 1 \\ 0 \end{bmatrix}
```

There are infinitely many solutions. They form a line in space, the line where the two planes meet.

### Exercise 12

Gauss–Jordan elimination applies row operations to the block matrix $`[\,A \mid I\,]`$ until the left half becomes $`I`$. The right half is then $`A^{-1}`$.

**Start.**

```math
\left[\begin{array}{ccc|ccc} 1 & 1 & 0 & 1 & 0 & 0 \\ 1 & 2 & 1 & 0 & 1 & 0 \\ 0 & 1 & 2 & 0 & 0 & 1 \end{array}\right]
```

**Clear below the first pivot.** Subtract row 1 from row 2:

```math
\left[\begin{array}{ccc|ccc} 1 & 1 & 0 & 1 & 0 & 0 \\ 0 & 1 & 1 & -1 & 1 & 0 \\ 0 & 1 & 2 & 0 & 0 & 1 \end{array}\right]
```

**Clear below the second pivot.** Subtract row 2 from row 3:

```math
\left[\begin{array}{ccc|ccc} 1 & 1 & 0 & 1 & 0 & 0 \\ 0 & 1 & 1 & -1 & 1 & 0 \\ 0 & 0 & 1 & 1 & -1 & 1 \end{array}\right]
```

The left half is now upper triangular, with pivots $`1, 1, 1`$. Continue upward.

**Clear above the third pivot.** Subtract row 3 from row 2:

```math
\left[\begin{array}{ccc|ccc} 1 & 1 & 0 & 1 & 0 & 0 \\ 0 & 1 & 0 & -2 & 2 & -1 \\ 0 & 0 & 1 & 1 & -1 & 1 \end{array}\right]
```

**Clear above the second pivot.** Subtract row 2 from row 1:

```math
\left[\begin{array}{ccc|ccc} 1 & 0 & 0 & 3 & -2 & 1 \\ 0 & 1 & 0 & -2 & 2 & -1 \\ 0 & 0 & 1 & 1 & -1 & 1 \end{array}\right]
```

**The inverse.** The left half is the identity, so the right half is the inverse:

```math
A^{-1} = \begin{bmatrix} 3 & -2 & 1 \\ -2 & 2 & -1 \\ 1 & -1 & 1 \end{bmatrix}
```

**Check.** Multiply $`A`$ by this matrix. The first row of the product is row 1 of $`A`$, which is $`(1, 1, 0)`$, times each column of $`A^{-1}`$:

```math
\begin{aligned}
(1)(3) + (1)(-2) + (0)(1) &= 1 \\
(1)(-2) + (1)(2) + (0)(-1) &= 0 \\
(1)(1) + (1)(-1) + (0)(1) &= 0
\end{aligned}
```

That is the first row of the identity. The other two rows work out the same way, so $`AA^{-1} = I`$.

### Exercise 13

**(a)** *False.* A counterexample is

```math
\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}
```

Both diagonal entries are zero, yet the matrix is invertible: exchanging its rows gives the identity, and it is its own inverse. A zero in a pivot position is cured by a row exchange. What makes a matrix singular is a missing pivot after exchanges, not a zero on the diagonal.

**(b)** *True.* Suppose $`\mathbf{x}`$ and $`\mathbf{y}`$ are two different solutions of $`A\mathbf{x} = \mathbf{b}`$. For any number $`t`$, take the point

```math
\mathbf{z} = \mathbf{x} + t\,(\mathbf{y} - \mathbf{x})
```

on the line through them. It is a solution too:

```math
A\mathbf{z} = A\mathbf{x} + t\,(A\mathbf{y} - A\mathbf{x}) = \mathbf{b} + t\,(\mathbf{b} - \mathbf{b}) = \mathbf{b}
```

Different values of $`t`$ give different points, so there are infinitely many solutions.

**(c)** *False.* The step can be undone by subtracting the same multiple again. So any numbers that satisfy the old pair of equations satisfy the new pair, and the other way round. The two systems have exactly the same solutions. This is why elimination is allowed in the first place.

**(d)** *True.* Each equation can supply at most one pivot, so there are fewer pivots than unknowns, and at least one unknown is a free variable. If the system has any solution at all, the free variable can take any value, which gives infinitely many solutions. Otherwise there are none. Exactly one is impossible.

### Exercise 14

**Turn each point into an equation.** The parabola must give the right height at each of the three values of $`t`$:

```math
\begin{aligned}
t = 0: &\qquad a = 1 \\
t = 1: &\qquad a + b + c = 2 \\
t = 2: &\qquad a + 2b + 4c = 7
\end{aligned}
```

These are three linear equations in the unknowns $`a`$, $`b`$ and $`c`$. The unknowns are the coefficients, not $`t`$.

**Use $`a = 1`$.** Substituting it into the other two equations leaves

```math
\begin{aligned}
b + c &= 1 \\
2b + 4c &= 6
\end{aligned}
```

**Eliminate $`b`$.** Subtract $`2`$ times the first of these from the second:

```math
2c = 4 \qquad\Longrightarrow\qquad c = 2
```

Then $`b = 1 - c = -1`$.

**The parabola.**

```math
y = 1 - t + 2t^2
```

**Check.** At $`t = 1`$ the height is $`1 - 1 + 2 = 2`$, and at $`t = 2`$ it is $`1 - 2 + 8 = 7`$.

## Section 1.3: Matrix Factorization: $`A = LU`$ and $`PA = LU`$

### Exercise 15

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

### Exercise 16

Run elimination with $`c`$ left as a letter. The first pivot is $`1`$ and the multiplier is $`\ell_{21} = 3`$. Subtract $`3`$ times row 1 from row 2:

```math
\begin{bmatrix} 1 & 2 \\ 3 & c \end{bmatrix}
\;\longrightarrow\;
\begin{bmatrix} 1 & 2 \\ 0 & c - 6 \end{bmatrix}
```

**(a)** The second pivot is $`c - 6`$. It is missing when

```math
c = 6
```

For that value, row 2 of $`A`$ is exactly $`3`$ times row 1, and $`A`$ is singular.

**(b)** When $`c = 8`$ the second pivot is $`8 - 6 = 2`$. The matrix left by elimination is $`U`$, and the multiplier $`3`$ goes into $`L`$:

```math
L = \begin{bmatrix} 1 & 0 \\ 3 & 1 \end{bmatrix}
\qquad\text{and}\qquad
U = \begin{bmatrix} 1 & 2 \\ 0 & 2 \end{bmatrix}
```

**Check.** Multiply the factors:

```math
LU = \begin{bmatrix} 1 & 2 \\ 3(1) + 0 & 3(2) + 2 \end{bmatrix} = \begin{bmatrix} 1 & 2 \\ 3 & 8 \end{bmatrix}
```

### Exercise 17

**Choose the row exchange.** The entry in the first pivot position is $`0`$, but the entry below it is $`1`$. Exchange rows 1 and 2. The permutation matrix that does this is the identity with its first two rows exchanged:

```math
P = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}
\qquad
PA = \begin{bmatrix} 1 & 2 & 1 \\ 0 & 1 & 1 \\ 2 & 7 & 9 \end{bmatrix}
```

**Eliminate on $`PA`$.** The first pivot is $`1`$. Row 2 already has a zero below it, so $`\ell_{21} = 0`$. For row 3 the multiplier is $`\ell_{31} = 2`$. Subtract $`2`$ times row 1 from row 3:

```math
\begin{bmatrix} 1 & 2 & 1 \\ 0 & 1 & 1 \\ 0 & 3 & 7 \end{bmatrix}
```

The second pivot is $`1`$, and the multiplier is $`\ell_{32} = 3`$. Subtract $`3`$ times row 2 from row 3:

```math
U = \begin{bmatrix} 1 & 2 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 4 \end{bmatrix}
```

**Collect the multipliers.**

```math
L = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 2 & 3 & 1 \end{bmatrix}
```

**Check.** The first two rows of $`LU`$ are the first two rows of $`U`$, which match $`PA`$. The third row is $`2`$ times row 1 of $`U`$, plus $`3`$ times row 2, plus row 3:

```math
\begin{aligned}
&2\begin{bmatrix} 1 & 2 & 1 \end{bmatrix} + 3\begin{bmatrix} 0 & 1 & 1 \end{bmatrix} + \begin{bmatrix} 0 & 0 & 4 \end{bmatrix} \\[4pt]
&\qquad= \begin{bmatrix} 2 & 7 & 9 \end{bmatrix}
\end{aligned}
```

which is the third row of $`PA`$. So $`PA = LU`$.

### Exercise 18

With $`A = LU`$, the system $`A\mathbf{x} = \mathbf{b}`$ splits into two triangular systems: first $`L\mathbf{c} = \mathbf{b}`$, then $`U\mathbf{x} = \mathbf{c}`$.

**First right-hand side, $`\mathbf{b} = (5, 18)`$.**

*Forward substitution with $`L`$:*

```math
\begin{aligned}
c_1 &= 5 \\
3(5) + c_2 &= 18 \quad\Longrightarrow\quad c_2 = 3
\end{aligned}
```

*Back substitution with $`U`$:*

```math
\begin{aligned}
3x_2 &= 3 \quad\Longrightarrow\quad x_2 = 1 \\
2x_1 + 1 &= 5 \quad\Longrightarrow\quad x_1 = 2
\end{aligned}
```

So $`\mathbf{x} = (2, 1)`$.

**Second right-hand side, $`\mathbf{b} = (0, -6)`$.**

*Forward substitution with $`L`$:*

```math
\begin{aligned}
c_1 &= 0 \\
3(0) + c_2 &= -6 \quad\Longrightarrow\quad c_2 = -6
\end{aligned}
```

*Back substitution with $`U`$:*

```math
\begin{aligned}
3x_2 &= -6 \quad\Longrightarrow\quad x_2 = -2 \\
2x_1 - 2 &= 0 \quad\Longrightarrow\quad x_1 = 1
\end{aligned}
```

So $`\mathbf{x} = (1, -2)`$.

**Why this is cheaper.** The expensive part of solving a system is the elimination on the matrix, which takes about $`\frac{1}{3}n^3`$ multiplications for an $`n \times n`$ matrix. That work is stored in $`L`$ and $`U`$ and never has to be repeated. Each new right-hand side then costs only two triangular solves, about $`n^2`$ multiplications. For $`n = 1000`$ that is about a million operations in place of several hundred million.

### Exercise 19

**Multiply the student's factors.**

```math
LU = \begin{bmatrix} 1 & 0 \\ -3 & 1 \end{bmatrix}\begin{bmatrix} 1 & 2 \\ 0 & -2 \end{bmatrix}
= \begin{bmatrix} 1 & 2 \\ -3 & -8 \end{bmatrix}
```

The second row is $`(-3, -8)`$, not $`(3, 4)`$. So $`LU \neq A`$.

**What went wrong.** The elimination step is correct: subtracting $`3`$ times row 1 from row 2 gives the $`U`$ that the student wrote. The mistake is the sign in $`L`$.

The matrix that performs the step is the elimination matrix

```math
E = \begin{bmatrix} 1 & 0 \\ -3 & 1 \end{bmatrix}
```

which does contain $`-3`$, and $`EA = U`$. But $`L`$ is not $`E`$. It is the inverse of $`E`$, the matrix that undoes the step by adding $`3`$ times row 1 back. So $`L`$ holds the multiplier itself, with its own sign:

```math
L = E^{-1} = \begin{bmatrix} 1 & 0 \\ 3 & 1 \end{bmatrix}
```

**Check.**

```math
LU = \begin{bmatrix} 1 & 0 \\ 3 & 1 \end{bmatrix}\begin{bmatrix} 1 & 2 \\ 0 & -2 \end{bmatrix}
= \begin{bmatrix} 1 & 2 \\ 3 & 6 - 2 \end{bmatrix}
= \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}
```

### Exercise 20

**The first system.** Subtract the first equation from the second:

```math
0.01\,y = 0.01 \qquad\Longrightarrow\qquad y = 1
```

Then $`x = 2 - y = 1`$. The solution is $`(1, 1)`$.

**The second system.** The same step, with $`2.02`$ on the right, gives

```math
0.01\,y = 0.02 \qquad\Longrightarrow\qquad y = 2
```

Then $`x = 2 - y = 0`$. The solution is $`(0, 2)`$.

**What this shows.** One number on the right-hand side changed by $`0.01`$, which is half of one percent. The solution jumped from $`(1, 1)`$ to $`(0, 2)`$: each unknown changed by a whole unit.

The reason is visible in the row picture. The lines $`x + y = 2`$ and $`x + 1.01\,y = 2.01`$ are almost parallel. When two nearly parallel lines are shifted slightly, the point where they cross slides a long way.

A system like this is called **ill-conditioned**. Its matrix is close to a singular one: the second pivot is only $`0.01`$. Small errors in the data, or small rounding errors inside a computer, turn into large errors in the answer. No method of solution can repair that, because the trouble is in the problem itself.
