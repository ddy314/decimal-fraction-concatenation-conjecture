# The two column ideals on a rational parameter line

Let $z=10^E$ with $E\ge3$. Take the [integral basis](a2-ray24-intersection.md)
of the quadratic congruence, in column notation
$$
 A,B\in\mathbb Z^2,\qquad A\text{ primitive},\qquad
 \det(A,B)=z^2,\qquad W=4(BB^t+31AA^t)/z^2,\qquad
 \det W=496 .
$$
At each of 2 and 5 assume the entries of $B+sA$ are divisible by
$z^2$ for a choice of place of $K=\mathbb Q(s)$, $s^2=-31$. These
are the defining congruences of the basis, with signs chosen
independently. Write $J(x,y)^t=(-y,x)^t$. Then $WJA=4B$.

Suppose $v$ is a primitive integer pair. Use integral binary forms
$a$ (two entries of one degree at most two), $M$ (symmetric with
entries of one degree $1\le d\le4$), and $Z$ (degree one through four).
Suppose
$$
 a(v)=c_a A,\qquad M(v)=c_w W,\qquad Z(v)=c_z z,            \tag{1}
$$
where the three multipliers are nonzero rational integers. Bound
all three in absolute value and every individual coefficient sum
norm by $e^b$, $b\ge10$.

**Theorem.** If $\det M$ is a constant times a square over
$\overline{\mathbb Q}$, then
$$
                         \log z<10^{15}b .                    \tag{2}
$$
It is enough to know the square property of the determinant as a
polynomial. No prior choice of an integral matrix square root is
required. The result gives an unconditional power saving in the
[rank-three intersection](a2-ray24-rank-three-height.md) in these
cases, including a repeated determinant fibre.

## Recovering the fixed power from a polynomial gcd

Write $\det M=31 Q^2$ with $Q$ integral, choosing $Q(v)=4c_w$.
Indeed factor out a primitive integral polynomial square. The
remaining integer has square class 31 by (1), so it is 31 times an
integer square. The degree of $Q$ is $d$ and $\|Q\|_1\le e^{2b}$
by the binary factor bound (or take the square root of the Mahler
measure and use $2^d$). Define
$$
 L=MJa+sQa,\qquad L(v)=4c_wc_a(B+sA).
$$
Each of $L_1,L_2$ is nonzero since a zero coordinate at $v$ would
force a zero row in $(A,B)$. They have equal degree at most six
and coefficient sums at most $e^{5b}$ in complex modulus.

Normalize their homogeneous gcd $G_0$ over $K$ by taking its
coefficient of highest first-variable exponent equal to one.
Write $\rho$ for the corresponding leading coefficient of $L_1$,
and put $G=\rho G_0$, $L_i'=L_i/G_0$. These three polynomials
are integral over $\mathcal O_K$ in the sense that their coefficients
belong to $\mathcal O_K$. Indeed at any finite place the Gauss norm
of $G_0$ is at least one and the other factor of $L_1$ has leading
coefficient $\rho$. Multiplicativity proves all three assertions,
including factors at infinity. The same argument for Mahler measure,
followed by the factor $2^6$, bounds all three coefficient sums by
$e^{6b}$. Set $R=\operatorname{Res}(L_1',L_2')$, or $R=L_1'$ if
they are constants. Then $R\ne0$, $|R|\le e^{72b}$ and at each
finite place
$$
   0\le \min_i v_{\mathfrak p}(L_i'(v))\le v_{\mathfrak p}(R).
$$
Use the homogeneous Sylvester identity and primitivity for the
upper bound.

Write $E=3h+j$, $q=10^j$, $0\le j<3$, and take
$\alpha=\pi^{2h}$ in the [fixed rotation](a2-ray24-compact-direction.md),
with the positive orders on the selected sides. At a selected
place the smaller order of the entries of $B+sA$ is exactly $2E$,
using their determinant with $A$. At the opposite place their
smaller order is at most $v_p(2)$ by subtraction and primitivity
of $A$. Away from 10 the determinant is a unit. Thus the common
ideal of the entries, written $(\alpha)\mathfrak a$, has
$\mathfrak a$ integral and dividing $(2q^2)$.
From $G L_i'=\rho L_i$ we obtain
$$
        \lambda=R G(v)/\alpha\in\mathcal O_K\setminus\{0\},
        \qquad |\lambda|\le |R\rho\,4c_wc_a|\cdot 2q^2
                         \le e^{90b}.                         \tag{3}
$$
For the size bound the ideal of $\lambda$ divides
$(R\rho\,4c_wc_a)\mathfrak a$. Use the imaginary quadratic norm.

## A univariate test at 5

If $G$ is constant, (3) and $|\alpha|=z/q$ already suffice.
Otherwise put $f=\deg G$, $1\le f\le6$. Remove from $Z$ the
primitive gcd $D$ with $Q^4$, writing $Z_1=Z/D$. Then $Z_1$ is
coprime to $Q$, $\|Z_1\|_1\le e^{2b}$ by the factor bound and
$D(v)\mid Q(v)^4$. In particular
$$
                       v_5(Z_1(v))\ge E-8b.
$$
A constant $Z_1$ implies (2) directly. Form the homogeneous
resultant in the two binary variables
$$
 P(Y)=\operatorname{Res}\left(
 Z_1,\ (RG)^d Q(v)^f-(\lambda Y)^d Q^f\right).
$$
The highest $Y$ coefficient is nonzero since $Z_1$ and $Q$ are
coprime. The $Y$-degree is at most 16. The second input has
coefficient sum at most $e^{400b}$ and binary degree at most 24.
Multiplying Sylvester row norms gives $\|P\|_1\le e^{1700b}$.
At $Y=\alpha$ the second input vanishes on $v$. The homogeneous
Sylvester identity gives $v_5(P(\alpha))\ge E-8b$ at the unit
place of $\pi$. If $E\le 8b+1$ there is nothing to prove.
Otherwise apply the [polynomial bound (5)](a2-ray24-compact-direction.md#the-direction-at-the-unit-place)
with loss $\lceil 8b\rceil$. This gives
$$
 (\log10)E< (\log10)154000\cdot16^4(1+\log16)^2
                (16+\lceil8b\rceil+1700b)<10^{15}b .
$$
The [exact checks](../checks/ray24/rank_three_height.py) cover the
rotation, the common factors and the numerical margins.
