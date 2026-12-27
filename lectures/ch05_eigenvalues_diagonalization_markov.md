# Chapter 5: Eigenvalues, Eigenvectors, Diagonalization & Markov Chains

**Course:** Open-Source Linear Algebra (Math B6E — Strang Sequence)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** CC BY 4.0

---

## 5.1 The Eigenvalue Problem

The first four chapters were about one problem, $`A\mathbf{x} = \mathbf{b}`$: a matrix is applied once, and we solve for what it was applied to. The second half of the course is about what happens when a matrix is applied *again and again*, as in the growth of a population from year to year or the steps of a random process. Elimination is no help with that. The key is to find the special vectors that the matrix does not turn.

> **Definition (Eigenvalue and eigenvector).** A nonzero vector $`\mathbf{v}`$ is an **eigenvector** of $`A`$ with **eigenvalue** $`\lambda`$ if:
>
> ```math
> A\mathbf{v} = \lambda\mathbf{v} \iff (A - \lambda I)\mathbf{v} = \mathbf{0} \iff \det(A - \lambda I) = 0
> ```

Most vectors change direction when they are multiplied by $`A`$. An eigenvector does not: $`A\mathbf{v}`$ lies on the same line through the origin as $`\mathbf{v}`$. The eigenvalue $`\lambda`$ says what happens along that line. The vector is stretched if $`|\lambda| \gt 1`$, shrunk if $`|\lambda| \lt 1`$, reversed if $`\lambda`$ is negative, left alone if $`\lambda = 1`$, and sent to zero if $`\lambda = 0`$.

![Three vectors and their images under a matrix: a typical vector changes direction, one eigenvector is unchanged, and another eigenvector is halved along the same line.](../figures/la-eigenvectors.svg)

*Figure. Eigenvectors are the directions a matrix does not turn. For the Markov matrix with columns (0.8, 0.2) and (0.3, 0.7), a typical vector x is turned by M, but v₁ is left exactly where it is (λ₁ = 1) and v₂ is halved along its own line (λ₂ = ½).*

### Finding eigenvalues and eigenvectors

The equation $`A\mathbf{v} = \lambda\mathbf{v}`$ contains two unknowns, the number $`\lambda`$ and the vector $`\mathbf{v}`$, and the trick is to find the number first. Move everything to one side: $`(A - \lambda I)\mathbf{v} = \mathbf{0}`$. A *nonzero* solution $`\mathbf{v}`$ exists exactly when the matrix $`A - \lambda I`$ is singular, that is, when its determinant is zero. For an $`n \times n`$ matrix, $`\det(A - \lambda I)`$ is a polynomial of degree $`n`$ in $`\lambda`$, the **characteristic polynomial**, and its roots are the eigenvalues. So an $`n \times n`$ matrix has $`n`$ eigenvalues, when they are counted with their multiplicities and complex roots are allowed.

That gives a method in two steps.

1. Solve the **characteristic equation** $`\det(A - \lambda I) = 0`$ for the eigenvalues.

2. For each eigenvalue $`\lambda`$, solve $`(A - \lambda I)\mathbf{v} = \mathbf{0}`$ by elimination. The solutions form the null space of $`A - \lambda I`$, called the **eigenspace** of $`\lambda`$.

#### Example 1: The eigenvalues and eigenvectors of a $`2 \times 2`$ matrix

Find the eigenvalues and eigenvectors of

```math
A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}
```

*Step 1.* Subtract $`\lambda`$ from the diagonal and take the determinant:

```math
\det(A - \lambda I) = \begin{vmatrix} 4 - \lambda & 1 \\ 2 & 3 - \lambda \end{vmatrix} = (4 - \lambda)(3 - \lambda) - 2 = \lambda^2 - 7\lambda + 10 = (\lambda - 5)(\lambda - 2)
```

The eigenvalues are $`\lambda_1 = 5`$ and $`\lambda_2 = 2`$.

*Step 2.* For each one, find the null space of $`A - \lambda I`$:

```math
A - 5I = \begin{bmatrix} -1 & 1 \\ 2 & -2 \end{bmatrix} \ \text{gives}\ \ \mathbf{v}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}, \qquad A - 2I = \begin{bmatrix} 2 & 1 \\ 2 & 1 \end{bmatrix} \ \text{gives}\ \ \mathbf{v}_2 = \begin{bmatrix} 1 \\ -2 \end{bmatrix}
```

Check them against the definition: $`A\mathbf{v}_1 = (5, 5) = 5\mathbf{v}_1`$ and $`A\mathbf{v}_2 = (2, -4) = 2\mathbf{v}_2`$. Any nonzero multiple of an eigenvector is an eigenvector for the same eigenvalue, so what the calculation really finds is two *lines* of eigenvectors.

### Two checks and some shortcuts

* **Trace & Determinant Checks:** $`\sum \lambda_i = \operatorname{tr}(A)`$ and $`\prod \lambda_i = \det(A)`$.

The **trace** $`\operatorname{tr}(A)`$ is the sum of the diagonal entries. In Example 1 the eigenvalues add to $`5 + 2 = 7 = 4 + 3`$ and multiply to $`5 \cdot 2 = 10 = \det(A)`$. For a $`2 \times 2`$ matrix these two facts are the whole characteristic equation: $`\lambda^2 - (\text{trace})\lambda + (\text{determinant}) = 0`$.

A few more facts save a great deal of work.

* The eigenvalues of a triangular matrix are its diagonal entries, because $`\det(A - \lambda I)`$ is then the product of the factors $`a_{ii} - \lambda`$.

* A matrix is singular exactly when $`0`$ is one of its eigenvalues, and then the eigenvectors for $`\lambda = 0`$ make up its null space.

* If $`A\mathbf{v} = \lambda\mathbf{v}`$, then the same $`\mathbf{v}`$ is an eigenvector of $`A^2`$ with eigenvalue $`\lambda^2`$, of $`A^{-1}`$ with eigenvalue $`1/\lambda`$, and of $`A + cI`$ with eigenvalue $`\lambda + c`$.

* Similar matrices have the same eigenvalues, as promised in Chapter 4: if $`A\mathbf{v} = \lambda\mathbf{v}`$, then $`(P^{-1}AP)(P^{-1}\mathbf{v}) = \lambda(P^{-1}\mathbf{v})`$.

Two things that are *not* true should be kept in mind. The eigenvalues of $`A + B`$ and $`AB`$ are not, in general, the sums and products of the eigenvalues of $`A`$ and $`B`$. And row operations change the eigenvalues, so they cannot be found by elimination: the pivots of a matrix are not its eigenvalues, although both multiply to the determinant.

### Three matrices worth knowing

*A projection.* A projection onto a line, like the one in Example 3 of Chapter 3, leaves every vector on the line alone and sends every perpendicular vector to zero. Its eigenvalues are $`1`$ and $`0`$.

*A reflection.* Reflecting the plane across a line leaves the vectors on the line alone and reverses the perpendicular ones. Its eigenvalues are $`1`$ and $`-1`$.

*A rotation.* The matrix that turns the plane through $`90^\circ`$ has the characteristic equation $`\lambda^2 + 1 = 0`$:

```math
Q = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}, \qquad \det(Q - \lambda I) = \lambda^2 + 1, \qquad \lambda = \pm i
```

There is no real eigenvalue, and there could not be one, since a rotation turns *every* vector off its line. A real matrix can have complex eigenvalues; when it does, they come in conjugate pairs.

#### Example 2: A matrix with too few eigenvectors

The matrix

```math
A = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix}
```

is triangular, so its eigenvalues are $`2`$ and $`2`$: one eigenvalue, repeated. Its eigenvectors solve $`(A - 2I)\mathbf{v} = \mathbf{0}`$, which says only that the second component of $`\mathbf{v}`$ is zero. So the eigenvectors are the multiples of $`(1, 0)`$ and nothing else: a double eigenvalue with only a single line of eigenvectors. Compare the matrix $`2I`$, which has the same eigenvalues $`2, 2`$ but for which *every* vector is an eigenvector. A repeated eigenvalue may or may not come with a full set of eigenvectors, and the difference will matter in the next section.

## 5.2 Diagonalization & Matrix Powers

Eigenvectors are the natural basis for a matrix. Expressed in that basis, the matrix becomes diagonal.

Suppose $`A`$ has eigenvectors $`\mathbf{v}_1, \dots, \mathbf{v}_n`$ with eigenvalues $`\lambda_1, \dots, \lambda_n`$. Put the eigenvectors into the columns of a matrix $`P`$ and the eigenvalues, in the same order, on the diagonal of a matrix $`D`$. Multiplying $`A`$ by $`P`$ one column at a time,

```math
AP = \begin{bmatrix} A\mathbf{v}_1 & \cdots & A\mathbf{v}_n \end{bmatrix} = \begin{bmatrix} \lambda_1\mathbf{v}_1 & \cdots & \lambda_n\mathbf{v}_n \end{bmatrix} = PD
```

If the eigenvectors are independent, $`P`$ is invertible, and $`AP = PD`$ can be solved for $`A`$.

> **Theorem (Diagonalization).** If $`A`$ has $`n`$ linearly independent eigenvectors (the columns of $`P`$), then:
>
> ```math
> A = P D P^{-1} \implies A^k = P D^k P^{-1}
> ```

In the language of Chapter 4, $`A`$ is *similar* to the diagonal matrix $`D`$. In the basis of eigenvectors the transformation simply stretches each coordinate axis by its eigenvalue.

The formula for powers is the first reward. In $`A^2 = (PDP^{-1})(PDP^{-1})`$ the inner factors $`P^{-1}P`$ cancel, leaving $`PD^2P^{-1}`$, and the same cancellation happens for every power. A power of a diagonal matrix costs nothing: raise each diagonal entry to the power.

#### Example 3: Diagonalizing a matrix, and a formula for $`A^k`$

For the matrix of Example 1, with eigenvalues $`5`$ and $`2`$ and eigenvectors $`(1, 1)`$ and $`(1, -2)`$,

```math
A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix} = \underbrace{\begin{bmatrix} 1 & 1 \\ 1 & -2 \end{bmatrix}}_{P}\ \underbrace{\begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}}_{D}\ \underbrace{\frac{1}{3}\begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix}}_{P^{-1}}
```

Replacing $`D`$ by $`D^k`$ and multiplying out gives every power of $`A`$ at once:

```math
A^k = \frac{1}{3}\begin{bmatrix} 2\cdot 5^k + 2^k & 5^k - 2^k \\ 2\cdot 5^k - 2\cdot 2^k & 5^k + 2\cdot 2^k \end{bmatrix}
```

For $`k = 1`$ this returns $`A`$. For $`k = 2`$ the four entries are $`54/3`$, $`21/3`$, $`42/3`$ and $`33/3`$, that is $`18`$, $`7`$, $`14`$ and $`11`$, which is $`A^2`$ computed directly.

### When can a matrix be diagonalized?

The theorem needs $`n`$ independent eigenvectors. When does a matrix have them?

**Eigenvectors that belong to different eigenvalues are independent.** Here is the reason for two of them. Suppose $`c_1\mathbf{v}_1 + c_2\mathbf{v}_2 = \mathbf{0}`$. Multiplying by $`A`$ gives $`c_1\lambda_1\mathbf{v}_1 + c_2\lambda_2\mathbf{v}_2 = \mathbf{0}`$. Subtract $`\lambda_2`$ times the first equation: $`c_1(\lambda_1 - \lambda_2)\mathbf{v}_1 = \mathbf{0}`$. Since $`\lambda_1 \neq \lambda_2`$, this forces $`c_1 = 0`$, and then $`c_2 = 0`$ as well. The same argument, repeated, handles any number of eigenvectors. Consequently:

* **A matrix with $`n`$ different eigenvalues can always be diagonalized.**

* A matrix with a repeated eigenvalue may or may not be diagonalizable. The identity matrix is; the matrix of Example 2 is not, because it has only one line of eigenvectors. The test is whether each eigenvalue has as many independent eigenvectors as its multiplicity as a root of the characteristic polynomial.

Diagonalizability should not be confused with invertibility. Invertibility is about whether $`0`$ is an eigenvalue; diagonalizability is about whether there are enough eigenvectors. The matrix of Example 2 is invertible but not diagonalizable, and a projection matrix is diagonalizable but not invertible.

### Powers and difference equations

A **difference equation** $`\mathbf{u}_{k+1} = A\mathbf{u}_k`$ describes a system that moves in steps, each step multiplying the current state by $`A`$. Its solution is $`\mathbf{u}_k = A^k\mathbf{u}_0`$, and eigenvectors make it explicit in three moves:

1. Write the starting vector as a combination of eigenvectors, $`\mathbf{u}_0 = c_1\mathbf{v}_1 + \dots + c_n\mathbf{v}_n`$.

2. Multiply each eigenvector by its own $`\lambda_i^k`$.

3. Add: $`\mathbf{u}_k = c_1\lambda_1^k\mathbf{v}_1 + \dots + c_n\lambda_n^k\mathbf{v}_n`$.

This is the factorization $`A^k = PD^kP^{-1}`$ read from right to left: $`P^{-1}`$ finds the coefficients $`c_i`$, then $`D^k`$ multiplies them by the powers $`\lambda_i^k`$, then $`P`$ reassembles the vector.

#### Example 4: A difference equation

Solve $`\mathbf{u}_{k+1} = A\mathbf{u}_k`$ for the matrix of Example 1, starting from $`\mathbf{u}_0 = (3, 0)`$.

The starting vector is $`\mathbf{u}_0 = 2\,(1, 1) + 1\,(1, -2)`$, so $`c_1 = 2`$ and $`c_2 = 1`$, and

```math
\mathbf{u}_k = 2\cdot 5^k\begin{bmatrix} 1 \\ 1 \end{bmatrix} + 2^k\begin{bmatrix} 1 \\ -2 \end{bmatrix}
```

For $`k = 1`$ the formula gives $`(10, 10) + (2, -4) = (12, 6)`$, which is indeed $`A\mathbf{u}_0`$. As $`k`$ grows, the term with $`5^k`$ swamps the term with $`2^k`$: the state grows by a factor approaching $`5`$ at each step, and its direction approaches that of the eigenvector $`(1, 1)`$. The largest eigenvalue governs the long run.

The worked example for this chapter treats the Fibonacci numbers in the same way. Their rule $`F_{k+2} = F_{k+1} + F_k`$ is a difference equation with a $`2 \times 2`$ matrix, and the growth rate of the Fibonacci numbers is its larger eigenvalue, the golden ratio $`\tfrac{1}{2}(1 + \sqrt{5}) \approx 1.618`$.

## 5.3 Discrete Dynamical Systems & Markov Chains

For $`\mathbf{u}_{k+1} = A\mathbf{u}_k`$, expanding $`\mathbf{u}_0 = \sum c_i \mathbf{v}_i`$ yields $`\mathbf{u}_k = \sum c_i \lambda_i^k \mathbf{v}_i`$. The long-term behavior of the system can therefore be read from the sizes of the eigenvalues:

* A term with $`|\lambda_i| \lt 1`$ dies away, and one with $`|\lambda_i| \gt 1`$ grows without bound.

* If every eigenvalue has $`|\lambda_i| \lt 1`$, then $`\mathbf{u}_k \to \mathbf{0}`$ from every starting point: the system is **stable**.

* If the largest eigenvalue is exactly $`1`$ and all the others are smaller in absolute value, the system settles down to a **steady state**, a multiple of the eigenvector for $`\lambda = 1`$.

The third case is not a rare coincidence. It is what always happens in an important family of examples.

### Markov matrices

A **Markov matrix** has two properties: its entries are greater than or equal to zero, and the entries in each column add to $`1`$. It describes a system that moves among several *states* at random. The entry in row $`i`$, column $`j`$ is the probability of moving to state $`i`$ in one step, given that the system is now in state $`j`$; or, for a large population, the fraction of those in state $`j`$ who move to state $`i`$. If the vector $`\mathbf{u}_k`$ lists how the population is distributed among the states at step $`k`$, then $`\mathbf{u}_{k+1} = M\mathbf{u}_k`$, a difference equation called a **Markov chain**.

Because each column adds to $`1`$, nobody is created or lost: the components of $`M\mathbf{u}`$ add up to the same total as those of $`\mathbf{u}`$. Two facts about the eigenvalues follow.

*The number $`1`$ is always an eigenvalue.* Each column of $`M - I`$ adds to zero, so the rows of $`M - I`$ add up to the zero row. The rows are dependent, the matrix $`M - I`$ is singular, and $`\lambda = 1`$ is an eigenvalue.

*No eigenvalue is larger than $`1`$ in absolute value*, because multiplying by $`M`$ never increases the sum of the absolute values of the components of a vector. When all the entries of $`M`$ are positive, every other eigenvalue is strictly smaller than $`1`$ in absolute value.

> **Theorem (Steady state of a Markov chain).** For a positive **column-stochastic Markov matrix** $`M`$ (columns sum to $`1`$), $`\lambda_1 = 1`$ is the dominant eigenvalue and all $`|\lambda_i| \lt 1`$ for $`i \gt 1`$, so $`M^k \mathbf{u}_0 \to \mathbf{q}`$ (the steady-state vector $`M\mathbf{q} = \mathbf{q}`$).

In the expansion $`\mathbf{u}_k = c_1\mathbf{q} + c_2\lambda_2^k\mathbf{v}_2 + \cdots`$, every term but the first fades away. What is more, the limit does not depend on where the chain started, only on the total: the other eigenvectors have components that add to zero, so they contribute nothing to the total, and $`c_1`$ is fixed by it.

#### Example 5: A two-state Markov chain

Each year $`10\%`$ of the people living in a city move out to its suburbs, and $`20\%`$ of the people in the suburbs move into the city. With the city as state 1 and the suburbs as state 2,

```math
M = \begin{bmatrix} 0.9 & 0.2 \\ 0.1 & 0.8 \end{bmatrix}
```

*Eigenvalues.* One eigenvalue is $`1`$. The trace is $`1.7`$, so the other is $`0.7`$. (Check: the determinant is $`0.72 - 0.02 = 0.7`$, the product of the two.)

*Eigenvectors.* For $`\lambda = 1`$, the equation $`(M - I)\mathbf{q} = \mathbf{0}`$ reads $`-0.1q_1 + 0.2q_2 = 0`$, so $`\mathbf{q}`$ is a multiple of $`(2, 1)`$; scaled so that its components add to $`1`$, it is $`\mathbf{q} = (\tfrac{2}{3}, \tfrac{1}{3})`$. For $`\lambda = 0.7`$ the eigenvector is $`(1, -1)`$.

*The chain.* Start with everyone in the city, $`\mathbf{u}_0 = (1, 0) = (\tfrac{2}{3}, \tfrac{1}{3}) + \tfrac{1}{3}(1, -1)`$. Then

```math
\mathbf{u}_k = \begin{bmatrix} 2/3 \\ 1/3 \end{bmatrix} + \frac{1}{3}\,(0.7)^k\begin{bmatrix} 1 \\ -1 \end{bmatrix}
```

After one year this is $`(0.9, 0.1)`$, as it should be. In the long run two-thirds of the people live in the city and one-third in the suburbs, and the same would be true from any other starting distribution. The second eigenvalue sets the pace: the distance from the steady state shrinks by the factor $`0.7`$ every year.

![Points on the line x plus y equals 1, starting at (0, 1) and stepping toward the steady state (0.6, 0.4), each step half as long as the one before.](../figures/la-markov.svg)

*Figure. A Markov chain settling down, for the Markov matrix pictured in Section 5.1, with columns (0.8, 0.2) and (0.3, 0.7). Starting from u₀ = (0, 1), each step moves the state along the line of probability vectors and halves its distance from the steady state q = (0.6, 0.4), because the other eigenvalue is ½.*

Nothing changes when there are more states, except that the eigenvalues can no longer be found by hand. One famous example has billions of states: Google's original PageRank method treated the pages of the web as the states of a Markov chain, with the links as the moves, and ranked each page by its component in the steady-state vector. *(Explore Markov chains in **Lab 4**.)*
