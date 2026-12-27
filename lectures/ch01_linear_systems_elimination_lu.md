# Chapter 1: Systems of Linear Equations, Column Picture & $`A = LU`$

**Course:** Open-Source Linear Algebra (Math B6E — Strang Sequence)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** CC BY 4.0

---

## 1.1 Row Picture vs. Column Picture

A linear system $`A\mathbf{x} = \mathbf{b}`$ has two complementary geometric interpretations:

* **Row Picture:** Each row equation defines a hyperplane; the solution $`\mathbf{x}`$ is their intersection.

* **Column Picture (Strang's central viewpoint):** $`A\mathbf{x} = x_1\mathbf{a}_1 + x_2\mathbf{a}_2 + \dots + x_n\mathbf{a}_n = \mathbf{b}`$ asks for a **linear combination of the columns** of $`A`$ that produces $`\mathbf{b}`$.

![Two lines in the plane, 2x minus y equals 1 and x plus y equals 5, crossing at the point (2, 3).](../figures/la-row-picture.svg)

*Figure. The row picture of the system 2x − y = 1, x + y = 5: each equation is a line, and the solution (2, 3) is the point where the lines cross.*

![Vectors in the plane: two copies of the column (2, 1) followed by three copies of the column (minus 1, 1) reach the vector b = (1, 5).](../figures/la-column-picture.svg)

*Figure. The column picture of the same system: the question is which combination of the columns (2, 1) and (−1, 1) produces b = (1, 5). Two of the first plus three of the second does it.*

## 1.2 Gaussian Elimination, REF & RREF

Elementary row operations (row swaps, nonzero scaling, row replacement) reduce $`[A \mid \mathbf{b}]`$ to **Row Echelon Form (REF)** $`U`$ and **Reduced Row Echelon Form (RREF)** $`R`$:

* Every pivot in $`R`$ is $`1`$ and is the sole nonzero entry in its column.

* **Gauss-Jordan Inversion:** $`[A \mid I_n] \xrightarrow{\text{RREF}} [I_n \mid A^{-1}]`$ whenever $`A`$ is invertible.

## 1.3 Matrix Factorization: $`A = LU`$ and $`PA = LU`$

When no row exchanges are needed, forward elimination factors $`A`$ into a unit lower-triangular multiplier matrix $`L`$ and an upper-triangular pivot matrix $`U`$:

```math
A = LU \quad \text{(with pivoting: } PA = LU\text{)}
```

Solving $`A\mathbf{x} = \mathbf{b}`$ then splits into two fast triangular solves: $`L\mathbf{c} = \mathbf{b}`$ (forward substitution) followed by $`U\mathbf{x} = \mathbf{c}`$ (back substitution). *(Explore $`A = LU`$ and Hilbert matrix conditioning in **Lab 1**.)*

![Three squares: a full matrix A equals a lower-triangular matrix L, with ones on its diagonal, times an upper-triangular matrix U, with the pivots on its diagonal.](../figures/la-lu-shapes.svg)

*Figure. The shape of A = LU. Elimination records its multipliers below the diagonal of L, whose diagonal is all ones, and leaves the pivots on the diagonal of U.*
