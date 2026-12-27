# Chapter 4: Determinants & Linear Transformations

**Course:** Open-Source Linear Algebra (Math B6E — Strang Sequence)  
**Author:** Professor Emeritus Rafael Espericueta (Bakersfield College)  
**License:** CC BY 4.0

---

## 4.1 Determinants & Volume Scaling

Every square matrix has a single number attached to it, its **determinant**, and that one number carries a surprising amount of information. It tells whether the matrix is invertible. It is the factor by which the matrix scales areas and volumes. And in Chapter 5 it will produce the eigenvalues. For a $`2 \times 2`$ matrix it is the number that appeared in the formula for the inverse in Chapter 1:

```math
\det\begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc
```

For larger matrices there are explicit formulas too, but they are long. It is better to start from three properties that pin the determinant down, and let the formulas follow.

### Three defining properties

> **Definition (The determinant).** The determinant $`\det(A)`$ is uniquely defined by three axioms: $`\det(I) = 1`$, sign reversal under row exchange, and linearity in each row separately.

The third property needs a word of explanation. *Linearity in each row separately* means that, with all the other rows held fixed, the determinant is a linear function of any one row. Multiplying a row by $`t`$ multiplies the determinant by $`t`$, and if a row is a sum of two vectors, the determinant is the sum of the two corresponding determinants:

```math
\begin{vmatrix} ta & tb \\ c & d \end{vmatrix} = t\begin{vmatrix} a & b \\ c & d \end{vmatrix}, \qquad \begin{vmatrix} a + a' & b + b' \\ c & d \end{vmatrix} = \begin{vmatrix} a & b \\ c & d \end{vmatrix} + \begin{vmatrix} a' & b' \\ c & d \end{vmatrix}
```

The formula $`ad - bc`$ has all three properties, as a short calculation confirms. Notice what linearity does *not* say. Doubling a whole $`n \times n`$ matrix doubles every row, so $`\det(2A) = 2^n\det(A)`$, not $`2\det(A)`$. And $`\det(A + B)`$ is not $`\det(A) + \det(B)`$.

### What follows from the three properties

Everything else about determinants is a consequence of those three rules.

* **Two equal rows give determinant zero.** Exchange the equal rows: the determinant must change sign, but the matrix has not changed. So $`\det(A) = -\det(A)`$, which forces $`\det(A) = 0`$.

* **Subtracting a multiple of one row from another row does not change the determinant.** By linearity in the row being changed, the new determinant is $`\det(A)`$ minus a multiple of a determinant with two equal rows, and the second term is zero.

* **A zero row gives determinant zero**, by linearity again: multiply the zero row by $`2`$ and nothing changes, yet the determinant doubles.

* **The determinant of a triangular matrix is the product of its diagonal entries.** If those entries are nonzero, row operations of the kind just described clear everything off the diagonal without changing the determinant, and then each diagonal entry factors out of its row, leaving $`\det(I) = 1`$. (If a diagonal entry is zero, elimination produces a zero row, and the determinant and the product are both zero.)

The second and fourth of these turn elimination into a method for computing determinants. Reduce $`A`$ to the triangular matrix $`U`$; the row replacements change nothing, and each row exchange changes the sign. Therefore

```math
\det(A) = \pm\,(\text{product of the pivots})
```

with a minus sign when the number of row exchanges is odd. If elimination comes up one pivot short, $`U`$ has a zero row and the determinant is zero. That proves the first of the three great properties below. The other two take a little longer to prove, and we state them without proof.

> **Theorem (Properties of the determinant).**
>
> * **Invertibility:** $`A`$ is invertible $`\iff \det(A) \neq 0`$.
>
> * **Product & Transpose:** $`\det(AB) = \det(A)\det(B)`$ and $`\det(A^T) = \det(A)`$.
>
> * **Geometry:** $`|\det(A)|`$ is the $`n`$-dimensional volume scaling factor of the linear map $`\mathbf{x} \mapsto A\mathbf{x}`$.

Because $`\det(A^T) = \det(A)`$, every statement about the rows of a determinant is equally true of its columns.

![Two parallelograms on the same base, the vector (3, 1). Their other sides, the vectors (1, 2) and (0, 5/3), end on the same line parallel to the base, so the two parallelograms have the same area.](../figures/la-shear.svg)

*Figure. Why elimination leaves a determinant alone. Subtracting a multiple of the first row from the second slides the far side of the parallelogram along the direction of the first row. The base and the height do not change, so neither does the area. Here the rows (3, 1) and (1, 2) become (3, 1) and (0, 5/3), and the area is 5 both times.*

#### Example 1: A determinant by elimination

The running example of Chapter 1 was reduced to triangular form with no row exchanges:

```math
A = \begin{bmatrix} 2 & 1 & -1 \\ 4 & 5 & -3 \\ -2 & 5 & 3 \end{bmatrix} \longrightarrow U = \begin{bmatrix} 2 & 1 & -1 \\ 0 & 3 & -1 \\ 0 & 0 & 4 \end{bmatrix}
```

So $`\det(A) = (2)(3)(4) = 24`$, and $`A`$ is invertible. The product rule then gives other determinants for free: $`\det(A^{-1}) = 1/24`$, because $`\det(A)\det(A^{-1}) = \det(I) = 1`$; and $`\det(A^2) = 24^2 = 576`$; and $`\det(2A) = 2^3 \cdot 24 = 192`$.

### Cofactors

The three properties also lead to an explicit formula. The **cofactor expansion** along the first row reduces a $`3 \times 3`$ determinant to three $`2 \times 2`$ determinants:

```math
\begin{vmatrix} a & b & c \\ d & e & f \\ g & h & i \end{vmatrix} = a\begin{vmatrix} e & f \\ h & i \end{vmatrix} - b\begin{vmatrix} d & f \\ g & i \end{vmatrix} + c\begin{vmatrix} d & e \\ g & h \end{vmatrix}
```

Each entry of the row is multiplied by the determinant of what is left when its row and column are deleted, with signs alternating $`+, -, +`$. The same expansion works along any row or column, with the sign $`(-1)^{i+j}`$ attached to the entry in row $`i`$, column $`j`$, and it works for any size, reducing an $`n \times n`$ determinant to $`n`$ determinants of size $`n - 1`$.

#### Example 2: The same determinant by cofactors

Expanding the determinant of Example 1 along its first row:

```math
\det(A) = 2\begin{vmatrix} 5 & -3 \\ 5 & 3 \end{vmatrix} - 1\begin{vmatrix} 4 & -3 \\ -2 & 3 \end{vmatrix} + (-1)\begin{vmatrix} 4 & 5 \\ -2 & 5 \end{vmatrix} = 2(30) - (6) - (30) = 24
```

It agrees with the product of the pivots. For a $`3 \times 3`$ matrix the two methods cost about the same. For a large matrix there is no contest: cofactors need on the order of $`n!`$ multiplications, elimination about $`n^3/3`$. Cofactors earn their keep on small matrices, on matrices with many zeros, and in proofs. The worked example for this chapter uses them on a matrix with a pattern.

### Determinants, areas and volumes

A $`2 \times 2`$ matrix $`A`$ sends the unit square to a parallelogram whose sides are the columns of $`A`$, and the area of that parallelogram is $`|\det(A)|`$.

![The unit square and the parallelogram spanned by the vectors (3, 1) and (1, 2), five times its area.](../figures/la-determinant-area.svg)

*Figure. The determinant as an area factor. The matrix with columns (3, 1) and (1, 2) carries the unit square to the parallelogram on those columns, whose area is |det A| = 3·2 − 1·1 = 5.*

The reason is that area obeys the same three rules as the determinant, apart from the sign. The unit square has area $`1`$. Stretching one side by $`t`$ multiplies the area by $`t`$. And sliding one side parallel to the other, which is what subtracting a multiple of one row from another does, leaves the base and the height unchanged, and with them the area. Rules that determine a quantity uniquely can only be describing one quantity.

The sign of the determinant has a meaning as well: it is negative when the transformation flips the plane over, turning a counter-clockwise loop into a clockwise one, as a reflection does.

Because *every* region can be filled with tiny squares, and each one is scaled by the same factor, the matrix multiplies all areas by $`|\det(A)|`$, not only the area of the unit square. In three dimensions the columns of $`A`$ span a slanted box, a *parallelepiped*, of volume $`|\det(A)|`$. And $`\det(A) = 0`$ gets a geometric meaning: the box is flattened into a plane or a line, so the matrix squashes space into something of lower dimension, and no inverse can undo that.

This is also where the extra factor in a change of variables in a multiple integral comes from. Polar coordinates $`x = r\cos\theta`$, $`y = r\sin\theta`$ stretch a small rectangle of the $`r\theta`$-plane by the determinant of the matrix of partial derivatives,

```math
\begin{vmatrix} \cos\theta & -r\sin\theta \\ \sin\theta & r\cos\theta \end{vmatrix} = r\cos^2\theta + r\sin^2\theta = r
```

which is why $`dx\,dy`$ becomes $`r\,dr\,d\theta`$.

### Two formulas of mainly theoretical interest

Cofactors give a formula for the inverse of a matrix and for the solution of a linear system. If $`C`$ is the matrix of cofactors of $`A`$, then

```math
A^{-1} = \frac{1}{\det(A)}\,C^T
```

and for a $`2 \times 2`$ matrix this is the formula of Chapter 1. **Cramer's rule** solves $`A\mathbf{x} = \mathbf{b}`$ one unknown at a time: $`x_j = \det(B_j)/\det(A)`$, where $`B_j`$ is the matrix $`A`$ with its column $`j`$ replaced by $`\mathbf{b}`$.

#### Example 3: Cramer's rule

For the first system of Chapter 1, $`2x - y = 1`$ and $`x + y = 5`$, the determinant of the coefficient matrix is $`(2)(1) - (-1)(1) = 3`$, and

```math
x = \frac{1}{3}\begin{vmatrix} 1 & -1 \\ 5 & 1 \end{vmatrix} = \frac{6}{3} = 2, \qquad y = \frac{1}{3}\begin{vmatrix} 2 & 1 \\ 1 & 5 \end{vmatrix} = \frac{9}{3} = 3
```

Both formulas are valuable because they show exactly how a solution depends on the data: every entry is a ratio of determinants. Neither is a practical way to compute with large matrices. Elimination is.

## 4.2 Linear Transformations & Change of Basis

So far a matrix has been a table of coefficients. But a matrix also *does* something: it takes each vector $`\mathbf{x}`$ to a new vector $`A\mathbf{x}`$. This section looks at matrices as transformations, and at what happens to the matrix when the coordinates are changed.

### Linear transformations

> **Definition (Linear transformation).** A map $`T: V \to W`$ is **linear** if $`T(c\mathbf{u} + d\mathbf{v}) = cT(\mathbf{u}) + dT(\mathbf{v})`$.

A linear transformation respects linear combinations: transforming a combination gives the same combination of the transformed vectors. In particular $`T(\mathbf{0}) = \mathbf{0}`$, straight lines go to straight lines (or to single points), and equally spaced points stay equally spaced.

Some transformations that are linear:

* Multiplication by a matrix, $`T(\mathbf{x}) = A\mathbf{x}`$, by the rules of matrix arithmetic.

* A rotation of the plane about the origin; a reflection across a line through the origin; a projection onto a line or a plane through the origin.

* Differentiation, on a space of polynomials or of functions: $`(cp + dq)' = cp' + dq'`$.

And some that are not: a shift $`T(\mathbf{x}) = \mathbf{x} + \mathbf{v}_0`$, which moves the origin; the length $`T(\mathbf{x}) = \|\mathbf{x}\|`$; anything that squares the components.

### The matrix of a linear transformation

The key fact is that **a linear transformation is completely determined by what it does to a basis.** If $`\mathbf{x} = c_1\mathbf{v}_1 + \dots + c_n\mathbf{v}_n`$, then linearity gives $`T(\mathbf{x}) = c_1T(\mathbf{v}_1) + \dots + c_nT(\mathbf{v}_n)`$, so the $`n`$ vectors $`T(\mathbf{v}_j)`$ are all there is to know.

For a transformation of $`\mathbb{R}^n`$ into $`\mathbb{R}^m`$ and the standard basis, this says that $`T(\mathbf{x}) = A\mathbf{x}`$, where **the columns of $`A`$ are the vectors $`T(\mathbf{e}_1), \dots, T(\mathbf{e}_n)`$.** Every linear transformation between these spaces is multiplication by a matrix, its **standard matrix**. To find it, ask where the basis vectors go. For a rotation of the plane through the angle $`\theta`$, the picture below answers the question, and the standard matrix is

```math
R_\theta = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}
```

![The unit square and its image after a rotation through 45 degrees, with the images of the two standard basis vectors drawn as arrows.](../figures/la-rotation.svg)

*Figure. A linear transformation is known completely by what it does to a basis. Rotation through θ sends e₁ to (cos θ, sin θ) and e₂ to (−sin θ, cos θ); those two images are the columns of its matrix. The unit square turns without changing area, so the determinant is 1.*

The same recipe works for any vector spaces and any bases. Relative to bases $`\mathcal{B}`$ and $`\mathcal{C}`$, $`T`$ is represented by a matrix whose columns are the coordinates of $`T(\mathbf{b}_j)`$: apply $`T`$ to each vector of the basis $`\mathcal{B}`$ of $`V`$, and write the result in terms of the basis $`\mathcal{C}`$ of $`W`$.

#### Example 4: The derivative as a matrix

Let $`V`$ be the space of polynomials of degree at most two, with basis $`1, t, t^2`$, and let $`T`$ be differentiation, which takes $`V`$ into itself. It sends the basis vectors to $`0`$, $`1`$ and $`2t`$. Written in the same basis, those have coordinates $`(0, 0, 0)`$, $`(1, 0, 0)`$ and $`(0, 2, 0)`$, and these are the columns of the matrix:

```math
D = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{bmatrix}
```

To differentiate $`p(t) = 5 + 3t - 4t^2`$, multiply its coordinate vector $`(5, 3, -4)`$ by $`D`$. The result is $`(3, -8, 0)`$, the coordinate vector of $`p'(t) = 3 - 8t`$.

The four subspaces of $`D`$ say familiar things about calculus. Its null space consists of the constants, the polynomials whose derivative is zero. Its column space consists of the polynomials of degree at most one. The dimensions are $`1 + 2 = 3`$, as the Rank–Nullity Theorem requires. And $`D`$ is singular: differentiation cannot be undone without a constant of integration.

### Composition is matrix multiplication

If $`S`$ has matrix $`B`$ and $`T`$ has matrix $`A`$, then doing $`S`$ first and $`T`$ second sends $`\mathbf{x}`$ to $`A(B\mathbf{x}) = (AB)\mathbf{x}`$. The composite transformation has matrix $`AB`$. This is the real reason matrix multiplication is defined the way it is, and why its order matters.

Rotations show it nicely. Rotating through $`\beta`$ and then through $`\alpha`$ is a rotation through $`\alpha + \beta`$, so $`R_\alpha R_\beta = R_{\alpha+\beta}`$. Multiplying out the left-hand side and comparing entries gives the addition formulas of trigonometry, $`\cos(\alpha + \beta) = \cos\alpha\cos\beta - \sin\alpha\sin\beta`$ and its partner for the sine. In the same way the inverse transformation has the inverse matrix: rotating back through $`-\theta`$ gives $`R_\theta^{-1} = R_{-\theta}`$, which is the transpose of $`R_\theta`$.

### Change of basis and similar matrices

One transformation has many matrices, one for each choice of basis. How are they related?

Let the columns of a matrix $`P`$ be the vectors of a new basis of $`\mathbb{R}^n`$. If a vector has coordinates $`\mathbf{x}'`$ in the new basis, then it is the combination $`P\mathbf{x}'`$ of the new basis vectors, so its standard coordinates are $`\mathbf{x} = P\mathbf{x}'`$. Now take a transformation with standard matrix $`A`$. To apply it to a vector given in the new coordinates, convert to standard coordinates (multiply by $`P`$), apply $`A`$, and convert back (multiply by $`P^{-1}`$).

> **Definition (Similar matrices).** Changing basis on $`V \to V`$ produces a **similar matrix**:
>
> ```math
> A' = P^{-1} A P
> ```
>
> Similar matrices share the same determinant, trace, rank, and eigenvalues.

Similar matrices describe the same transformation in different coordinates, so they must agree on everything that belongs to the transformation itself and not to the coordinates. The determinant is an example: $`\det(P^{-1}AP) = \det(P^{-1})\det(A)\det(P) = \det(A)`$. So is the rank, which multiplication by invertible matrices does not change. The **trace** is the sum of the diagonal entries, and Chapter 5 will show why it too is shared, along with the eigenvalues.

#### Example 5: A projection in a better basis

The matrix that projects onto the line through $`(4, 2)`$, which is also the line through $`(2, 1)`$, was found in Example 3 of Chapter 3:

```math
A = \frac{1}{5}\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}
```

Choose a basis that suits the transformation: $`\mathbf{b}_1 = (2, 1)`$ along the line and $`\mathbf{b}_2 = (-1, 2)`$ perpendicular to it. The projection leaves $`\mathbf{b}_1`$ alone and sends $`\mathbf{b}_2`$ to zero, so in this basis its matrix should have the columns $`(1, 0)`$ and $`(0, 0)`$. The formula agrees. With the new basis vectors in the columns of $`P`$,

```math
P = \begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix}, \qquad P^{-1} = \frac{1}{5}\begin{bmatrix} 2 & 1 \\ -1 & 2 \end{bmatrix}, \qquad P^{-1}AP = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}
```

The two matrices look nothing alike, yet both have determinant $`0`$, trace $`1`$ and rank $`1`$, as similar matrices must. In the right basis the transformation is transparent: keep the first coordinate, discard the second.

That raises the question behind the whole of the next chapter. Given a matrix, is there a basis in which it becomes diagonal, and how do we find it? The answer is a basis of *eigenvectors*.
