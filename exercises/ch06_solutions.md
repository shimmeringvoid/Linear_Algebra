# Chapter 6 Solutions

### Exercise 1

A symmetric matrix is positive definite exactly when all of its eigenvalues are positive.

**The characteristic equation.**

```math
\det(S - \lambda I) =
\begin{vmatrix} 2 - \lambda & -1 \\ -1 & 2 - \lambda \end{vmatrix}
= (2 - \lambda)^2 - 1
```

*Expand and factor.*

```math
\begin{aligned}
(2 - \lambda)^2 - 1 &= \lambda^2 - 4\lambda + 3 \\
&= (\lambda - 1)(\lambda - 3)
\end{aligned}
```

**The eigenvalues.**

```math
\lambda_1 = 3 \qquad\text{and}\qquad \lambda_2 = 1
```

**Check.** Their sum is the trace, $`3 + 1 = 4 = 2 + 2`$, and their product is the determinant, $`3 \cdot 1 = 3 = (2)(2) - (-1)(-1)`$.

**Conclusion.** Both eigenvalues are positive, so $`S`$ is **positive definite**.

**The same conclusion from the energy.** A positive definite matrix has $`\mathbf{x}^T S\,\mathbf{x} \gt 0`$ for every nonzero $`\mathbf{x}`$. Here

```math
\begin{aligned}
\mathbf{x}^T S\,\mathbf{x} &= 2x_1^2 - 2x_1x_2 + 2x_2^2 \\
&= x_1^2 + x_2^2 + (x_1 - x_2)^2
\end{aligned}
```

A sum of squares is never negative, and it is zero only when $`x_1 = x_2 = 0`$.

### Exercise 2

**The best rank-$`1`$ approximation.** The singular value decomposition writes $`A`$ as a sum of rank-$`1`$ pieces, one for each singular value, in order of importance:

```math
A = \sigma_1\,\mathbf{u}_1\mathbf{v}_1^T + \sigma_2\,\mathbf{u}_2\mathbf{v}_2^T + \sigma_3\,\mathbf{u}_3\mathbf{v}_3^T
```

By the Eckart-Young-Mirsky Theorem, the best rank-$`1`$ approximation keeps only the first piece:

```math
A_1 = \sigma_1\,\mathbf{u}_1\mathbf{v}_1^T
```

**The error.** What is left out is the rest of the sum:

```math
A - A_1 = \sigma_2\,\mathbf{u}_2\mathbf{v}_2^T + \sigma_3\,\mathbf{u}_3\mathbf{v}_3^T
```

The singular values of this matrix are $`\sigma_2`$ and $`\sigma_3`$.

**Its Frobenius norm.** The Frobenius norm of a matrix is the square root of the sum of the squares of its singular values:

```math
\begin{aligned}
\Vert A - A_1 \Vert_F &= \sqrt{\sigma_2^2 + \sigma_3^2} \\
&= \sqrt{3^2 + 1^2} \\
&= \sqrt{10}
\end{aligned}
```

The error is $`\sqrt{10} \approx 3.16`$.

**How good is the approximation?** Compare the error with the size of $`A`$ itself:

```math
\Vert A \Vert_F = \sqrt{10^2 + 3^2 + 1^2} = \sqrt{110} \approx 10.49
```

The single piece $`A_1`$ leaves out about $`30\%`$ of the norm of $`A`$, since $`\sqrt{10/110} \approx 0.30`$. In terms of squares, it captures $`\dfrac{100}{110} \approx 91\%`$ of the sum $`\sigma_1^2 + \sigma_2^2 + \sigma_3^2`$.
