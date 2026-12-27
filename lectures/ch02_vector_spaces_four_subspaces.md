# Chapter 2: Vector Spaces, Basis & The Four Fundamental Subspaces

**Course:** Open-Source Linear Algebra (Math B6E — Strang Sequence)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** CC BY 4.0

---

## 2.1 Vector Spaces, Subspaces, Span, Independence & Basis

A subset $`W \subseteq V`$ is a **subspace** if it contains $`\mathbf{0}`$ and is closed under vector addition and scalar multiplication.

* **Span:** All linear combinations $`c_1\mathbf{v}_1 + \dots + c_k\mathbf{v}_k`$.

* **Linear Independence:** $`c_1\mathbf{v}_1 + \dots + c_k\mathbf{v}_k = \mathbf{0} \implies c_1 = \dots = c_k = 0`$.

* **Basis & Dimension:** A linearly independent spanning set; every basis of $`V`$ has the same cardinality $`\dim(V)`$.

## 2.2 Strang's Four Fundamental Subspaces

Every $`m \times n`$ matrix $`A`$ of rank $`r`$ defines four subspaces—two in $`\mathbb{R}^n`$ and two in $`\mathbb{R}^m`$:

| Subspace | Ambient Space | Dimension | How to Find a Basis |
|---|---|---|---|
| **Row Space** $`\text{Row}(A) = \text{Col}(A^T)`$ | $`\mathbb{R}^n`$ | $`r`$ | Nonzero rows of $`\text{RREF}(A)`$ |
| **Null Space** $`\text{Null}(A)`$ | $`\mathbb{R}^n`$ | $`n - r`$ | Special solutions (one per free variable) |
| **Column Space** $`\text{Col}(A)`$ | $`\mathbb{R}^m`$ | $`r`$ | Pivot columns of the **original** $`A`$ |
| **Left Null Space** $`\text{Null}(A^T)`$ | $`\mathbb{R}^m`$ | $`m - r`$ | Special solutions of $`A^T\mathbf{y} = \mathbf{0}`$ |

* **Rank-Nullity Theorem:** $`\dim(\text{Col}(A)) + \dim(\text{Null}(A)) = r + (n - r) = n`$.

* **Complete Solution to $`A\mathbf{x} = \mathbf{b}`$:** $`\mathbf{x} = \mathbf{x}_p + \mathbf{x}_n`$, where $`\mathbf{x}_p`$ is one particular solution and $`\mathbf{x}_n \in \text{Null}(A)`$. *(Verify all four subspaces in **Lab 2**.)*

![Two panels. On the left, in R n, the row space and null space of A as perpendicular lines; on the right, in R m, the column space and left null space as perpendicular lines. Arrows show A carrying the row space to the column space and the null space to zero.](../figures/la-four-subspaces.svg)

*Figure. The four subspaces in one schematic, each drawn as a line. In ℝⁿ the row space and the null space meet at right angles; in ℝᵐ so do the column space and the left null space. A carries the row space onto the column space and sends the null space to zero.*

![Two parallel lines: the null space through the origin and the solution set through the particular solution x p. A vector x n from the null space, added to x p, gives another solution.](../figures/la-complete-solution.svg)

*Figure. The complete solution, here for the single equation x + 2y = 4. The null space is the line through the origin; the solutions form the parallel line through one particular solution. Every solution is that particular solution plus something from the null space.*
