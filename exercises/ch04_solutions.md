# Chapter 4 Solutions

### Exercise 1

**The determinant.** For a $`2 \times 2`$ matrix, multiply the diagonal entries and subtract the product of the other two:

```math
\det\begin{bmatrix} a & b \\ c & d \end{bmatrix} = ad - bc
```

Here

```math
\det(A) = (3)(2) - (1)(1) = 6 - 1 = 5
```

**The scaling of areas.** A linear transformation of the plane multiplies every area by the absolute value of its determinant:

```math
\vert \det(A) \vert = 5
```

So $`T`$ scales areas by a factor of $`5`$.

**A picture of it.** The unit square, of area $`1`$, has sides $`\mathbf{e}_1`$ and $`\mathbf{e}_2`$. The transformation sends them to the columns of $`A`$:

```math
T(\mathbf{e}_1) = \begin{bmatrix} 3 \\ 1 \end{bmatrix}
\qquad\text{and}\qquad
T(\mathbf{e}_2) = \begin{bmatrix} 1 \\ 2 \end{bmatrix}
```

The square becomes the parallelogram with those two sides, and the area of that parallelogram is $`5`$. The determinant is positive, so the transformation does not flip the plane over.

### Exercise 2

**The standard matrix.** The columns of the standard matrix are the images of $`\mathbf{e}_1`$ and $`\mathbf{e}_2`$.

Rotating $`\mathbf{e}_1 = (1, 0)`$ counterclockwise by $`\theta`$ gives the point at angle $`\theta`$ on the unit circle. Rotating $`\mathbf{e}_2 = (0, 1)`$ gives the point at angle $`\theta + \dfrac{\pi}{2}`$:

```math
T(\mathbf{e}_1) = \begin{bmatrix} \cos\theta \\ \sin\theta \end{bmatrix}
\qquad\text{and}\qquad
T(\mathbf{e}_2) = \begin{bmatrix} -\sin\theta \\ \cos\theta \end{bmatrix}
```

So the rotation matrix is

```math
R_\theta = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}
```

**At $`\theta = \dfrac{\pi}{4}`$.** Both the sine and the cosine equal $`\dfrac{\sqrt{2}}{2}`$:

```math
R_{\pi/4} = \begin{bmatrix} \dfrac{\sqrt{2}}{2} & -\dfrac{\sqrt{2}}{2} \\[10pt] \dfrac{\sqrt{2}}{2} & \dfrac{\sqrt{2}}{2} \end{bmatrix}
= \frac{\sqrt{2}}{2}\begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}
```

**The determinant.**

```math
\begin{aligned}
\det\left(R_{\pi/4}\right) &= \frac{\sqrt{2}}{2}\cdot\frac{\sqrt{2}}{2} - \left(-\frac{\sqrt{2}}{2}\right)\cdot\frac{\sqrt{2}}{2} \\[4pt]
&= \frac{1}{2} + \frac{1}{2} \\[4pt]
&= 1
\end{aligned}
```

**Why it had to be $`1`$.** For any angle the same computation gives

```math
\det(R_\theta) = \cos^2\theta + \sin^2\theta = 1
```

A rotation moves shapes without stretching them or flipping them over, so it leaves every area unchanged.
