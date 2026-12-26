# An unconditional power bound from the signed zero fibre

Use the two [marked rational numbers](a2-ray24.md#joint-count)
$$
 x=X/k,\qquad y=z/k,\qquad
 p(Y)=65975+372000Y-2214144Y^2,\qquad T=100(x^2+31)/p(y).
$$
At a candidate $T=z^2$, where $z=10^E$. Fix $s^2=-31$ and
$K=\mathbb Q(s)$. The following test uses the Jacobian of the
normalization of a **single** equation. Neither a spectral height
inequality nor a bound for a regulator is needed.

Let $F(x,y)$ be a geometrically irreducible integral equation of total
degree $d$, and $C$ its smooth projective normalization. Assume $x,y,T$
are nonconstant in its function field. On $C_K$ separate two effective
divisors in the zero fibre of $T$:
$$
 D_+=\sum_{T(P)=0,\ x(P)=-s}\operatorname{ord}_P(T)[P],\qquad
 D_-=\sum_{T(P)=0,\ x(P)=s}\operatorname{ord}_P(T)[P].
$$
Use geometric points and retain all multiplicities. Points with $x$
infinite, or with another value, occur in neither divisor. Complex
conjugation interchanges the two, so $D_+-D_-$ has degree zero.

**Theorem.** Suppose $n\ge1$ and $n[D_+-D_-]=0$ in the Jacobian.
There is an effective constant $C_{d,n}$, depending only on these
two integers, such that at every solution of the ray
$$
 F(x,y)=0\quad\Longrightarrow\quad
        \log z\le C_{d,n}\big(1+\log\|F\|_1\big).               \tag{1}
$$
This includes the empty signed fibre. It includes **every genus-zero
curve** with $n=1$, with no input parametrization or restriction on
the Galois orbits at infinity. In any genus it suffices to provide
a function with the indicated divisor. Even its coefficient height
can be omitted from (1).

For a primitive irreducible equation of positive first degree $a$
the [elementary shape test](a2-ray24-spectra-both-shape.md) already
gives a power bound unless $d=2a$ and the equation has its exceptional
shape. Consequently in (1) the constant can also be chosen to depend
only on $a,n$. Constant $x,y$ on a geometrically integral curve are
handled by their rational heights at a candidate. If $T$ is constant,
$100(x^2+31)-T p(y)$ vanishes identically and the value of $T$ has
logarithmic height $O_d(1+\log\|F\|_1)$, for instance by evaluating at
a point of bounded height off $p(y)=0$. Throughout, a component on
which $p(y)=0$ cannot contain the candidate.

## From a divisor to an algebraic power

Write $b=1+\log\|F\|_1$. In this proof *bounded* means bounded
effectively in $d,n$ and *small* means of bounded degree and absolute
logarithmic height $O_{d,n}(b)$. The height of a list includes a
coordinate one. We prove the following height assertion below.

There is a nonzero function $g\in K(C)$, of divisor $n(D_+-D_-)$,
with a small rational expression in $x,y$. The constant $g\bar g$
is small, where the bar acts on the coefficients. The following
integral equations can be taken monic with small coefficients and
bounded degrees. In this table $\ell$ can be chosen among bounded
positive integers.

| Element | Polynomial ring for the equation |
|---|---|
| $g,1/g$ | $K[1/T]$ |
| $g/T^n,T^n/g$ | $K[u]$, where $u=y(x+s)^d+\ell/(x-s)+\ell^2 T$ |

The expression for $g$ can be evaluated at the candidate unless
$\log z=O_{d,n}(b)$. In particular the value $g_0$ lies in $K$ even
if the plane model has singularities.

For each of $p=2,5$, select the place $w$ of $K$ where $X+sk$
has higher order. With $v_w(p)=1$ we have $v_w(y)=E$,
$v_w(x)\ge0$ and $v_w(x-s)\le1$. Indeed $k$ is a unit there and
the [two orders](a2-ray24-rotated-gram.md) of $X+sk$ are separated.
It follows that $v_w(u)\ge -1$. The second row and the monic root
bound, also for the reciprocal, give
$$
                      v_w(g_0)=2nE+O_{d,n}(b).
$$
At the conjugate place the sign is reversed up to $O_{d,n}(b)$
because $g_0\bar g_0$ is small. At all primes away from 10 the first
row bounds the **sum** of absolute orders weighted by log prime norms
by $O_{d,n}(b)$. Indeed $1/T$ is a unit there, so the only costs are
the coefficient denominators of the two equations. At the complex
place the norm constant bounds $|\log |g_0||$ as well.

Use the [fixed rotation](a2-ray24-compact-direction.md#the-direction-at-the-unit-place)
$$
 E=3h+j,\quad q=10^j,\quad
 \pi=\tfrac{1\pm s}{2}(1\pm2s),\quad
 \alpha=\pi^{2h},\quad \alpha\bar\alpha=z^2/q^2
$$
with the two signs chosen to give positive orders at the selected
places. Each order there is $2(E-j)$ and the opposite orders are zero.
Consequently
$$
 \lambda=g_0(\bar\alpha/\alpha)^n\in K^\times,\qquad
 h_{\rm abs}(\lambda)=O_{d,n}(b).                              \tag{2}
$$
This is where the imaginary quadratic field matters. Ideal orders
alone would leave an unrestricted unit in a real quadratic field.

Take a nonzero monic equation for $g$ in the first row. Substitute
$$
          1/T=Z^{-2},\qquad g=\lambda q^{2n}V^{2n}Z^{-2n}.
$$
The result is a nonzero Laurent polynomial, since the term of
highest $V$-degree is unique. Clearing denominators and powers of $Z$
gives a polynomial over $\mathcal O_K$ of bounded degrees and log
coefficient sum $O_{d,n}(b)$ vanishing at $(z,\alpha)$. Here a
bounded list of small $K$-coefficients has a common positive
integer denominator of log size $O_{d,n}(b)$, by taking the norms
of the denominator ideals. Remove all common $Z$ powers. The
nonzero specialization at $Z=0$ now vanishes at $\alpha$ modulo
$5^E$ on the unit side of $\pi$. The [polynomial estimate (5)](a2-ray24-compact-direction.md#the-direction-at-the-unit-place)
proves (1), also when the specialization is constant.

## Controlling the function, including its denominators

All the constructions in this section take place in characteristic
zero. For a nonconstant function $v$ on $C$ a function is integral
over $\overline{\mathbb Q}[v]$ if and only if all its poles lie over
$v=\infty$. Indeed a pole over a finite value contradicts a monic
equation. Conversely the characteristic polynomial over
$\overline{\mathbb Q}(v)$ has coefficients regular at every finite
value, by taking the conjugates in the local algebraic closure.
Its degree in the unknown is $\deg v$. If the function has poles of
order at most $M$, a coefficient of that characteristic polynomial
has degree at most $M\deg v$ in $v$, by bounding the conjugates at
infinity. These facts apply to any smooth projective normalization.

First choose $\ell$ so that the poles of $u$ are precisely the union
of the pole sets of its three terms. At each point of this union one
nonzero leading coefficient polynomial forbids at most two values.
The union has bounded size since the degrees of $x,y$ are at most $d$
and that of $T$ is at most $2d$ by plane intersection. At the points
of $D_+$ the product $y(x+s)^d$ is regular even when $y$ has a pole.
The other two terms are regular too. Every other zero of $T$ is a pole
of $u$. In fact either $x=s$ or $y$ has a pole, using
$100(x^2+31)=T p(y)$. In the latter case with $x\ne-s$ the product
has a pole. Every pole of $T$ is a pole of $u$.

The following four integrality tests characterize the desired divisor
for a nonzero function $G$:
$$
\begin{array}{c|c}
 G&1/T\\
 G&1/(x-s)\\
 T^n G&T\\
 G/T^n&u
\end{array}
$$
The right column gives the base polynomial variable in each row.
The first two allow poles only on $D_-$, the third bounds them by
$nD_-$ and the fourth requires at least $nD_+$ as zeros.
Equality follows by degree. Conversely the divisor suffices for all
the tests, and also for both reciprocal tests in the earlier table.
This description does not require the other points of the zero fibre
to have either sign.

For completeness here are bounds on the size of the search for $G$.
They also explain how to dispense with a parametrization of $C$.
Work first over $\overline{\mathbb Q}$ and put $t=1/T$. The function
field over $\overline{\mathbb Q}(t)$ has degree $r\le2d$. Compute
equations for $x$ and $y$ by eliminating one variable from
$$
              F(x,y)=0,\qquad 100t(x^2+31)-p(y)=0 .
$$
These resultants are nonzero since $F$ is geometrically irreducible,
neither coordinate is constant and $T$ is nonconstant.
They have bounded degrees and small coefficients. Take $a(t)$ to be
the product of their leading coefficients in the retained variables.
Thus $a x,a y$ are integral over $\overline{\mathbb Q}[t]$ by monic
rescaling. Choose a bounded positive integer $c$ so that
$\theta=a(t)(x+cy)$ is primitive, by separating the $r$ conjugates.
For example at most $\binom r2$ values are forbidden. Its monic
minimal polynomial is of bounded degrees with small coefficients.
One can multiply $V-a(x_i+c y_j)$ over all pairs of roots of the
two univariate resultants and take the indicated monic factor.
The polynomial of all pairs is obtained by bounded arithmetic on the
coefficients. The factor assertion follows from the
[elementary construction for algebraic systems](a2-ray24-ramified.md#bounded-constructions)
in that note, which precedes any use of a spectral hypothesis.

Let $\Delta(t)$ be the nonzero determinant of the trace matrix
$\big(\operatorname{Tr}(\theta^{i+j})\big)_{0\le i,j<r}$.
It is a small-coefficient polynomial of bounded degree. For a function
of the desired divisor, the traces of $G\theta^i$ are polynomials
of bounded degree in $t$. Indeed the poles of $G$ have order at most
$2dn$, and the monic equation of $\theta$ bounds the orders of
its poles by $r$ times its coefficient degree in $t$. The trace
matrix now gives the representation
$$
               G=\frac{\sum_{i=0}^{r-1} p_i(t)\theta^i}
                             {\Delta(t)}
$$
with polynomial degrees bounded in $d,n$. A degree bound follows
directly by adding the trace degree bound to the largest cofactor
degree. The numerator coefficients are unique.

Search in this representation, requiring a chosen nonzero numerator
coefficient to equal one. Impose the four monic equations and the
two reciprocal equations with unknown coefficients. All their degrees
are bounded as above, since the largest pole order of the tested
functions is at most $4dn$. Equations in the function field are
bounded polynomial conditions on these unknowns. Clear denominators
and take the remainder modulo $F$, using any graded monomial order.
The resulting system has bounded size and degree with small
coefficients. By the divisor assumption some choice of normalizing
coefficient gives a nonempty system. The same elementary construction
gives a solution in small algebraic numbers.

The normalized function is unique, since two such functions have
the same divisor on a projective curve. The divisor is defined over
$K$ and the trace basis over $\mathbb Q$, so all numerator coefficients
lie in $K$. The monic equations can also be taken over $K$ by averaging
their coefficients over the bounded extension. Their heights stay
small. The divisor of $g\bar g$ is zero, and its constant value is small
by evaluating the expression at a point of small height off the
denominators and zeros. For example intersect with $x=i$ for successive
small integers $i$ avoiding the finitely many bad fibres. There are
boundedly many such fibres by the degree bounds. Finally,
$\Delta(1/z^2)=0$ already implies $\log z=O_{d,n}(b)$ by the elementary
root bound. Otherwise the rational expression for $g$ is defined at the
candidate and all the asserted identities evaluate there.

The argument controls curves with a specified bound for the order
of the class. In positive genus the degree-zero condition by itself
does not imply torsion. Nor does the test supply an equation of small
height through a candidate.

## Two positive-genus cases

In genus one the hypothesis can simply be that the class is torsion.
Its conjugate is its negative, so under the isomorphism over $K$ to
the quadratic twist by $-31$ it gives a rational torsion point. For
instance on a short Weierstrass model the abscissa is rational and
the ordinate lies in $s\mathbb Q$. By [Mazur's torsion theorem](https://ocw.mit.edu/courses/18-782-introduction-to-arithmetic-geometry-fall-2013/f37bbbd7fb8c7ee4e077cc5aa1d2a220_MIT18_782F13_lec24.pdf#page=7)
the order is at most 12, so the maximum of twelve constants suffices.

Here is an algebraic check in genus two. Put $a=65975,b_0=372000$,
$c=2214144$, $u=1/y$, $r=a u+b_0$, $P=u r-c$. For $M\in\mathbb Q$
take
$$
 A=\frac{r^2-M}{2c},\qquad J=u A-r,\qquad
                 (x^2+31)u^2 A=62P .
$$
In the coordinates $Y=xuA$ the curve has equation
$$
                Y^2=31(M-J^2),\qquad T=6200/A.
$$
Assume the sextic is squarefree, which excludes finitely many $M$.
The only zeros of $T$ are its two points at infinity, both of order
two. There $x\to\mp s$ on the sheets $Y/J\to\mp s$. The product
$(Y+sJ)(Y-sJ)=31M$ shows that $Y+sJ$ has divisor three times the
difference of these points in the indicated order. It follows that
the signed class has order exactly three. Indeed the difference of
two distinct points cannot be principal in genus two, and multiplication
by two preserves order three. The function $g=(Y+sJ)/(Y-sJ)$
has precisely the divisor required for $n=3$.

This family tests the multiplicities. It also has a stricter elementary
obstruction in the original window. At a candidate
$$
         M=((ak+b_0 z)^2-12400c)/z^2
$$
has $2$-adic valuation $-2E$ because $a,k$ are odd. Thus no integral
$M$ is a candidate. The [symbolic checks](../checks/ray24/signed_fibre.py)
verify the trace representation and monic equation over $1/T$. On
three good reductions they also check both ends of the equation for
$g/T^3$ over the simpler chart $1/(x-s)+T$ available in this family.
