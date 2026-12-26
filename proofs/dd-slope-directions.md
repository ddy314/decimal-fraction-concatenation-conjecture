# DD. Limiting directions for odd tails with bounded parameters

<a id="statement"></a>

## 1. An unconditional restriction

Use [the odd one-digit notation](dd-odd-depth.md#two), including
$t=m_2$, $n=n_3\ge2$, $c=b_3$ and $k=n_2+n-t-1>0$. Suppose
$$
 D=\gcd(b_1,b_2),\qquad U=D(10b_2+c)/b_1,\qquad n
$$
are bounded above. At high dyadic depth it suffices to bound
$D,U$ by [the simultaneous test](dd-odd-depth.md#two).
For any fixed $\epsilon>0$ there are only finitely many possible
limits of $k/(t+1)$ in $[\epsilon,\infty)$ as $t$ tends to
infinity. They are rational and at most $7/4$.

There is a further restriction in every fixed strip
$$
 |q_0 k-p_0(t+1)|\le A,\qquad p_0,q_0\in\mathbb Z_{>0}.
 \tag{1}
$$
Write $R=\beta D^2/(b_1 b_2)$. For fixed $D,U,R,c$, if either
of the two positive numbers
$$
 \frac{U}{D},\qquad \frac{10DU+cR}{10D^2} \tag{2}
$$
has valuation $1$ or $-1$ at some prime other than 2 and 5,
then (1) contains only finitely many lifts. In particular
this holds in the [tail-5 progression](dd-odd-depth.md#five)
by the prime 3. The bounds are ineffective. The proof uses
the ordinary Subspace Theorem, independently of (V).

<a id="conic"></a>

## 2. A change of the second coordinate

In any infinite sequence as above pass to fixed $D,U,R,c,n$
and $z=a_3$, using $R<111D^2$. Put
$$
 \begin{gathered}
 T=10^{t+1},\quad L=10^k,\quad Z=10^n,\quad
 X=b_1/D,\quad Y=b_2/D,\quad x=a_1,\quad y=a_2,\\
 \gamma=U/(10D),\qquad
 RY=DT+U,\qquad RX=(D/\gamma)T+10D+cR/U .
 \end{gathered}
$$
By the [upper bound on the surplus](dd-odd-slope.md#surplus)
we may take $\epsilon'\le\lambda=k/(t+1)\le2$ for
some fixed $\epsilon'>0$ in considering positive limits
bounded away from zero. We have
$$
 x\asymp T,\qquad y\asymp TL,\qquad
 W=D(TLx+Zy+z)-RXy\ll T^2/L
$$
by [the estimates from the word and sphere](dd-first-factor.md#result).
These estimates of size do not require any hypothesis on
the prime powers assigned to a sign. Hence the variable
$$
 s=y-\gamma Lx
$$
has bounded denominator and satisfies
$$
 (RX-DZ)s=Dz-W-(10D+cR/U-DZ)\gamma Lx,\qquad
 |s|\ll T^\rho,\quad \rho=\max(1-\lambda,\lambda).
$$

Substitute $y=s+\gamma L x$ in the equation
$$
 f=D^2(TLx+Zy+z)^2-
 R^2\big(Y^2x^2+X^2y^2+(DXYz/c)^2\big)=0 . \tag{3}
$$
As a conic in $x,s$ this is absolutely irreducible over the
parameter field, also after restriction to any ray
$$
 T=a w^d,\qquad L=l w^m,\qquad a,l\in\mathbb Q_{>0},
 \quad d,m\in\mathbb Z_{>0}. \tag{4}
$$
Indeed, before dehomogenizing at $z\ne0$ the determinant
is nonzero when $XY\ne0$ and
$$
 \Delta=(DXTL)^2+(DY Z)^2+c^2-(RXY)^2
$$
is nonzero by the rank-one determinant formula. This holds
at large positive $T,L$, since $RXY=DXT+10DY+c$.
The coefficient of $s$ alone is $2D^2 Zz\ne0$, giving
primitivity over the polynomial ring in the parameters.

## 3. Comparison of bases

Apply [the monomial argument for A1](a1-slope-directions.md#bases)
to (3), with scale $t+1$ and two variables $x,s$ of weights
$1,\rho$ at infinity and weights zero at 2 and 5. At all
three places give $T,L$ weights $1,\lambda$ respectively.
For (4) with $w$ a power of 10 use the weight
$`(\log_{10} w)/(t+1)`$ on $w$.

The lowest weight of (3) at the finite places is zero, since
at $T=L=0$ the coefficient of $x^2$ is $-U^2$. At infinity
the weight of the leading term is at least
$$
 H=3+\lambda+\rho
$$
up to $O(1/(t+1))$. Indeed the coefficient of $xs$ has a
nonzero term $-2D^2 T^2 L/\gamma$, and all its other terms
have smaller parameter weight even after (4). Thus
$$
 H-2(1+\rho)=\min(1,2\lambda)>0 .
$$
In detail, for total degree bound $b$ in $x,s$ the sum of
the extra weights in each parameter row is
$(1+\rho)\binom{b+2}{3}$. The leading coefficient in the
parameter box size in the analogue of
[(6) there](a1-slope-directions.md#bases) is at most
$$
 (1+\rho)b^2-H b(b-1)/2 .
$$
This is uniformly negative for large fixed $b$.
That argument now gives finitely many nontrivial further
relations and hence fixed algebraic equations for each of
$x,s$ outside a proper closed subset of the parameter space.

Apply the [expansion argument](a1-slope-directions.md#expansion)
to these equations. For two parameters assume first that
every nonzero integral combination of $t+1,k$ tends to infinity
in absolute value. Off a finite set of rational limiting
directions from leading coefficients and discriminants, the
argument makes $x,s$, and hence $y$, Laurent polynomials in
divided powers of $T,L$ on a subsequence. Equation (3)
holds identically by separation of monomials. This would
give $\Delta\ge0$ at all positive real $T,L$ by
Cauchy–Schwarz, since $z$ is a fixed nonzero constant.
But for $T$ fixed sufficiently large, $RXY$ has order $T^2$
and $DYZ$ has order $T$. Sending $L$ to zero contradicts
this inequality.

<a id="rays"></a>

## 4. The one-parameter alternative

If separation fails, some nonzero integral combination
is constant on a subsequence. In (1) we can ensure this
directly. The two exponents are then in an arithmetic
progression of pairs with positive direction vector.
This gives (4) with $a,l$ integral powers of 10 and $w$
a growing power of 10. The one-parameter expansion argument
has no exceptional directions. After fixing a residue
class and dividing powers once more, $x,y$ are ordinary
polynomials over $\mathbb Q$ in the new parameter.
Indeed negative exponents are impossible by bounded
denominators at 2. We still have (4), with $a,l$ powers
of 10 and possibly new positive $d,m$.

Both $X,Y$ must then be reducible over $\mathbb Q$ by
[the polynomial sign argument](dd-odd-torus.md#five).
For clarity, that last step uses only the identities and
bounds for the two prefix factors. If $Y$ is irreducible,
$Y^2$ divides one of $D(TLx+Zy+z)\pm RXy$ in $\mathbb Q[w]$,
since $Y$ cannot divide both by $\gcd(y,b_2)=1$ and
$\gcd(X,Y)=1$. A polynomial factor of $y,Y$ of positive
degree would give a common integer factor of unbounded
size after clearing fixed denominators. Thus the quotient
for one sign has bounded denominator on evaluation.
The minus quotient is $O(1/L)$ and positive. For the plus
quotient the prime powers assigned to the opposite sign
have bounded product by the difference $2RXy$, contradicting
[the second factor estimate](dd-odd-depth.md#second).
For $X$ use the other two signs and
[the first factor estimate](dd-first-factor.md#result).

Up to nonzero constants the two polynomials $Y,X$ are
$w^d+C/a$ for the respective values $C$ in (2). At the
prime in the statement one of these is Eisenstein after
clearing unit denominators, or its reciprocal polynomial
is Eisenstein. This proves the assertion about (1).
Without this extra test the one-parameter alternative
still gives only the marked directions of Section 3
or the rational direction of a ray. To obtain finiteness
of the list of directions one needs uniform control of
those rays. We give it next.

<a id="fewnomials"></a>

## 5. Uniformity over the arithmetic rays

Use the **two-parameter** relations of Section 3 also on
the rays. A fixed nonzero polynomial in $T,L$ can vanish
identically on (4) for only finitely many directions $m/d$.
Indeed at least two of its monomials must have the same
degree in $w$. Thus outside finitely many directions each
of $x,s$ in the polynomial identities of Section 4 satisfies
a fixed equation over $\mathbb Q(T,L)$ from a finite list.
To see this, keep a subsequence of the infinitely many
points on a given ray on which the same relations apply.
The specialized equalities are polynomial identities.
We can also discard the finitely many directions on which
a leading coefficient vanishes identically.

Let $A(T,L)$ be the leading coefficient for one coordinate
$u$ of degree $j>0$ in its equation. Multiplying the equation
by $A^{j-1}$ gives a monic equation for $Au$. Upon (4) this
has a bounded number of terms in $w$, uniformly in $a,l,d,m$.
By [Fuchs–Mantova–Zannier, Theorem 1.1](https://arxiv.org/pdf/1412.4548),
the polynomial $Au$ has a bounded number of terms as well.
Thus $x,s$ are quotients of polynomials of bounded term count,
with rational coefficients. We use the theorem only on the
numerators after multiplication by the leading coefficients.

Substitute these two quotients in (3) and clear denominators.
Group the terms before addition according to their equal
exponents of $w$. There are only finitely many patterns.
Each pattern imposes a homogeneous system of integral linear
equations on $d,m$ and the exponents of the terms used in
the numerators, since all the exponents from $T,L$ are
integral linear combinations of $d,m$. The coefficient sum
in each group is zero.

The projection of the solution space onto $(d,m)$ has
dimension at most one. Otherwise keep the coefficients from
one instance and choose a second integral solution with
independent projected vector $(d',m')$, allowing negative
entries. Replace every monomial $w^i$ by $w^i v^{i'}$
using the exponents of this second solution. All the same
coefficient sums vanish, so we get (3) as a rational identity
with
$$
 T=a w^d v^{d'},\qquad L=l w^m v^{m'}.
$$
The denominators are nonzero polynomials since they
specialize to the original ones at $v=1$. The displayed
map is surjective on the positive real quadrant by taking
logarithms. Hence (3) would give $\Delta\ge0$ on that quadrant
by continuity, contradicting Section 3. Each pattern therefore
gives at most one direction of a ray. Together with the
finitely many marked directions this proves finiteness of
the full set of positive limiting slopes above $\epsilon$.
