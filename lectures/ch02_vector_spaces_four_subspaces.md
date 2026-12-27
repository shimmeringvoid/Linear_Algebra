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
