# Open-Source Linear Algebra (Math B6E) — Strang-Aligned Edition

**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**Repository:** `shimmeringvoid/linear-algebra`  
**License:** CC BY 4.0 (text/curriculum) | MIT License (Python code)

An open-source Linear Algebra curriculum modeled on Gilbert Strang's classic *Introduction to Linear Algebra* sequence—progressing from the column picture and $`A = LU`$, through the **Four Fundamental Subspaces**, **Orthogonality & Least Squares**, **Determinants & Linear Transformations**, **Eigenvalues & Markov Chains**, to **Symmetric Matrices & SVD**—paired with executable Python Jupyter Notebooks (`SymPy`, `NumPy`, `SciPy`, `Matplotlib`, `Plotly`).

---

## Course Structure (Strang Sequence)

| Chapter | Topic | Lecture Notes | Exercises & Solutions |
| :-: |---|---|---|
| **1** | Linear Systems, Column Picture & $`A = LU`$ | [`ch01_linear_systems_elimination_lu.md`](lectures/ch01_linear_systems_elimination_lu.md) | [`ch01`](exercises/ch01_exercises.md) / [`sol`](exercises/ch01_solutions.md) |
| **2** | Vector Spaces & The Four Fundamental Subspaces | [`ch02_vector_spaces_four_subspaces.md`](lectures/ch02_vector_spaces_four_subspaces.md) | [`ch02`](exercises/ch02_exercises.md) / [`sol`](exercises/ch02_solutions.md) |
| **3** | Orthogonality, Projections, Least Squares & $`A = QR`$ | [`ch03_orthogonality_projections_least_squares.md`](lectures/ch03_orthogonality_projections_least_squares.md) | [`ch03`](exercises/ch03_exercises.md) / [`sol`](exercises/ch03_solutions.md) |
| **4** | Determinants & Linear Transformations | [`ch04_determinants_linear_transformations.md`](lectures/ch04_determinants_linear_transformations.md) | [`ch04`](exercises/ch04_exercises.md) / [`sol`](exercises/ch04_solutions.md) |
| **5** | Eigenvalues, Diagonalization & Markov Chains | [`ch05_eigenvalues_diagonalization_markov.md`](lectures/ch05_eigenvalues_diagonalization_markov.md) | [`ch05`](exercises/ch05_exercises.md) / [`sol`](exercises/ch05_solutions.md) |
| **6** | Symmetric Matrices, Positive Definiteness & SVD | [`ch06_symmetric_matrices_svd.md`](lectures/ch06_symmetric_matrices_svd.md) | [`ch06`](exercises/ch06_exercises.md) / [`sol`](exercises/ch06_solutions.md) |

## Python Lab Suite (`labs/`)

- **Lab 1:** Gaussian Elimination, RREF, $`A = LU`$ & Hilbert Matrix Conditioning
- **Lab 2:** The Four Fundamental Subspaces, Orthogonality & Rank-Nullity
- **Lab 3:** Projections, Least-Squares Regression & $`A = QR`$ Factorization
- **Lab 4:** Eigenvalues, Diagonalization ($`A^k = PDP^{-1}`$) & Markov Chains
- **Lab 5:** Singular Value Decomposition (SVD), Eckart-Young Theorem & Image Compression

## Local Setup (Ubuntu / Conda)

```bash
conda env create -f environment.yml
conda activate linear-algebra-env
jupyter lab
```
