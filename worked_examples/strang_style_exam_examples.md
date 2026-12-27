# Linear Algebra — Worked Exam Examples (Strang Sequence)

**Course:** Open-Source Linear Algebra (Math B6E)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

---

### Example 1: Row-Exchange Factorization $`PA = LU`$ & Triangular Solve *(Chapter 1)*

**Problem:** Factor

```math
A = \begin{bmatrix} 0 & 2 & 1 \\ 1 & 2 & 3 \\ 2 & 6 & 9 \end{bmatrix}
```

into $`PA = LU`$, and use $`L`$ and $`U`$ to solve

```math
A\mathbf{x} = \begin{bmatrix} 4 \\ 9 \\ 26 \end{bmatrix}
```

**Solution:**

1. **Row Exchange ($`P`$):** Because $`a_{11} = 0`$, swap Rows 1 and 2 using

```math
P = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}
```

```math
PA = \begin{bmatrix} 1 & 2 & 3 \\ 0 & 2 & 1 \\ 2 & 6 & 9 \end{bmatrix}
```

2. **Forward Elimination ($`L`$ and $`U`$):**

* Subtract $`2 \times \text{Row 1}`$ from Row 3 ($`\ell_{31} = 2`$):

```math
\begin{bmatrix} 1 & 2 & 3 \\ 0 & 2 & 1 \\ 0 & 2 & 3 \end{bmatrix}
```

* Subtract $`1 \times \text{Row 2}`$ from Row 3 ($`\ell_{32} = 1`$):

```math
L = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 2 & 1 & 1 \end{bmatrix}, \qquad U = \begin{bmatrix} 1 & 2 & 3 \\ 0 & 2 & 1 \\ 0 & 0 & 2 \end{bmatrix}
```

3. **Two-Step Solve ($`L\mathbf{c} = P\mathbf{b}`$, then $`U\mathbf{x} = \mathbf{c}`$):**

* $`P\mathbf{b} = [9, 4, 26]^T`$. Forward substitution in $`L\mathbf{c} = P\mathbf{b}`$ gives $`c_1 = 9,\ c_2 = 4,\ c_3 = 26 - 2(9) - 4 = 4`$.

* Back substitution in $`U\mathbf{x} = [9, 4, 4]^T`$ gives $`x_3 = 2,\ x_2 = 1,\ x_1 = 1`$:

```math
\boxed{\mathbf{x} = \begin{bmatrix} 1 \\ 1 \\ 2 \end{bmatrix}}
```

---

### Example 2: Complete Solution $`\mathbf{x} = \mathbf{x}_p + \mathbf{x}_n`$ & Solvability *(Chapter 2)*

**Problem:** Let

```math
A = \begin{bmatrix} 1 & 2 & 1 & 3 \\ 2 & 4 & 3 & 8 \\ 3 & 6 & 4 & 11 \end{bmatrix}
```

Find the solvability condition on $`\mathbf{b} = [b_1, b_2, b_3]^T`$ for $`A\mathbf{x} = \mathbf{b}`$ to be consistent, and write the complete solution when $`\mathbf{b} = [1, 3, 4]^T`$.

**Solution:**

1. **Row Reduction of $`[A \mid \mathbf{b}]`$:**

```math
\begin{bmatrix} 1 & 2 & 1 & 3 & b_1 \\ 2 & 4 & 3 & 8 & b_2 \\ 3 & 6 & 4 & 11 & b_3 \end{bmatrix} \longrightarrow \begin{bmatrix} 1 & 2 & 1 & 3 & b_1 \\ 0 & 0 & 1 & 2 & b_2 - 2b_1 \\ 0 & 0 & 0 & 0 & b_3 - b_1 - b_2 \end{bmatrix}
```

* **Solvability Condition:** The zero row requires $`\boxed{b_3 = b_1 + b_2}`$ (so $`\mathbf{b} = [1, 3, 4]^T`$ is consistent).

2. **Reduced Row Echelon Form ($`R`$):** Eliminating above pivot column 3 gives:

```math
R = \begin{bmatrix} 1 & 2 & 0 & 1 \\ 0 & 0 & 1 & 2 \\ 0 & 0 & 0 & 0 \end{bmatrix}
```

Pivot variables: $`x_1, x_3`$; Free variables: $`x_2, x_4`$ ($`\text{rank } r = 2`$, $`\text{nullity } = 2`$).

3. **Particular Solution ($`\mathbf{x}_p`$):** Set free variables $`x_2 = 0,\ x_4 = 0`$ with $`\mathbf{b} = [1, 3, 4]^T`$: $`x_3 = 3 - 2(1) = 1`$ and $`x_1 = 1 - x_3 = 0`$, giving $`\mathbf{x}_p = [0, 0, 1, 0]^T`$.

4. **Special Solutions ($`\text{Null}(A)`$):** Setting $`(x_2, x_4) = (1, 0)`$ and $`(0, 1)`$ gives $`\mathbf{s}_1 = [-2, 1, 0, 0]^T`$ and $`\mathbf{s}_2 = [-1, 0, -2, 1]^T`$.

```math
\boxed{\mathbf{x} = \begin{bmatrix} 0 \\ 0 \\ 1 \\ 0 \end{bmatrix} + c_1 \begin{bmatrix} -2 \\ 1 \\ 0 \\ 0 \end{bmatrix} + c_2 \begin{bmatrix} -1 \\ 0 \\ -2 \\ 1 \end{bmatrix}}
```

---

### Example 3: Projection Matrix $`P`$ & Gram-Schmidt $`A = QR`$ *(Chapter 3)*

**Problem:** Let

```math
A = \begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{bmatrix} \quad \text{and} \quad \mathbf{b} = \begin{bmatrix} 1 \\ 2 \\ 0 \end{bmatrix}
```

1. Find the projection matrix $`P = A(A^T A)^{-1}A^T`$ onto $`\text{Col}(A)`$, the projection $`\mathbf{p} = P\mathbf{b}`$, and the error $`\mathbf{e} = \mathbf{b} - \mathbf{p}`$.

2. Compute the Gram-Schmidt factorization $`A = QR`$.

**Solution:**

1. **Projection Matrix & Least Squares:**

```math
A^T A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}, \qquad (A^T A)^{-1} = \frac{1}{3}\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}
```

```math
P = A(A^T A)^{-1}A^T = \boxed{\frac{1}{3}\begin{bmatrix} 2 & -1 & 1 \\ -1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}}
```

Since $`A^T\mathbf{b} = [1, 2]^T`$, $`\hat{\mathbf{x}} = (A^T A)^{-1}A^T\mathbf{b} = [0, 1]^T`$, so:

```math
\mathbf{p} = A\hat{\mathbf{x}} = \begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix}, \qquad \mathbf{e} = \mathbf{b} - \mathbf{p} = \begin{bmatrix} 1 \\ 1 \\ -1 \end{bmatrix}
```

*(Check: $`A^T \mathbf{e} = [1 - 1,\ 1 - 1]^T = \mathbf{0}`$, confirming $`\mathbf{e} \perp \text{Col}(A)`$.)*

2. **Gram-Schmidt ($`A = QR`$):**

```math
\mathbf{q}_1 = \dfrac{\mathbf{a}_1}{\|\mathbf{a}_1\|} = \dfrac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}
```

* Orthogonalize $`\mathbf{a}_2`$:

```math
\mathbf{w}_2 = \mathbf{a}_2 - (\mathbf{q}_1^T\mathbf{a}_2)\mathbf{q}_1 = \begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix} - \frac{1}{2}\begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix} = \begin{bmatrix} -1/2 \\ 1 \\ 1/2 \end{bmatrix}
```

with $`\|\mathbf{w}_2\| = \sqrt{\frac{3}{2}}`$.

* Normalizing $`\mathbf{q}_2 = \mathbf{w}_2 / \|\mathbf{w}_2\|`$:

```math
Q = \begin{bmatrix} 1/\sqrt{2} & -1/\sqrt{6} \\ 0 & 2/\sqrt{6} \\ 1/\sqrt{2} & 1/\sqrt{6} \end{bmatrix}, \qquad R = Q^T A = \begin{bmatrix} \sqrt{2} & 1/\sqrt{2} \\ 0 & \sqrt{3/2} \end{bmatrix}
```

---

### Example 4: Tridiagonal Determinant & Change of Basis *(Chapter 4)*

**Problem:**

1. Compute the determinant of the $`3 \times 3`$ second-difference matrix

```math
T_3 = \begin{bmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{bmatrix}
```

2. Let $`T: \mathbb{R}^2 \to \mathbb{R}^2`$ be reflection across the line $`y = x`$, with standard matrix

```math
A = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}
```

Find the matrix $`A' = P^{-1}AP`$ relative to the eigenbasis

```math
\mathcal{B} = \left\{\begin{bmatrix} 1 \\ 1 \end{bmatrix}, \begin{bmatrix} 1 \\ -1 \end{bmatrix}\right\}
```

**Solution:**

1. Expanding along Row 1:

```math
\det(T_3) = 2\begin{vmatrix} 2 & -1 \\ -1 & 2 \end{vmatrix} - (-1)\begin{vmatrix} -1 & -1 \\ 0 & 2 \end{vmatrix} = 2(3) + 1(-2) = \boxed{4}
```

*(Strang's pattern: $`\det(T_n) = n + 1`$!)*

2. With

```math
P = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} \quad \text{and} \quad P^{-1} = \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}
```

```math
A' = P^{-1}AP = \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} = \boxed{\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}}
```

Geometrically, reflection fixes the line $`y = x`$ ($`\lambda_1 = 1`$) and flips the perpendicular line $`y = -x`$ ($`\lambda_2 = -1`$).

---

### Example 5: Fibonacci Numbers via Diagonalization *(Chapter 5)*

**Problem:** Express the Fibonacci recurrence $`F_{k+2} = F_{k+1} + F_k`$ ($`F_0 = 0,\ F_1 = 1`$) in matrix form $`\mathbf{u}_{k+1} = A\mathbf{u}_k`$, diagonalize $`A = S\Lambda S^{-1}`$, and derive Binet's closed-form formula for $`F_k`$.

**Solution:**

1. Let

```math
\mathbf{u}_k = \begin{bmatrix} F_{k+1} \\ F_k \end{bmatrix}
```

Then

```math
\mathbf{u}_{k+1} = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}\mathbf{u}_k \quad \text{with} \quad \mathbf{u}_0 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}
```

2. **Eigenvalues:**

```math
\det(A - \lambda I) = \lambda^2 - \lambda - 1 = 0 \implies \lambda_1 = \varphi = \dfrac{1 + \sqrt{5}}{2},\ \lambda_2 = \psi = \dfrac{1 - \sqrt{5}}{2}
```

3. **Eigenvectors:** From $`(A - \lambda I)\mathbf{v} = \mathbf{0}`$,

```math
\mathbf{v}_1 = \begin{bmatrix} \varphi \\ 1 \end{bmatrix} \quad \text{and} \quad \mathbf{v}_2 = \begin{bmatrix} \psi \\ 1 \end{bmatrix}, \quad \text{so} \quad S = \begin{bmatrix} \varphi & \psi \\ 1 & 1 \end{bmatrix}
```

4. **Expand $`\mathbf{u}_0 = c_1\mathbf{v}_1 + c_2\mathbf{v}_2`$:** Solving $`S\mathbf{c} = [1, 0]^T`$ gives $`c_1 = \dfrac{1}{\sqrt{5}},\ c_2 = -\dfrac{1}{\sqrt{5}}`$ (since $`\varphi - \psi = \sqrt{5}`$).

5. **Closed Form:** Reading the second component of $`\mathbf{u}_k = S\Lambda^k \mathbf{c}`$ yields **Binet's Formula**:

```math
\boxed{F_k = \frac{1}{\sqrt{5}}\left[\left(\frac{1 + \sqrt{5}}{2}\right)^k - \left(\frac{1 - \sqrt{5}}{2}\right)^k\right]}
```

*(Check for $`k = 6`$: $`F_6 = 8`$.)*

---

### Example 6: By-Hand $`2 \times 2`$ Singular Value Decomposition $`A = U\Sigma V^T`$ *(Chapter 6)*

**Problem:** Compute the full Singular Value Decomposition $`A = U\Sigma V^T`$ of

```math
A = \begin{bmatrix} 2 & 2 \\ -1 & 1 \end{bmatrix}
```

by hand.

**Solution:**

1. **Form $`A^T A`$ and find right singular vectors ($`V`$) and singular values ($`\Sigma`$):**

```math
A^T A = \begin{bmatrix} 2 & -1 \\ 2 & 1 \end{bmatrix}\begin{bmatrix} 2 & 2 \\ -1 & 1 \end{bmatrix} = \begin{bmatrix} 5 & 3 \\ 3 & 5 \end{bmatrix}
```

* Eigenvalues: $`\operatorname{tr} = 10,\ \det = 16 \implies \lambda_1 = 8,\ \lambda_2 = 2`$.

* Singular values: $`\sigma_1 = \sqrt{8} = 2\sqrt{2}`$ and $`\sigma_2 = \sqrt{2}`$.

* Orthonormal eigenvectors of symmetric $`A^T A`$:

```math
\mathbf{v}_1 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix}, \qquad \mathbf{v}_2 = \frac{1}{\sqrt{2}}\begin{bmatrix} -1 \\ 1 \end{bmatrix}
```

2. **Compute left singular vectors ($`U`$) via $`\mathbf{u}_i = \dfrac{1}{\sigma_i}A\mathbf{v}_i`$:**

```math
\mathbf{u}_1 = \frac{1}{2\sqrt{2}}\begin{bmatrix} 2 & 2 \\ -1 & 1 \end{bmatrix}\frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \qquad \mathbf{u}_2 = \frac{1}{\sqrt{2}}\begin{bmatrix} 2 & 2 \\ -1 & 1 \end{bmatrix}\frac{1}{\sqrt{2}}\begin{bmatrix} -1 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ 1 \end{bmatrix}
```

3. **Assemble $`A = U\Sigma V^T`$:**

```math
\boxed{\begin{bmatrix} 2 & 2 \\ -1 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} 2\sqrt{2} & 0 \\ 0 & \sqrt{2} \end{bmatrix} \begin{bmatrix} 1/\sqrt{2} & 1/\sqrt{2} \\ -1/\sqrt{2} & 1/\sqrt{2} \end{bmatrix}}
```
