# Chapter 2: Vector Spaces, Basis & The Four Fundamental Subspaces

**Course:** Open-Source Linear Algebra (Math B6E — Strang Sequence)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** CC BY 4.0

---

## 2.1 Vector Spaces, Subspaces, Span, Independence & Basis

Chapter 1 ended with two questions about a matrix $`A`$: for which right-hand sides $`\mathbf{b}`$ can $`A\mathbf{x} = \mathbf{b}`$ be solved, and how many solutions are there? The answers are sets of vectors, and they are never arbitrary sets. They are *subspaces*. This chapter builds the language for describing them, and then uses it to answer both questions completely.

### Vector spaces

The space $`\mathbb{R}^n`$ consists of all column vectors with $`n`$ real components. Two operations are defined on it, adding two vectors and multiplying a vector by a number, and together they produce the linear combinations $`c\mathbf{v} + d\mathbf{w}`$ of Chapter 1.

A **vector space** is any collection of objects that can be added to each other and multiplied by numbers, in such a way that the usual rules of arithmetic hold ($`\mathbf{v} + \mathbf{w} = \mathbf{w} + \mathbf{v}`$, $`c(\mathbf{v} + \mathbf{w}) = c\mathbf{v} + c\mathbf{w}`$, and six more like them) and every linear combination of members of the collection is again a member. The objects are then called vectors, whatever they are. Besides $`\mathbb{R}^n`$ itself, here are four examples.

* All $`2 \times 2`$ matrices, added entry by entry.

* All polynomials $`a + bt + ct^2`$ of degree at most two.

* All real-valued functions $`f(t)`$, with $`(f + g)(t) = f(t) + g(t)`$.

* The zero vector by itself, the smallest vector space there is.

A "vector" need not be a column of numbers. What matters is that linear combinations make sense.

### Subspaces

> **Definition (Subspace).** A subset $`W \subseteq V`$ is a **subspace** if it contains $`\mathbf{0}`$ and is closed under vector addition and scalar multiplication.

In other words, every linear combination of vectors in $`W`$ is again in $`W`$. A subspace is a vector space in its own right, living inside the larger one.

The subspaces of $`\mathbb{R}^3`$ can be listed completely: the zero vector alone; any line through the origin; any plane through the origin; and all of $`\mathbb{R}^3`$. There are no others.

#### Example 1: Three subsets of $`\mathbb{R}^3`$, one subspace

*The plane $`x + y + z = 0`$ is a subspace.* It contains $`(0, 0, 0)`$. If the components of $`\mathbf{v}`$ add to zero and so do those of $`\mathbf{w}`$, then so do the components of $`\mathbf{v} + \mathbf{w}`$ and of $`c\mathbf{v}`$.

*The plane $`x + y + z = 1`$ is not.* It misses the origin. And it is not closed under addition: the components of a sum of two of its vectors add to $`2`$.

*The set of vectors with $`x \ge 0`$, $`y \ge 0`$, $`z \ge 0`$ is not.* It contains the origin and is closed under addition, but multiplying $`(1, 1, 1)`$ by $`-1`$ leaves the set.

### Span and the column space

The **span** of the vectors $`\mathbf{v}_1, \dots, \mathbf{v}_k`$ is the set of all their linear combinations $`c_1\mathbf{v}_1 + \dots + c_k\mathbf{v}_k`$.

The span of any list of vectors is a subspace, because a combination of combinations is still a combination. It is the smallest subspace that contains those vectors. If their span is all of $`W`$, we say the vectors **span** $`W`$.

Two subspaces come with every $`m \times n`$ matrix $`A`$ straight away.

The **column space** $`\text{Col}(A)`$ is the span of the columns of $`A`$: all the vectors $`A\mathbf{x}`$. It is a subspace of $`\mathbb{R}^m`$, and it restates the criterion of Chapter 1: $`A\mathbf{x} = \mathbf{b}`$ can be solved exactly when $`\mathbf{b}`$ is in $`\text{Col}(A)`$.

The **null space** $`\text{Null}(A)`$ is the set of all solutions of $`A\mathbf{x} = \mathbf{0}`$. It is a subspace of $`\mathbb{R}^n`$: if $`A\mathbf{x} = \mathbf{0}`$ and $`A\mathbf{y} = \mathbf{0}`$, then $`A(c\mathbf{x} + d\mathbf{y}) = cA\mathbf{x} + dA\mathbf{y} = \mathbf{0}`$. The solutions of $`A\mathbf{x} = \mathbf{b}`$ with $`\mathbf{b} \neq \mathbf{0}`$ do *not* form a subspace, for the reason seen in Example 1: the zero vector is not among them.

### Linear independence

A list of vectors is independent when none of them is redundant.

> **Definition (Linear independence).** The vectors $`\mathbf{v}_1, \dots, \mathbf{v}_k`$ are **linearly independent** if the only combination of them that gives the zero vector is the trivial one:
>
> ```math
> c_1\mathbf{v}_1 + \dots + c_k\mathbf{v}_k = \mathbf{0} \implies c_1 = \dots = c_k = 0
> ```

Otherwise the vectors are **dependent**: some combination with coefficients not all zero gives $`\mathbf{0}`$, and then at least one of the vectors is a combination of the others.

Put the vectors into the columns of a matrix $`A`$ and the definition becomes a statement about a linear system. The columns of $`A`$ are independent exactly when $`A\mathbf{x} = \mathbf{0}`$ has only the solution $`\mathbf{x} = \mathbf{0}`$; that is, when $`\text{Null}(A)`$ contains only the zero vector; that is, when elimination finds a pivot in every column.

One consequence is immediate. A matrix with more columns than rows cannot have a pivot in every column, so **any $`n`$ vectors in $`\mathbb{R}^m`$ with $`n \gt m`$ are dependent.**

#### Example 2: Four vectors in $`\mathbb{R}^3`$

Take the four columns of

```math
A = \begin{bmatrix} 1 & 3 & 1 & 2 \\ 2 & 6 & 4 & 8 \\ 1 & 3 & 3 & 6 \end{bmatrix}
```

Four vectors in $`\mathbb{R}^3`$ must be dependent, and here the dependencies can be seen by eye: the second column is $`3`$ times the first, and the fourth is $`2`$ times the third. In symbols, $`3\mathbf{a}_1 - \mathbf{a}_2 = \mathbf{0}`$ and $`2\mathbf{a}_3 - \mathbf{a}_4 = \mathbf{0}`$.

The first and third columns, $`\mathbf{a}_1 = (1, 2, 1)`$ and $`\mathbf{a}_3 = (1, 4, 3)`$, are independent, since neither is a multiple of the other. Their span is a plane through the origin in $`\mathbb{R}^3`$, and it is the whole column space of $`A`$, because the other two columns add nothing new. This matrix will be the running example of Section 2.2.

### Basis and dimension

> **Definition (Basis and dimension).** A **basis** of a vector space $`V`$ is a linearly independent spanning set: a list of vectors in $`V`$ that is linearly independent and spans $`V`$. Every basis of $`V`$ has the same number of vectors, and that number is the **dimension** $`\dim(V)`$.

A basis has enough vectors to reach everything (it spans) and no more than it needs (it is independent). The payoff is uniqueness: **every vector in $`V`$ is a combination of the basis vectors in exactly one way.** If there were two ways, subtracting one from the other would give a nontrivial combination equal to zero. The coefficients in that one combination are the **coordinates** of the vector with respect to the basis.

That any two bases of the same space have the same number of vectors is a theorem, and the reason is the fact proved above about wide matrices. Suppose $`\mathbf{v}_1, \dots, \mathbf{v}_m`$ is a basis and $`\mathbf{w}_1, \dots, \mathbf{w}_n`$ is a longer list, $`n \gt m`$. Writing each $`\mathbf{w}_j`$ as a combination of the $`\mathbf{v}`$'s gives an $`m \times n`$ matrix of coefficients, which has a nonzero vector in its null space; that vector is a dependency among the $`\mathbf{w}`$'s. So a list longer than a basis is never independent, and two bases cannot differ in length.

Some dimensions to remember:

* $`\dim \mathbb{R}^n = n`$. The standard basis is $`\mathbf{e}_1, \dots, \mathbf{e}_n`$, the columns of the identity matrix.

* A plane through the origin in $`\mathbb{R}^3`$ has dimension $`2`$; a line through the origin has dimension $`1`$.

* The space of $`2 \times 2`$ matrices has dimension $`4`$, and the polynomials of degree at most two have dimension $`3`$, with basis $`1, t, t^2`$.

* The space containing only $`\mathbf{0}`$ has dimension $`0`$.

A space has many bases. The columns of *any* invertible $`n \times n`$ matrix are a basis of $`\mathbb{R}^n`$. What all the bases share is their size.

#### Example 3: A basis for a plane

Find a basis for the plane $`x + y + z = 0`$ of Example 1. Solve for $`x`$ in terms of the other two components, which may be chosen freely: $`x = -y - z`$. Every vector in the plane is then

```math
\begin{bmatrix} x \\ y \\ z \end{bmatrix} = \begin{bmatrix} -y - z \\ y \\ z \end{bmatrix} = y\begin{bmatrix} -1 \\ 1 \\ 0 \end{bmatrix} + z\begin{bmatrix} -1 \\ 0 \\ 1 \end{bmatrix}
```

The two vectors $`(-1, 1, 0)`$ and $`(-1, 0, 1)`$ span the plane, and they are independent, so they are a basis and the plane has dimension $`2`$. They are not the only basis: $`(1, -1, 0)`$ and $`(1, 1, -2)`$ would do as well.

## 2.2 Strang's Four Fundamental Subspaces

Every $`m \times n`$ matrix $`A`$ of rank $`r`$ defines four subspaces—two in $`\mathbb{R}^n`$ and two in $`\mathbb{R}^m`$. The **rank** $`r`$ is the number of pivots that elimination finds. In this section we find all four subspaces for one matrix, and then read off the rules that hold for every matrix.

The matrix is the $`A`$ of Example 2. Subtract $`2`$ times row 1 from row 2, and row 1 from row 3; then subtract the new row 2 from row 3. That gives the echelon form $`U`$. Dividing row 2 by its pivot and subtracting it from row 1 gives the reduced form $`R`$.

```math
A = \begin{bmatrix} 1 & 3 & 1 & 2 \\ 2 & 6 & 4 & 8 \\ 1 & 3 & 3 & 6 \end{bmatrix} \longrightarrow U = \begin{bmatrix} 1 & 3 & 1 & 2 \\ 0 & 0 & 2 & 4 \\ 0 & 0 & 0 & 0 \end{bmatrix} \longrightarrow R = \begin{bmatrix} 1 & 3 & 0 & 0 \\ 0 & 0 & 1 & 2 \\ 0 & 0 & 0 & 0 \end{bmatrix}
```

There are two pivots, so the rank is $`r = 2`$. The pivots are in columns 1 and 3, the **pivot columns**. Columns 2 and 4 have no pivot; they are the **free columns**.

### The null space and its special solutions

Row operations do not change the solutions of $`A\mathbf{x} = \mathbf{0}`$, so we may solve $`R\mathbf{x} = \mathbf{0}`$ instead:

```math
\begin{aligned} x_1 + 3x_2 &= 0 \\ x_3 + 2x_4 &= 0 \end{aligned}
```

The **free variables** $`x_2`$ and $`x_4`$, the ones belonging to the free columns, can be given any values at all. The **pivot variables** $`x_1`$ and $`x_3`$ are then determined. The simplest choices set one free variable to $`1`$ and the others to $`0`$, and each such choice gives a **special solution**:

```math
\mathbf{s}_1 = \begin{bmatrix} -3 \\ 1 \\ 0 \\ 0 \end{bmatrix} \quad (x_2 = 1,\ x_4 = 0), \qquad \mathbf{s}_2 = \begin{bmatrix} 0 \\ 0 \\ -2 \\ 1 \end{bmatrix} \quad (x_2 = 0,\ x_4 = 1)
```

Every solution of $`A\mathbf{x} = \mathbf{0}`$ is the combination $`x_2\mathbf{s}_1 + x_4\mathbf{s}_2`$, and the special solutions are independent (look at their second and fourth components). So they are a basis for $`\text{Null}(A)`$. There is one special solution for each free variable, and that gives the dimension of the null space: $`n - r = 4 - 2 = 2`$.

### The column space and the row space

**The column space.** The pivot columns of the *original* matrix $`A`$ are a basis for $`\text{Col}(A)`$: here $`(1, 2, 1)`$ and $`(1, 4, 3)`$. The free columns are combinations of them, and $`R`$ tells us which: column 2 is $`3`$ times column 1, and column 4 is $`2`$ times column 3.

A warning goes with this rule. Row operations change the column space. Every column of $`R`$ has a zero in its last component, and the columns of $`A`$ do not, so the pivot columns of $`R`$ are *not* a basis for $`\text{Col}(A)`$. What row operations preserve is the pattern of dependencies among the columns: $`A\mathbf{x} = \mathbf{0}`$ exactly when $`R\mathbf{x} = \mathbf{0}`$. So $`R`$ tells us *which* columns to take, and we take them from $`A`$.

**The row space.** The row space $`\text{Row}(A) = \text{Col}(A^T)`$ is the span of the rows of $`A`$, a subspace of $`\mathbb{R}^n`$. Here the situation is the opposite. A row operation replaces a row by a combination of rows, and it can be undone, so it does not change the row space at all. The nonzero rows of $`R`$, namely $`(1, 3, 0, 0)`$ and $`(0, 0, 1, 2)`$, are therefore a basis for $`\text{Row}(A)`$.

Both spaces have dimension $`r`$, the number of pivots. This is one of the remarkable facts of the subject: **the number of independent rows of a matrix always equals the number of independent columns.**

### The left null space

The fourth subspace is the null space of the transpose, $`\text{Null}(A^T)`$: all vectors $`\mathbf{y}`$ in $`\mathbb{R}^m`$ with $`A^T\mathbf{y} = \mathbf{0}`$. Transposing that equation gives $`\mathbf{y}^T A = \mathbf{0}^T`$, with $`\mathbf{y}`$ on the *left* of $`A`$, which explains the name. Such a $`\mathbf{y}`$ is a set of coefficients for which the combination of the *rows* of $`A`$ is the zero row.

Elimination has already found one. The zero row of $`U`$ was produced as

```math
(\text{row 3} - \text{row 1}) - (\text{row 2} - 2\,\text{row 1}) = \text{row 1} - \text{row 2} + \text{row 3} = \mathbf{0}^T
```

so $`\mathbf{y} = (1, -1, 1)`$ is in the left null space. Since $`A^T`$ has $`m`$ columns and the same rank $`r`$, its null space has dimension $`m - r = 3 - 2 = 1`$, and this one vector is a basis.

### The big picture

| Subspace | Ambient Space | Dimension | How to Find a Basis |
|---|---|---|---|
| **Row Space** $`\text{Row}(A) = \text{Col}(A^T)`$ | $`\mathbb{R}^n`$ | $`r`$ | Nonzero rows of $`\text{RREF}(A)`$ |
| **Null Space** $`\text{Null}(A)`$ | $`\mathbb{R}^n`$ | $`n - r`$ | Special solutions (one per free variable) |
| **Column Space** $`\text{Col}(A)`$ | $`\mathbb{R}^m`$ | $`r`$ | Pivot columns of the **original** $`A`$ |
| **Left Null Space** $`\text{Null}(A^T)`$ | $`\mathbb{R}^m`$ | $`m - r`$ | Special solutions of $`A^T\mathbf{y} = \mathbf{0}`$ |

> **Theorem (Rank–Nullity).** For an $`m \times n`$ matrix $`A`$ of rank $`r`$, the dimensions of the column space and the null space add up to the number of columns:
>
> ```math
> \dim(\text{Col}(A)) + \dim(\text{Null}(A)) = r + (n - r) = n
> ```
>
> Applied to $`A^T`$, the same count gives $`\dim(\text{Row}(A)) + \dim(\text{Null}(A^T)) = r + (m - r) = m`$.

![Two panels. On the left, in R n, the row space and null space of A as perpendicular lines; on the right, in R m, the column space and left null space as perpendicular lines. Arrows show A carrying the row space to the column space and the null space to zero.](../figures/la-four-subspaces.svg)

*Figure. The four subspaces in one schematic, each drawn as a line. In ℝⁿ the row space and the null space meet at right angles; in ℝᵐ so do the column space and the left null space. A carries the row space onto the column space and sends the null space to zero.*

#### Example 4: The four subspaces, collected

For the matrix $`A`$ of this section, $`m = 3`$, $`n = 4`$ and $`r = 2`$.

| Subspace | A basis | Dimension |
|---|---|:-:|
| $`\text{Row}(A)`$, in $`\mathbb{R}^4`$ | $`(1, 3, 0, 0)`$ and $`(0, 0, 1, 2)`$ | $`2`$ |
| $`\text{Null}(A)`$, in $`\mathbb{R}^4`$ | $`(-3, 1, 0, 0)`$ and $`(0, 0, -2, 1)`$ | $`2`$ |
| $`\text{Col}(A)`$, in $`\mathbb{R}^3`$ | $`(1, 2, 1)`$ and $`(1, 4, 3)`$ | $`2`$ |
| $`\text{Null}(A^T)`$, in $`\mathbb{R}^3`$ | $`(1, -1, 1)`$ | $`1`$ |

The dimensions add up as the theorem says: $`2 + 2 = 4 = n`$ and $`2 + 1 = 3 = m`$.

### The complete solution to $`A\mathbf{x} = \mathbf{b}`$

We can now answer both questions from the start of the chapter.

*For which $`\mathbf{b}`$ is there a solution?* For the $`\mathbf{b}`$ in the column space. Elimination shows the condition explicitly. Carrying a general right-hand side $`(b_1, b_2, b_3)`$ through the steps that took $`A`$ to $`U`$ turns the third equation into

```math
0 = b_1 - b_2 + b_3
```

so $`A\mathbf{x} = \mathbf{b}`$ is solvable exactly when $`b_1 - b_2 + b_3 = 0`$. The coefficients are those of the left null space vector $`\mathbf{y} = (1, -1, 1)`$, and that is no accident: Chapter 3 will show that the column space consists of the vectors perpendicular to the left null space.

*How many solutions are there?* If there is one, there are as many as there are vectors in the null space.

> **Complete solution.** Every solution of $`A\mathbf{x} = \mathbf{b}`$ has the form $`\mathbf{x} = \mathbf{x}_p + \mathbf{x}_n`$, where $`\mathbf{x}_p`$ is one particular solution and $`\mathbf{x}_n \in \text{Null}(A)`$.

The reason is one line. If $`A\mathbf{x}_p = \mathbf{b}`$ and $`A\mathbf{x} = \mathbf{b}`$, then $`A(\mathbf{x} - \mathbf{x}_p) = \mathbf{0}`$, so $`\mathbf{x}`$ differs from $`\mathbf{x}_p`$ by a vector of the null space; and adding any vector of the null space to $`\mathbf{x}_p`$ gives another solution.

The recipe: reduce the augmented matrix $`[A \mid \mathbf{b}]`$ to $`[R \mid \mathbf{d}]`$. Set every free variable to zero and read the pivot variables from $`\mathbf{d}`$; that is $`\mathbf{x}_p`$. Then add all combinations of the special solutions.

![Two parallel lines: the null space through the origin and the solution set through the particular solution x p. A vector x n from the null space, added to x p, gives another solution.](../figures/la-complete-solution.svg)

*Figure. The complete solution, here for the single equation x + 2y = 4. The null space is the line through the origin; the solutions form the parallel line through one particular solution. Every solution is that particular solution plus something from the null space.*

#### Example 5: A complete solution

Solve $`A\mathbf{x} = \mathbf{b}`$ for the matrix of this section and $`\mathbf{b} = (1, 6, 5)`$.

The condition $`b_1 - b_2 + b_3 = 1 - 6 + 5 = 0`$ holds, so there are solutions. The same row operations as before give

```math
\left[\begin{array}{cccc|c} 1 & 3 & 1 & 2 & 1 \\ 2 & 6 & 4 & 8 & 6 \\ 1 & 3 & 3 & 6 & 5 \end{array}\right] \longrightarrow \left[\begin{array}{cccc|c} 1 & 3 & 0 & 0 & -1 \\ 0 & 0 & 1 & 2 & 2 \\ 0 & 0 & 0 & 0 & 0 \end{array}\right]
```

With the free variables $`x_2 = x_4 = 0`$, the two equations read $`x_1 = -1`$ and $`x_3 = 2`$, so $`\mathbf{x}_p = (-1, 0, 2, 0)`$. The complete solution is

```math
\mathbf{x} = \begin{bmatrix} -1 \\ 0 \\ 2 \\ 0 \end{bmatrix} + c_1\begin{bmatrix} -3 \\ 1 \\ 0 \\ 0 \end{bmatrix} + c_2\begin{bmatrix} 0 \\ 0 \\ -2 \\ 1 \end{bmatrix}
```

for any numbers $`c_1`$ and $`c_2`$. Geometrically this is a two-dimensional plane in $`\mathbb{R}^4`$: the null space, moved away from the origin by $`\mathbf{x}_p`$.

### Four possibilities, decided by the rank

The rank $`r`$, compared with the numbers of rows and columns, decides how many solutions $`A\mathbf{x} = \mathbf{b}`$ can have.

| Rank | The matrix | Solutions of $`A\mathbf{x} = \mathbf{b}`$ |
|---|---|---|
| $`r = m = n`$ | square and invertible | exactly one, for every $`\mathbf{b}`$ |
| $`r = n \lt m`$ | tall, with independent columns | none or one |
| $`r = m \lt n`$ | wide, with independent rows | infinitely many, for every $`\mathbf{b}`$ |
| $`r \lt m`$ and $`r \lt n`$ | neither | none or infinitely many |

Full column rank ($`r = n`$) means there are no free variables, so the null space contains only $`\mathbf{0}`$ and a solution, if there is one, is unique. Full row rank ($`r = m`$) means $`R`$ has no zero rows, so every $`\mathbf{b}`$ is in the column space. A square invertible matrix has both properties at once. *(Verify all four subspaces in **Lab 2**.)*
