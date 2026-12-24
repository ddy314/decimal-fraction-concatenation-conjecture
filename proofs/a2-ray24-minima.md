# From equations on the lift to successive minima

Fix a hypothetical solution at the **exact centre** $e=E\ge2418706$.
Use $z=10^e$, $Z=z^2$, the matching root, the normalized lattice
$\Lambda$ of [(9)](a2-ray24-gap.md#window-certificate) and
$\Lambda^*$ of the [return test](a2-ray24-returns.md#the-exact-dual).
Write $\rho_i,\nu_i$ for their successive minima in the sup norm.
The following necessary conditions use Theorem 10.2 of the
[spectral height preprint](a2-ray24-kummer.md) for the last two rows
of this table. The first row is elementary.

| Primal bound | Dual bound |
|---|---|
| $\rho_5>z^{.0999}$ | $\nu_2<z^{-.0998}$ |
| $\rho_4>z^{1/17000}$ | $\nu_3<z^{-1/18000}$ |
| $\rho_3>z^{1/1000000}$ | $\nu_4<z^{-1/1500000}$ |

The proof gives lower bounds for determinants of arbitrary sublattices.
This avoids projecting a tiny cube through the basis of the quadratic
congruence and estimating its image by a larger cube.

## Exact relations on seven coordinates

Take a basis $(A_i,B_i)$ of $B\equiv sA\bmod Z$ of determinant $Z$
as in the [intersection estimate](a2-ray24-intersection.md). Here we
may use $K=4400$. Indeed the two independent pairs
$40(x,31y-30zx)$ from the [Gaussian reconstruction](a2-ray24-returns.md#removing-all-repetitions-under-the-solution-hypothesis)
have squared Euclidean lengths after scaling by $1/\sqrt z,1/z^{3/2}$
at most
$$
                 40^2(1+30^2+31^2)\cdot32/5<4400^2 .
$$
This uses $x^2/z+y^2/z^3<(4/3)(24/5)$ by the Gram bound
[in the reconstruction](a2-ray24.md#reconstruction-at-quadratic-precision-by-a-reduced-gaussian-basis).
Planar Gauss reduction attains both successive Euclidean minima.

Let $P$ have as columns the three normalized
[symmetric products](a2-ray24-gap.md#constructing-and-checking-the-six-columns)
of the basis, in order $11,12,22$. Put
$$
 C=\begin{pmatrix}
 A_1/\sqrt z&B_1/z^{3/2}\\ A_2/\sqrt z&B_2/z^{3/2}
 \end{pmatrix},\qquad
 D=C^t\begin{pmatrix}x&y/2\\y/2&w\end{pmatrix} C.
$$
Then $\det C=1$, $P(x,y,w)^t=(D_{11},8D_{12},4D_{22}+124D_{11}/Z)^t$.
We have $\det P=16$ and $P\mathbb Z^3$ is contained in the unimodular
triple lattice $T$. Hence $F=16P^{-1}$ sends $T$ into $\mathbb Z^3$.

For $v=(a/z,b/Z,c/z,d/z,f/Z,g/z)\in\Lambda$ let $n,m$ be the
images of its two triples under $F$. In the coordinates $U,W$ of
[the lift](a2-ray24-intersection.md), the first and last rows of $P$
are $U^t/z,W^t/z$, reading symmetric matrices as triples here. Thus
$$
 \ell(v)=(-2639m,n,-16(c-2639d)/z)\in\mathbb Z^7,\qquad
 \ell(v)\cdot(U,W,z)=0.                                      \tag{1}
$$
This real linear map is injective. Take $k$ independent lattice
vectors and let $\Delta_k$ be their Euclidean $k$-volume. The common
kernel of the $k$ rows (1) has dimension $7-k$. Its maximum primitive
minor is at most the largest absolute $k$-rowed minor of the rows,
by complementary minors and division by their gcd.

## Bounding each minor

The largest entry of $P$ is at most $8K^2$. Recovering $D$ from
$P(x,y,w)^t$ and multiplying by $C^{-t},C^{-1}$ bounds the row
sums of absolute values of $F$ by
$32K^2(1+1/4+1/4+31/Z)<50K^2$. Also $\operatorname{adj} F=16P$,
$\det F=256$. For inputs of sup norm at most one, any $i$-rowed
minor from a single unscaled block of $F$ is at most $M_i$, where
$$
 (M_0,M_1,M_2,M_3)=(1,50K^2,768K^2,1536).
$$
For $i=2$ expand in the three minors of $F$, each multiplied by an
input minor of magnitude at most two. For $i=3$ use the determinant.

To bound a minor on our $k$ vectors, first orthonormalize their span.
The determinant on the original vectors is $\Delta_k$ times the
determinant on the orthonormal basis, up to sign. If $i,j$ coordinates
come from the two blocks of (1) respectively and $t=k-i-j\in\{0,1\}$,
Laplace expansion therefore bounds the absolute minor by
$$
           \frac{k!}{i!j!}\,2639^i M_i M_j (16\cdot2640)^t\Delta_k .
$$
The resulting height bounds and the opposing lower bounds are as follows.
The [rank-two](a2-ray24-kummer.md), [smooth](a2-ray24-double-cover.md)
and [singular](a2-ray24-singular.md) arguments apply to every rational
space of the given dimension containing $(U,W,z)$. They use no
further property of the lift. In dimension two the projection to $U$
is automatically deficient.

| $k$ | Kernel dimension | Upper bound | Lower bound |
|---|---|---|---|
| $3$ | $4$ | $10^{27}\Delta_3$ | $z^{1/70000}$ |
| $4$ | $3$ | $10^{32}\Delta_4$ | $z^{1/4000}$ |
| $5$ | $2$ | $10^{34}\Delta_5$ | $\sqrt z/(2K)$ |

For the sup-norm minima use $k$ vectors realizing them. The preceding
minor bounds apply **without** the factor $\Delta_k$ if one first
divides each vector by its sup norm and then multiplies the bounds by
$\prod_{i\le k}\rho_i\le\rho_k^k$. This gives the primal assertions.

## Transference

For completeness $\rho_k\nu_{7-k}<4$ for $3\le k\le5$.
Build a Euclidean basis greedily by taking a shortest nonzero vector
of each projected lattice and reducing its lifted Gram–Schmidt
coefficients into $[-1/2,1/2]$. Each shortest vector is primitive, so
the quotient is free and the procedure gives a basis. For successive
orthogonal lengths $h_i$, minimality in projection $i$ gives
$h_{i+1}^2\ge3h_i^2/4$. Write $m=\min_{i\ge k}h_i$. The first $k$
vectors have length at most
$\sqrt{1+(k-1)/4}\,(2/\sqrt3)^5m$.
In the reverse dual basis the orthogonal lengths are the reciprocals
in reverse order. Reduce its coefficients in the same way. The first
$7-k$ lengths are then at most $\sqrt{1+(6-k)/4}/m$.
The product of the bounds is less than four for all three indices.
Sup norms are no larger. This proves the dual assertions.

These bounds force four independent dual vectors at the largest of the
three stated radii. They do not force four such vectors at
$100z^{-3/16}$. The [exact checks](../checks/ray24/minima.py)
verify the matrix identities and all numerical margins.
