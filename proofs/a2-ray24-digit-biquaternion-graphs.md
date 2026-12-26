# The unique bilinear congruence for two planes

Assume the two [plane equations](a2-ray24-digit-biquaternion-directions.md#a-polynomial-at-a-synchronized-ratio)
for $u,v$ of the [common lift](a2-ray24-digit-biquaternion.md).
There is a rational bilinear form on the product of the planes,
unique up to scaling by its two geometric vanishing conditions below.
At a legal solution its value is divisible by $z$ up to a fixed
denominator. The resulting quotient belongs to an effective finite
set for fixed planes. The two geometric conditions come from the
two conjugate choices of the sign of $s$.

Use $a,b,c,d$ temporarily for $u,u^\tau,u^\sigma,u^*$, and
$A,B,C,D$ for $v,v^\tau,v^\iota,v^{\tau\iota}$. Take the constants
$m,\nu,e,\Theta,q$ from the common lift. Form the matrices
$$
 U=\begin{pmatrix}a&b\\d/f^\tau&c/f\end{pmatrix},\qquad
 V=\begin{pmatrix}A&B\\\nu^\tau C&\nu D\end{pmatrix}.
$$
Thus
$$
                 \det U=8 c_0 r z,\qquad \det V=-8T z .        \tag{1}
$$
Multiply on the left by the two plane matrices to obtain
$$
 U'=\begin{pmatrix}h&h^* f^\tau\\h^\tau&h^\sigma f\end{pmatrix}U,
 \qquad
 V'=\begin{pmatrix}l&l^\iota/\nu^\tau\\
                         l^\tau&l^{\tau\iota}/\nu\end{pmatrix}V .
$$
The matrices on the left are invertible by the two
nondegeneracy arguments in the plane calculation. Hence the
two planes become the spaces of traceless matrices. Their
determinant-zero loci are smooth conics over $H$.

Put
$$
       t_0=\frac{e^\tau}{e},\qquad
       t_1=\frac{e^\sigma f^\tau}{e^* f}.
$$
The ratio $t_1/t_0=H_+/H_-\ne1$ follows from
$e e^\sigma=2 b_{\rm const}\mu$, where $b_{\rm const}$
is the constant $b$ in the common lift. Define
$$
 \mathcal B=-V'_{21}U'_{12}
       -(t_0+t_1)U'_{11}V'_{11}-t_0t_1 V'_{12}U'_{21}.         \tag{2}
$$

**Proposition.** The restriction of (2) to the two planes is
a nonzero scalar multiple of a rational bilinear form.
It is the only bilinear form up to scaling on those planes
vanishing on both graphs
$$
                    A/B=t_j a/b,\qquad j=0,1                 \tag{3}
$$
of the determinant-zero conics. For any fixed integral normalization
$F$ of this rational form, there is a computable integer $d_0>0$
depending only on the planes and template such that
$$
                       d_0 F(u,v)\in z\mathbb Z.              \tag{4}
$$
In particular $F(u,v)/z$ belongs to an effective finite set at
legal points.

**Proof.** A nonzero singular traceless matrix with row
direction $(a,b)$ is proportional to
$$
       \begin{pmatrix}-ab&-b^2\\a^2&ab\end{pmatrix}.
$$
On an open set of each conic the first rows of $U,V$ give
these directions. The row direction extends over the entire
conic using the other row when necessary. Restriction of
bilinear forms to the two conics is the full space of bidegree
$(2,2)$ forms on the two parameter lines, isomorphically by
the three quadratic monomials in each parameter. Formula (2)
becomes the product $(A b-t_0 B a)(A b-t_1 B a)$ there.
The two distinct irreducible factors exhaust the bidegree.

The unordered pair of graphs is Galois stable. Under $\tau$
the two ratios invert and $t_0^\tau=1/t_0$. Under $\iota$
the first ratio $A/B$ becomes $C/D=(\nu/\nu^\tau)A/B$,
and $t_0^\iota/t_0=\nu/\nu^\tau$ by the normalization of $e$.
Under $\sigma$ it becomes $B/A$, whereas
$a/b$ becomes $c/d=f b/(f^\tau a)$. This exchanges the two
graphs by the formula for $t_1$. The same rules for $t_1$
follow from $t_1/t_0=H_+/H_-$. By uniqueness, the ratios of
the nonzero coefficients in any rational bases of the two
planes are rational. This proves the descent.

For the divisibility, (3) of the common lift and its $\tau$
transform give an identity valid before specializing to either
plane, namely
$$
                   e A b-e^\tau B a=-8r q\bar\Theta\bar g.   \tag{5}
$$
At every extension of the unit side of 2 and 5 in $K$ it has
order at least $E-O(1)$, since $\Theta\bar\Theta=z/q$.
At these places $a,b$ have bounded orders by $a c=f L_+$,
$b d=f^\tau L_-$, integrality, and the fixed orders of
$L_\pm$. The same holds for $A,B$ by their bounded denominators
and the products $A D=\ell_-/\nu$, $B C=\ell_+/\nu^\tau$.

For clarity, replace $U'$ by
$$
       (U'_{21}/a^2)
       \begin{pmatrix}-ab&-b^2\\a^2&ab\end{pmatrix}.
$$
Every entry changes by a quantity of order at least $E-O(1)$.
Indeed the wedge of each row with $(a,b)$ is a fixed multiple
of $\det U$ and the trace is zero. The identical argument
applies to $V'$. All valuations lost here are bounded by those
of fixed coefficients, denominators and the just-bounded entries.
The expression in (2) now contains $A b-t_0 B a$ as a factor
and has order at least $E-O(1)$ by (5). For the rational
normalization the same bound holds at the rational primes 2
and 5. At other primes a fixed denominator suffices by (4)
of the common lift and integrality of $u$. This gives (4).
All losses can be computed by these substitutions. Finally
$u,v=O(\sqrt z)$ on the legal window, which bounds the integer
quotient in (4).

This calculation concerns a bilinear form forced by the two
conjugate graphs. Its archimedean size is of order at most $z$,
so the divisibility alone does not force its value to be zero.
It gives no exclusion of an isolated pair of planes.
