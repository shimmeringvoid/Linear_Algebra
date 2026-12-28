# Chapter 5 Solutions

### Exercise 1

**The eigenvalues.** They are the roots of the characteristic equation $`\det(M - \lambda I) = 0`$. For a $`2 \times 2`$ matrix this equation is

```math
\lambda^2 - \operatorname{tr}(M)\,\lambda + \det(M) = 0
```

*The trace and the determinant.*

```math
\begin{aligned}
\operatorname{tr}(M) &= 0.8 + 0.7 = 1.5 \\[4pt]
\det(M) &= (0.8)(0.7) - (0.3)(0.2) \\
&= 0.56 - 0.06 = 0.5
\end{aligned}
```

*The characteristic equation.*

```math
\lambda^2 - 1.5\,\lambda + 0.5 = 0
```

*Factor it.*

```math
(\lambda - 1)(\lambda - 0.5) = 0
```

So the eigenvalues are

```math
\lambda_1 = 1 \qquad\text{and}\qquad \lambda_2 = 0.5
```

An eigenvalue of $`1`$ was to be expected: every Markov matrix has one, because each of its columns adds up to $`1`$.

**The steady state.** The steady-state vector $`\mathbf{q}`$ is the eigenvector for $`\lambda_1 = 1`$, scaled so that its entries add up to $`1`$. It satisfies $`(M - I)\,\mathbf{q} = \mathbf{0}`$:

```math
\begin{bmatrix} -0.2 & 0.3 \\ 0.2 & -0.3 \end{bmatrix}
\begin{bmatrix} q_1 \\ q_2 \end{bmatrix}
=
\begin{bmatrix} 0 \\ 0 \end{bmatrix}
```

The two rows say the same thing. The first one gives

```math
-0.2\,q_1 + 0.3\,q_2 = 0 \qquad\Longrightarrow\qquad q_1 = 1.5\,q_2
```

*Make the entries add up to $`1`$.*

```math
\begin{aligned}
q_1 + q_2 &= 1 \\
1.5\,q_2 + q_2 &= 1 \\
2.5\,q_2 &= 1 \\
q_2 &= 0.4
\end{aligned}
```

Then $`q_1 = 1.5\,(0.4) = 0.6`$, and

```math
\mathbf{q} = \begin{bmatrix} 0.6 \\ 0.4 \end{bmatrix}
```

**Check.** Multiplying by $`M`$ leaves $`\mathbf{q}`$ unchanged:

```math
\begin{aligned}
M\mathbf{q} &= \begin{bmatrix} (0.8)(0.6) + (0.3)(0.4) \\ (0.2)(0.6) + (0.7)(0.4) \end{bmatrix} \\[6pt]
&= \begin{bmatrix} 0.48 + 0.12 \\ 0.12 + 0.28 \end{bmatrix} = \begin{bmatrix} 0.6 \\ 0.4 \end{bmatrix}
\end{aligned}
```

### Exercise 2

**The second eigenvector.** Exercise 1 found $`\lambda_1 = 1`$ with eigenvector $`\mathbf{q}`$. For $`\lambda_2 = 0.5`$, solve $`(M - 0.5\,I)\,\mathbf{v}_2 = \mathbf{0}`$:

```math
\begin{bmatrix} 0.3 & 0.3 \\ 0.2 & 0.2 \end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \end{bmatrix}
=
\begin{bmatrix} 0 \\ 0 \end{bmatrix}
\qquad\Longrightarrow\qquad
\mathbf{v}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}
```

**Powers of $`M`$.** With the eigenvectors in the columns of $`P`$ and the eigenvalues on the diagonal of $`D`$,

```math
M = PDP^{-1} \qquad\Longrightarrow\qquad M^k = PD^kP^{-1}
```

All the inner factors $`P^{-1}P`$ cancel. A power of a diagonal matrix is found entry by entry:

```math
D^k = \begin{bmatrix} 1^k & 0 \\ 0 & (0.5)^k \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & (0.5)^k \end{bmatrix}
```

**What happens to a starting vector.** Write the starting vector as a combination of the two eigenvectors:

```math
\mathbf{u}_0 = c_1\,\mathbf{q} + c_2\,\mathbf{v}_2
```

Each multiplication by $`M`$ multiplies each eigenvector by its eigenvalue. After $`k`$ steps,

```math
M^k\mathbf{u}_0 = c_1\,(1)^k\,\mathbf{q} + c_2\,(0.5)^k\,\mathbf{v}_2
```

**Let $`k \to \infty`$.** The first term never changes. The second is halved at every step and dies away:

```math
(0.5)^k \to 0 \qquad\Longrightarrow\qquad M^k\mathbf{u}_0 \to c_1\,\mathbf{q}
```

**Why $`c_1 = 1`$.** Add up the entries on both sides of $`\mathbf{u}_0 = c_1\,\mathbf{q} + c_2\,\mathbf{v}_2`$. The entries of $`\mathbf{u}_0`$ add up to $`1`$, because it is a probability vector. So do the entries of $`\mathbf{q}`$. The entries of $`\mathbf{v}_2`$ add up to $`1 - 1 = 0`$. Therefore

```math
1 = c_1\cdot 1 + c_2\cdot 0 \qquad\Longrightarrow\qquad c_1 = 1
```

**Conclusion.** For every starting probability vector,

```math
M^k\mathbf{u}_0 \to \mathbf{q} = \begin{bmatrix} 0.6 \\ 0.4 \end{bmatrix}
```

The steady state does not depend on where the chain starts. The eigenvalue $`0.5`$ sets the speed: the distance from the steady state is halved at every step.
