# An unconditional height bound at rank three

Use the [joint count](a2-ray24-intersection.md) at $z=10^E$.
Let $V$ be **any** rational four-dimensional subspace containing
$(U,W,z)$, with $U=AA^t$ and $W=4(BB^t+31U)/z^2$ from an integral
basis of the quadratic congruence. Write $T$ for the largest absolute
primitive maximal minor of $V$, $b=\log(10^5T)$, $L=\log z$.
Assume $z^{.48}/3\le |A|_\infty\le3z^{.52}$ as in the
[three-dimensional estimate](a2-ray24-graph-height.md).

**Theorem.** With no spectral input one has
$$
                    \boxed{L<(10^5T)^{1000000}.}               \tag{1}
$$
In the singular and deficient projections below one has
$L<(10^5 T)^{450}$. If the resulting determinant is a constant
times a square, one has the much stronger $L<3\cdot10^{16}b$.
These estimates are uniform in the subspace. The last is a power
saving in $z$, the first two only give powers of $\log z$ in a
lower bound for $T$.

For rank three of the intersection one may replace $T$ on the right
by $896 K^2gH$ by the [integer lift](a2-ray24-intersection.md#a-single-lattice-and-an-integer-lift).
An additional application concerns [three candidate exponents](#three-exponents)
in one pair of branches. The conditional estimates in
[the smooth](a2-ray24-double-cover.md) and [the singular](a2-ray24-singular.md)
cases are stronger. Here only their elementary projection formulas
are used.

We may assume $L>10^5 b$, and $E\ge3$. The projection on the three
entries of $U$ is onto, since otherwise there is a nonzero integral
quadratic of coefficient height at most $T$ vanishing at $A$,
contrary to the primitive rational root bound. We first consider
the case in which $V$ projects onto $(U,z)$. By maximal minors,
$$
 DW=M(A)+zC,\quad G(v)=[vv^t,C],\quad H(v)=[vv^t,M(v)],
 \quad F=G^2+16DH .
$$
The entries of $M$ are integral binary quadratic forms. All their
coefficients, the constant entries of $C$ and the positive integer
$D$ have absolute value at most $T$. We have
$$
    4Dz^2-G(A)z-H(A)=0,\qquad (8Dz-G(A))^2=F(A).              \tag{2}
$$

## Smooth quartic

Suppose $F$ has four distinct geometric zeros. Then $H$ is nonzero,
and $H(A)\ne0$ by the rational root bound. Factor $H=a r s$ with
$a$ its leading nonzero coefficient in descending first-variable
order and $r,s$ products of two linear factors each, normalized to
$X-\xi Y$ or $Y$. Put $R=ar,S=as$. Both have coefficients in the ring of integers of the field $K$
they generate. Indeed at every
finite place the Gauss norms of both monic products are at least
one and $a r s$ has integral coefficients. We have $[K:\mathbb Q]\le6$
by choosing a pair from the four roots. At every complex embedding
$$
           \|R\|_1,\|S\|_1\le 4\|H\|_1\le80T .
$$
This follows by multiplying the linear factor bounds from Mahler
measure. A common leading factor $a$ is retained even on the side
where no denominators need clearing.

One of $x=R(A)/z,S(A)/z$ satisfies
$$
                           h(x)\ge (L-17b)/2.                  \tag{3}
$$
Indeed use the first inequality of the
[two-projection calculation](a2-ray24-double-cover.md#two-projections-from-one-factorization).
It gives a lower bound for the pole mass above 10 of one of
$r(A)/z,as(A)/z$, namely $(L-15b)/2$. This part uses only the resultant of the
two derivatives of $F$, primitivity and $H(A)=z(4Dz-G(A))$.
Scaling by $a$ costs at most $b$. Interchange the factors to take
$x=R(A)/z$.

In particular $x$ is integral outside 2 and 5 over $K$. Consider
$$
         B_t=4DaR-a tG-t^2S,\qquad f(t)=\operatorname{disc}_{X,Y} B_t .
$$
We have $B_x(A)=0$ by (2), so $f(x)$ is a square in $K$.
In the other direction $\operatorname{disc}_t B_t=a^2F$. The
[discriminant identity for a form of bidegree $(2,2)$](a2-ray24-double-cover.md#two-projections-from-one-factorization)
therefore makes the homogeneous quartic $f$ squarefree. The affine
degree $n$ is three or four. Also $\|B_t\|_1<2000T^3$ at every
embedding, so the affine coefficient height of $f$ is at most
$6b$. Both $x$ and a square root of $f(x)$ are integral outside
the same places.

For the field discriminant take an integral primitive element of
the form $R_0+iR_1+i^2 R_2$ for the three coefficients of $R$,
with $0\le i\le30$. Indeed $S=aH/R$ and each pair of distinct
embeddings rules out at most two choices. Each conjugate is at most
$10^5 T$ in absolute value, whence $\log |D_K|\le60b$ by the
Vandermonde product. Set $d_0=[K:\mathbb Q]$ and take the archimedean
places and all places over 10. Their number $s_0$ is at most 18
and the product $Q_0$ of the finite ideal norms is at most $10^6$.

Apply [Bérczes–Evertse–Győry, Theorem 2.2, (2.6)](https://arxiv.org/pdf/1301.7168#page=4)
with right-side multiplier one. It gives
$$
 h(x)\le(4n s_0)^{212 n^4s_0}|D_K|^{8n^3} Q_0^{20 n^3}
                      \exp(50n^4d_0\cdot 6b).
$$
The logarithm of the right side is less than $990000b$ since
$b\ge\log(10^5)$. Together with (3) this proves (1). The passage
to $R(A)/z$ is important here. It keeps the set of rational
denominator primes fixed even as the quartic varies.

## Singular and deficient projections

In all these cases we construct a primitive integer parameter pair
$v$, a column $a$ of integral binary forms of degree one or two,
a form $Z$ of degree two or four, and a symmetric matrix $N$ of
forms of common degree two, three or four such that
$$
              a(v)=c_a A,\qquad Z(v)=c_z z,\qquad
              N(v)=c_w W.                                    \tag{4}
$$
We will have the following common bounds, using individual
coefficient sums and nonzero integer scalars:
$$
 \|a_i\|_1\le e^{4b},\quad \|Z\|_1\le e^{11b},\quad
 \|N_{ij}\|_1\le e^{12b},\quad
 |c_a|\le e^{13b},\quad |c_z|,|c_w|\le e^{29b}.
                                                                    \tag{5}
$$

**Deficient projection.** If $z$ is already a linear form in $U$,
use the [cofactor substitution](a2-ray24-singular.md#when-z-is-a-linear-form-in-u)
$$
 Dz=Z(A),\qquad DW=M(A)+w C,\qquad w=J(A)/S(A)
$$
from the polar equation, where $w$ is an entry of $W$.
Here $Z,M,C,D$ have coefficients bounded by $T$. The reduced
homogeneous quotient $J/S$ has degrees $l+2,l$, $0\le l\le2$,
and coefficient heights at most $10^4T^2$ (also allow $J=0,S=1$).
The denominator is nonzero on $A$ by the rational root bound.
When $l>0$, primitivity and integrality give
$S(A)\mid\operatorname{Res}(S,J)$, whence $|S(A)|\le e^{14b}$.
For $l=0$ this bound is immediate. Take $v=A$, $a(v)=v$,
$N=SM+CJ$, $c_a=1$, $c_z=D$, $c_w=D S(A)$.
This gives (5). If $N$ has degree three we have the extra linear
form $S$ with $0<|S(v)|\le e^{14b}$.

**A square in (2).** If $F=0$ or a constant times a square, there
is an integral quadratic $R$ with $8Dz=G(A)+R(A)$. Indeed a
nonzero primitive square factor cannot vanish at $A$, so the scalar
has to be a square, and its root is absorbed into $R$.
The factor bound gives $\|R\|_1\le 100T$ (use
$4\sqrt{5\cdot80}T$). Take $v=A$, $a(v)=v$, $Z=G+R$,
$N=8D M+C Z$ and $c_a=1,c_z=8D,c_w=8D^2$.

**A conic in (2).** In the remaining singular case write
$F=L_1^2 J$ with $L_1$ a primitive linear form and $J$ a squarefree
quadratic. The unique multiple root is rational, and each coefficient
of $L_1,J$ is bounded by $10^4T^2$. Then $q=(8Dz-G(A))/L_1(A)$ is
an integer with $q^2=J(A)$. Use the nonsingular ternary form
$$
             D_0(x,y,t)=t^2-J(x,y),\qquad
                         \|D_0\|_1\le 40001 T^2.
$$
It has a primitive integral zero $O$ with
$|O|_\infty\le12\|D_0\|_1$. Here is the short descent for this
size estimate. Choose a nonzero integral zero of minimal maximum
norm $m$. For $m>1$ let $h=\lfloor\sqrt{m-1}\rfloor$.
Choose the sign of $O$ so an entry is $m$. There are $1\le i\le h^2$
and $w\in\mathbb Z^3$ with $u=w-iO/m$ zero in that entry and
$|u|_\infty\le1/h$. Partition the unit square for the two other
fractional parts into $h^2$ cells and subtract two of $h^2+1$ multiples.
Write $B_0$ for the polarization without division by two. The vector
$$
 D_0(w)O-B_0(O,w)w=D_0(u)O-B_0(O,u)u
$$
is an integral zero. It is nonzero, since $O,w$ are independent
by primitivity and a nonsingular ternary form cannot vanish on
their whole span. Its norm is at most $3\|D_0\|_1 m/h^2$.
Minimality gives $m\le(h+1)^2\le12\|D_0\|_1$.

Now use the same polynomial vector in $w$, with the coordinate
of $w$ corresponding to $m$ set to zero. Call the resulting
three quadratic forms $(a_1,a_2,t_0)$. They give the other
intersection of lines through $O$ with the conic, including $O$
itself for the tangent. Every rational point is obtained by a
primitive integer pair $v$ of the two free coordinates. Each form
has coefficient sum at most $3\|D_0\|_1m<e^{4b}$. Their coefficient
matrix is invertible since the conic spans the plane. At our
point we have
$$
                     (a_1,a_2,t_0)(v)=g(A_1,A_2,q).
$$
The integer $g$ divides the determinant of the coefficient matrix,
by applying its adjugate and using the two primitive pairs. Thus
$0<|g|\le6e^{12b}\le e^{13b}$. Set
$$
 Z=G(a)+L_1(a)t_0,\qquad N=8D M(a)+C Z,\qquad
 c_a=g,\quad c_z=8Dg^2,\quad c_w=8D^2g^2.
$$
Substitution and the bounds above give (4) and (5).

### The determinant on the parameter line

In (4) and (5), $\log|v|_\infty>.23L$ by the lower bound on $|A|_\infty$.
The integral binary form $f=\det N$ has degree four, six or eight, with
$$
              \|f\|_1\le e^{25b},\qquad
              0<f(v)=496 c_w^2\le e^{60b}.
$$
If $f$ is a constant times a square, apply the
[two-column estimate](a2-ray24-parametric-basis.md) with $30b$
to get $L<3\cdot10^{16}b$.

If there are two distinct irreducible factors, group all factors,
retaining multiplicities, into two coprime integral forms. Each
has norm at most $2^8 e^{25b}<e^{26b}$ and value of absolute size
at most $e^{60b}$ on $v$. This forces $\log |v|_\infty<300b$.
Indeed for forms of degrees $i,j$, multiply by monomials of degrees
$j-1,i-1$ and invert the Sylvester matrix by its adjugate.
The pure power of the larger coordinate of degree $i+j-1$ is
bounded by
$$
 (i+j)e^{26b(i+j-1)}e^{60b}|v|_\infty^{i+j-2},
$$
using the nonzero integral resultant. Here $i+j\le8$. This argument
also covers a power of a single irreducible quadratic in degree six
by pairing that quadratic with the extra linear form $S$ in the
deficient projection. The two forms are coprime in that case. A
power of just one linear form in even degree is already a square
up to a scalar.

Thus the remaining case has an irreducible factor of degree
$3\le n\le8$. Divide it by its content and apply
[Bugeaud–Győry, Theorem 3, (3.3)](https://matwbn.icm.edu.pl/ksiazki/aa/aa74/aa7437.pdf#page=4)
to its nonzero integral value at $v$. It gives
$$
 .23 L<3^{3(n+9)} n^{18(n+1)}e^{26b(2n-2)}(26b)^{2n-1}60b.
$$
Taking logarithms gives $L<e^{450b}$ already at $b=\log(10^5)$
and the margin increases thereafter. This proves the singular
and deficient claims.

## Three exponents

Consider three legal solutions in one [pair of branches](a2-ray24-digit-window.md),
ordered by $E_1<E_2<E_3$. Write $z=10^{E_1}$ and $t_i=10^{E_i-E_1}$.
In particular $E_1\ge2418706$ by the finite certificate. Then
$$
              \boxed{\log_{10} E_1<10^6(80+10(E_3-E_1)).}      \tag{6}
$$
The estimate is weak for moderate exponents. Its point is that for
**every fixed pair of offsets** there is now an unconditional
effective bound for the first exponent. Even logarithmically growing
offsets can be handled without a height conjecture.

Use Gaussian bases $Q_i=[A_i\ B_i]$ as in the
[nested construction](a2-ray24-digit-window.md#nested-changes-of-basis),
aligning signs by reflection. Take $P=[A\ B]$ from an actual basis
of the quadratic congruence at $z$, with the bounds of the
[exact centre](a2-ray24-returns.md#a-restriction-on-concentration-in-the-right-table)
for $K=20000$. Then $D_i=40 Q_iP^{-1}$ is integral by the row
congruences modulo $z^2/8$ and $\det P=z^2$. Each entry has
size at most $40\cdot103 Kt_i^{3/2}$, by the row determinant formula.
Put $C_i=D_i^t D_i$. We get the three integral equations
$$
 \operatorname{tr}(C_i W)-2639 t_i^2\operatorname{tr}(C_i U)
                       -4\cdot3720\cdot40^2 t_i^3 z=0 .
$$
Each row has maximum entry below $10^{21}t_i^5$, including the
doubled off-diagonal terms.

The three $C_i$ are independent. Conjugate each by the real matrix
$[A/\sqrt z\ B/z^{3/2}]$ and divide by $40^2t_i^2$.
The three distinct entries in row $i$ become
$$
      x_i/t_i,\quad \xi_i,\quad t_i y_i,\qquad
      x_i=k_i/z_i,\quad \xi_i=X_i/z_i^2,\quad
      y_i=(2639/4-31/z_i^2)x_i+3720.
$$
By the [bounds at separated scales](a2-ray24-digit-window.md#nonvanishing-at-four-distinct-scales)
the absolute multipliers in each column vary by a factor less
than $1.1$. Every nondiagonal permutation loses a factor at least
ten in powers of the $t_i$, and $5\cdot1.1^3/10<1$.
Hence the kernel is a four-dimensional space as required.
Its primitive height satisfies
$T\le6\cdot10^{63}(t_2 t_3)^5<10^{64}t_3^{10}$
by complementary minors. Substitution in (1) yields (6).

The [verification script](../checks/ray24/rank_three_height.py)
checks the two discriminants, the conic descent, the integer scales,
the heights and the constants. Neither a low-height space nor three
nearby occurrences have been forced by one point. In particular (6)
cannot by itself exclude an isolated solution.
