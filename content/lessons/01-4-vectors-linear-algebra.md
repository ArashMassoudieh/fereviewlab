---
{"slug": "mathematics-statistics-4-vectors", "domain": "MTH", "part": 4,
 "title": "Vectors and Linear Algebra",
 "summary": "Vector components, unit vectors, direction cosines, dot and cross products (angles, projections, work, moments), then matrices, determinants, 2×2 inverses, Cramer's rule, and eigenvalues.",
 "sort_order": 1, "reading_minutes": 20,
 "videos": [
            {"title": "FE review: vectors, dot and cross products", "url": "https://www.youtube.com/watch?v=L3-wBuDA4TA", "minutes": 13}],
 "quiz": {"name": "Mathematics and Statistics quiz", "num_questions": 25, "time_limit_minutes": 75,
          "description": "25 FE-style questions on mathematics and statistics, about 3 minutes each"}}
---
Vectors carry Statics, Dynamics, and Mechanics of Materials, so a few minutes here pays off well beyond the math questions. Matrices show up less often on the FE, but a determinant or a small linear system is a quick point if you know the recipe and your calculator.

## 4.1 Components, magnitude, and unit vectors

A vector in three dimensions is written with the unit vectors \(\mathbf i\), \(\mathbf j\), \(\mathbf k\) along x, y, and z:

\[\mathbf A = A_x\mathbf i + A_y\mathbf j + A_z\mathbf k \qquad |\mathbf A| = \sqrt{A_x^2 + A_y^2 + A_z^2}\]

Dividing a vector by its magnitude gives the **unit vector** in its direction, \(\mathbf u_A = \mathbf A/|\mathbf A|\). Its components are the **direction cosines**, the cosines of the angles the vector makes with each axis:

\[\cos\theta_x = \frac{A_x}{|\mathbf A|} \qquad \cos\theta_y = \frac{A_y}{|\mathbf A|} \qquad \cos\theta_z = \frac{A_z}{|\mathbf A|} \qquad \cos^2\theta_x + \cos^2\theta_y + \cos^2\theta_z = 1\]

Vectors add and subtract component by component: \(\mathbf A + \mathbf B = (A_x + B_x)\mathbf i + (A_y + B_y)\mathbf j + (A_z + B_z)\mathbf k\).

> **Example 4.1.** For \(\mathbf A = 3\mathbf i + 4\mathbf j - 12\mathbf k\), find the magnitude, the unit vector, and the angle with the z-axis.
>
> \(|\mathbf A| = \sqrt{9 + 16 + 144} = \sqrt{169} = 13\).
>
> \(\mathbf u_A = \tfrac{3}{13}\mathbf i + \tfrac{4}{13}\mathbf j - \tfrac{12}{13}\mathbf k = 0.231\mathbf i + 0.308\mathbf j - 0.923\mathbf k\).
>
> \(\theta_z = \cos^{-1}(-12/13) = 157.4°\). The vector points mostly downward.

A force of known magnitude along a known line (a cable from one point to another, say) is written as magnitude × unit vector, with the unit vector built from the coordinate differences between the two points.

**Check yourself 4.1.** Find the magnitude and unit vector of \(\mathbf B = 6\mathbf i - 2\mathbf j + 3\mathbf k\).

<details class="check" markdown="1">
<summary>Show answer</summary>

\(|\mathbf B| = \sqrt{36 + 4 + 9} = 7\), so \(\mathbf u_B = \tfrac{6}{7}\mathbf i - \tfrac{2}{7}\mathbf j + \tfrac{3}{7}\mathbf k\).
</details>

## 4.2 The dot product

The dot (scalar) product multiplies matching components and adds them. The result is a **number**:

\[\mathbf A \cdot \mathbf B = A_xB_x + A_yB_y + A_zB_z = |\mathbf A||\mathbf B|\cos\theta\]

That gives three common uses:

* **Angle between two vectors:** \(\cos\theta = \dfrac{\mathbf A \cdot \mathbf B}{|\mathbf A||\mathbf B|}\). If \(\mathbf A \cdot \mathbf B = 0\), the vectors are perpendicular.
* **Projection** (the component of \(\mathbf A\) along \(\mathbf B\)): \(A_B = \mathbf A \cdot \mathbf u_B = \dfrac{\mathbf A \cdot \mathbf B}{|\mathbf B|}\).
* **Work** done by a constant force over a displacement: \(W = \mathbf F \cdot \mathbf d\).

![Dot and cross products](/static/figures/mth/les-vector-dot-cross.svg)

> **Example 4.2.** For \(\mathbf A = 2\mathbf i + 3\mathbf j - \mathbf k\) and \(\mathbf B = \mathbf i - 2\mathbf j + 4\mathbf k\), find the angle between them and the projection of \(\mathbf A\) onto \(\mathbf B\).
>
> \(\mathbf A \cdot \mathbf B = 2(1) + 3(-2) + (-1)(4) = -8\). \(|\mathbf A| = \sqrt{14} = 3.742\) and \(|\mathbf B| = \sqrt{21} = 4.583\).
>
> \(\cos\theta = -8/[(3.742)(4.583)] = -0.4666\), so \(\theta = 117.8°\).
>
> Projection: \(-8/4.583 = -1.75\). The negative sign means the component of \(\mathbf A\) points opposite to \(\mathbf B\).

**Check yourself 4.2.** A force \(\mathbf F = 10\mathbf i + 5\mathbf j\) N moves an object through \(\mathbf d = 3\mathbf i + 4\mathbf j\) m. How much work does it do?

<details class="check" markdown="1">
<summary>Show answer</summary>

\(W = \mathbf F \cdot \mathbf d = 10(3) + 5(4) = 50\ \text{J}\).
</details>

## 4.3 The cross product

The cross (vector) product gives a **vector** perpendicular to both \(\mathbf A\) and \(\mathbf B\), with direction from the right-hand rule and magnitude \(|\mathbf A||\mathbf B|\sin\theta\). Compute it as a determinant:

\[\mathbf A \times \mathbf B = \begin{vmatrix} \mathbf i & \mathbf j & \mathbf k \\ A_x & A_y & A_z \\ B_x & B_y & B_z \end{vmatrix} = (A_yB_z - A_zB_y)\mathbf i - (A_xB_z - A_zB_x)\mathbf j + (A_xB_y - A_yB_x)\mathbf k\]

Key properties: \(\mathbf A \times \mathbf B = -\mathbf B \times \mathbf A\) (order matters), and \(\mathbf A \times \mathbf A = 0\). The magnitude \(|\mathbf A \times \mathbf B|\) is the **area of the parallelogram** the two vectors span. Half of it is the area of the triangle.

The most important civil application is the **moment of a force** about a point: \(\mathbf M_O = \mathbf r \times \mathbf F\), where \(\mathbf r\) runs from O to any point on the force's line of action.

![Moment as a cross product](/static/figures/mth/les-moment-cross.svg)

> **Example 4.3.** A force \(\mathbf F = 2\mathbf i - 3\mathbf j + 4\mathbf k\) kN acts at point P, located at \(\mathbf r = 3\mathbf i + \mathbf j\) m from O. Find the moment about O.
>
> \[\mathbf M_O = \begin{vmatrix} \mathbf i & \mathbf j & \mathbf k \\ 3 & 1 & 0 \\ 2 & -3 & 4 \end{vmatrix} = (4 - 0)\mathbf i - (12 - 0)\mathbf j + (-9 - 2)\mathbf k = 4\mathbf i - 12\mathbf j - 11\mathbf k\ \text{kN}\cdot\text{m}\]
>
> Its magnitude is \(\sqrt{16 + 144 + 121} = 16.8\ \text{kN}\cdot\text{m}\).

<div class="watch" markdown="1">
**Watch out:** the middle (\(\mathbf j\)) term of the determinant carries a **minus sign**. Forgetting it is the most common cross-product slip, and the wrong answer will usually be among the choices. Order matters too: \(\mathbf F \times \mathbf r\) gives the moment with every sign flipped.
</div>

**Check yourself 4.3.** Find the area of the triangle with two sides given by \(\mathbf A = 3\mathbf i\) and \(\mathbf B = \mathbf i + 2\mathbf j\) (m).

<details class="check" markdown="1">
<summary>Show answer</summary>

\(\mathbf A \times \mathbf B = (3 \cdot 2 - 0 \cdot 1)\mathbf k = 6\mathbf k\). The parallelogram's area is 6 m², so the triangle's is **3 m²**.
</details>

## 4.4 Matrices

A matrix is a rectangular array; an \(m \times n\) matrix has \(m\) rows and \(n\) columns.

* **Addition:** element by element (same sizes only).
* **Transpose** \(\mathbf A^T\): rows become columns.
* **Multiplication** \(\mathbf{AB}\): each element is a row of \(\mathbf A\) dotted with a column of \(\mathbf B\). It needs (columns of \(\mathbf A\)) = (rows of \(\mathbf B\)), and an \((m \times n)(n \times p)\) product is \(m \times p\).

Matrix multiplication is **not commutative**:

\[\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}\begin{bmatrix} 0 & 1 \\ 5 & 2 \end{bmatrix} = \begin{bmatrix} 10 & 5 \\ 20 & 11 \end{bmatrix} \qquad \text{but} \qquad \begin{bmatrix} 0 & 1 \\ 5 & 2 \end{bmatrix}\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix} = \begin{bmatrix} 3 & 4 \\ 11 & 18 \end{bmatrix}\]

## 4.5 Determinants and inverses

\[\begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc\]

For a 3 × 3, expand along the first row, alternating signs \(+, -, +\):

\[\begin{vmatrix} a & b & c \\ d & e & f \\ g & h & i \end{vmatrix} = a(ei - fh) - b(di - fg) + c(dh - eg)\]

> **Example 4.4.** Evaluate \(\begin{vmatrix} 2 & 1 & 3 \\ 0 & -1 & 4 \\ 1 & 2 & 0 \end{vmatrix}\).
>
> \(2[(-1)(0) - (4)(2)] - 1[(0)(0) - (4)(1)] + 3[(0)(2) - (-1)(1)] = 2(-8) - 1(-4) + 3(1) = -9\).

The **inverse** of a 2 × 2 matrix swaps the diagonal, negates the off-diagonal, and divides by the determinant:

\[\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \frac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}\]

For example, \(\begin{bmatrix} 4 & 7 \\ 2 & 6 \end{bmatrix}^{-1} = \tfrac{1}{10}\begin{bmatrix} 6 & -7 \\ -2 & 4 \end{bmatrix}\). A matrix with a zero determinant is **singular** and has no inverse. For anything bigger than 2 × 2, use the calculator.

## 4.6 Solving linear systems

**Cramer's rule:** for \(\mathbf{Ax} = \mathbf b\), each unknown is a ratio of determinants. Replace the unknown's column of \(\mathbf A\) with \(\mathbf b\), and divide by \(|\mathbf A|\):

\[x_i = \frac{|\mathbf A_i|}{|\mathbf A|}\]

> **Example 4.5.** Solve \(3x + y = 9\) and \(x + 2y = 8\).
>
> \(|\mathbf A| = \begin{vmatrix} 3 & 1 \\ 1 & 2 \end{vmatrix} = 5\). \(x = \begin{vmatrix} 9 & 1 \\ 8 & 2 \end{vmatrix}/5 = 10/5 = 2\). \(y = \begin{vmatrix} 3 & 9 \\ 1 & 8 \end{vmatrix}/5 = 15/5 = 3\).
>
> Check in the first equation: \(3(2) + 3 = 9\). ✓

The same rule works for 3 × 3 systems. For \(2x + y - z = 1\), \(x - y + 2z = 5\), \(3x + 2y + z = 10\), the determinants are \(|\mathbf A| = -10\), \(|\mathbf A_x| = -10\), \(|\mathbf A_y| = -20\), \(|\mathbf A_z| = -30\), so \((x, y, z) = (1, 2, 3)\).

**Gaussian elimination** does the same job by row operations (swap rows, scale a row, add a multiple of one row to another) until the matrix is triangular, then back-substitutes. It's what your calculator does. On the exam, the fastest route is often the calculator's equation solver, or simply **plugging each answer choice into the equations**.

**Check yourself 4.4.** Evaluate \(\begin{vmatrix} 3 & -1 \\ 2 & 5 \end{vmatrix}\).

<details class="check" markdown="1">
<summary>Show answer</summary>

\(3(5) - (-1)(2) = 17\).
</details>

## 4.7 Eigenvalues (briefly)

An eigenvalue \(\lambda\) of a square matrix \(\mathbf A\) satisfies \(\mathbf{Ax} = \lambda\mathbf x\) for some nonzero vector \(\mathbf x\). Find the eigenvalues from the **characteristic equation** \(|\mathbf A - \lambda\mathbf I| = 0\).

> **Example 4.6.** Find the eigenvalues of \(\begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}\).
>
> \((4 - \lambda)(3 - \lambda) - 2 = \lambda^2 - 7\lambda + 10 = 0\), so \(\lambda = 5\) and \(\lambda = 2\).
>
> Quick check: the eigenvalues sum to the trace (4 + 3 = 7) and multiply to the determinant (12 − 2 = 10).

In structural engineering, eigenvalues give the principal stresses (Mechanics of Materials) and natural frequencies.

## Key points of Part 4

* \(|\mathbf A| = \sqrt{A_x^2 + A_y^2 + A_z^2}\). The unit vector's components are the direction cosines.
* Dot product → scalar: angles, projections, work. Zero means perpendicular.
* Cross product → vector: \(\mathbf M = \mathbf r \times \mathbf F\), parallelogram area. Mind the minus sign on \(\mathbf j\), and the order.
* Matrix products need matching inner dimensions, and \(\mathbf{AB} \ne \mathbf{BA}\).
* 2 × 2 inverse: swap, negate, divide by \(ad - bc\). Cramer's rule: \(x_i = |\mathbf A_i|/|\mathbf A|\).
