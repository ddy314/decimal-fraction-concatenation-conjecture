# The smooth double cover at rank three

Continue with the [integer lift](a2-ray24-intersection.md) and the
[height conventions and spectral input](a2-ray24-kummer.md). The estimates
using Theorem 10.2 of the December 14 preprint are conditional on it.

Take $d=3$ and suppose projection of $V$ to $(U,z)$ has rank four.
Put $T=H'$ and $b=\log(10^5T)$. Maximal minors give
$$
 DW=M(A)+z C,\qquad G(v)=[vv^t,C],\qquad H(v)=[vv^t,M(v)].
$$
Here $D$ is a positive integer, the entries of the symmetric matrix $M$
are quadratic forms and those of $C$ are integers. The three sets of
coefficients are bounded by $T$. In particular $|G|_\infty\le 2T$,
$|H|_\infty\le4T$. The first polar identity gives
$$
 4Dz^2-G(A)z-H(A)=0,\qquad (8Dz-G(A))^2=F(A),\qquad F=G^2+16DH .
$$

**Claim.** If the binary quartic $F$ has four distinct geometric roots,
then $H'>z^{1/50000}$. This is uniform over all the coefficients and
allows multiple roots of $H$. It uses the full scale of the integer
$z$, even when neither individual linear factor of a chosen projection
carries most of the decimal divisibility.

## Two projections from one factorization

Suppose to the contrary that $T\le z^{1/50000}$. Thus
$b/l\le 1/50000+12/4600000$, where $l=\log z>4600000$. In particular
$H$ is nonzero, and $H(A)\ne0$ by the rational root bound and the
lower bound on $|A|_\infty$. Split $H=r s$ over its splitting field
into two quadratic forms, grouping any two normalized linear factors
for $r$ and assigning the rational leading scalar to $s$. For either
group the affine coefficient height (include a coordinate one) is at most
$2b$, by the Mahler measure bound and multiplication of two linear forms.

For each choice of the denominator $r$ or $s$ let
$$
 y=z/r(A),\qquad P=\sum_{v\mid10} n_v\max(0,\nu_v(y)).
$$
There is a choice with
$$
                 P\ge(l-15b)/2,\qquad h(y)\le P+.04l+4b.      \tag{1}
$$
For the first assertion set $a=\nu_v(z)$, $c=\nu_v(r(A))$,
$d'=\nu_v(s(A))$ and $j=\nu_v(4Dz-G(A))$. Then $c+d'=a+j$.
The two positive parts $(a-c)_++(a-d')_+$ sum to at least
$a-\max(0,\min(a,c,d',j))$. If this minimum is positive, call it $m$.
Then $G(A),r(A),s(A)$ have valuations at least $m$.
Both derivatives of $F=G^2+16Drs$ at $A$ have valuation at least
$m-B_v$ where $B_v$ bounds the coefficient denominators of $r,s$
and $\sum n_v B_v\le 4b$. In fact one may take the maximum of the
individual denominator bounds. Since the normalized factors have a
coefficient one, the sum of the two denominator bounds is at most
the sum of the linear factor heights of $H$, hence at most $b$.
The nonzero resultant of the two derivatives has absolute value at
most $6!(320T^2)^6\le\exp(12b)$, since $|F|_\infty\le80T^2$.
The Sylvester identity and primitivity of $A$ bound $m$ above by the
valuation of this resultant plus $B_v$. Summing proves the first
bound with room to spare. For the second, compute $h(1/y)$.
At infinity $|A|_\infty^2/z\le K^2\le z^{.04}$. At primes away from
10 only the coefficients of $r$ can give poles. This proves (1).

After choosing the orientation write
$$
 B_t(X,Y)=4D t^2 r(X,Y)-tG(X,Y)-s(X,Y),\qquad
 Q(t)=\mathrm{disc}_{X,Y} B_t.
$$
Use the homogeneous quartic for $Q$ even when its leading coefficient
vanishes. Then $B_y(A)=0$, so $Q(y)$ is a square in the splitting
field of $H$. For example if $A_1\ne0$ and $B_y=aX^2+b_1XY+c_1Y^2$,
the square is $(b_1+2c_1 A_2/A_1)^2$. Moreover
$$
                     \mathrm{disc}\,Q=\mathrm{disc}\, F\ne0.   \tag{2}
$$
Indeed the discriminant in $t$ of $B_t$ is $F$. For a general
bihomogeneous $(2,2)$ form its two quartic discriminants have the
same invariants $I=12ae-3bd+c^2$ and
$J=72ace+9bcd-27ad^2-27b^2e-2c^3$ in descending quartic coefficients.
Expansion in the nine independent coefficients verifies both identities,
and the discriminant is $(4I^3-J^2)/27$.
The [exact verifier](../checks/ray24/double_cover.py) checks these
polynomial identities before any specialization.

## A four-sheeted lift with three rational targets

All matrix heights below are projective heights on the list of entries.
For a nonzero invertible two by two matrix $M_0$ write
$$
 c_v(M_0)=\nu_v(\det M_0)-2\min_{i,j}\nu_v((M_0)_{ij}).
$$
Then $\sum_{v\text{ finite}} n_v c_v(M_0)\le 2h(M_0)+\log 2$.
For projective pairs use the finite-place contact
$\rho_v(u,w)=\nu_v(\det(u,w))-\min_i\nu_v(u_i)-\min_i\nu_v(w_i)$.
Under $M_0$ contact decreases by at most $c_v(M_0)$, by applying
the determinant identity to the two vectors and the inverse matrix.
The analogous global upper bound is
$h(M_0 u)\le h(u)+h(M_0)+\log 2$.

The sum of the heights of the four zeros of $Q$ is at most $8b$.
Indeed the affine coefficient height of the list $4Dr,G,s$ is at
most $5b$ by the factor bounds (the two factor lists together cost
at most $3b$). More precisely the list $r,s$ costs at most
$2b+\log 2$ by the product estimate on the four linear factors and
one leading scalar. Adding $4D$ and the coefficients of $G$ costs at
most $b$. Taking the quadratic discriminant and bounding the sums
of coefficients costs at most another $\log 60$ after doubling.
Apply the Mahler measure bound at every embedding. In particular
$y$ cannot be a zero of $Q$ by (1).

Choose three distinct zeros $\beta_1,\beta_2,\beta_3$ different
from zero, allowing infinity. Let $m$ be the Möbius transformation
sending $(\beta_1,\beta_3,0)$ to $(0,\infty,1)$ and put
$\lambda=m(\beta_2)$. Then $\lambda\ne0,1,\infty$,
$h(m)\le9b$, $h(\lambda)\le18b$ by the determinant formula
for the cross ratio. Take a preimage $x$ under
$$
             m(y)=\frac{\lambda}{4}(x+x^{-1})^2.              \tag{3}
$$
Solving first for $x+x^{-1}$ and using
$2h(x)\le h(x+x^{-1})+\log 2$ gives
$h(x)\le h(y)/4+8b$. The last height inequality follows locally
from $[X^2+Y^2:XY]$, with no loss at finite places.

The four inverse images of $1$ in (3) are the distinct zeros
$\alpha_j$ of $q(X,Y)=\lambda(X^2+Y^2)^2-4X^2 Y^2$.
Their heights sum to at most $20b$. At each finite place
$$
 \sum_{j=1}^4\rho_v(x,\alpha_j)
       \ge \rho_v(m(y),1)\ge\rho_v(y,0)-c_v(m).
$$
For the first comparison use the Gauss norm of $q$. The minimum
coefficient valuation is $\min(\nu_v(\lambda),\nu_v(4))$ and
evaluation of the defining pair of the map in (3) can only increase
the common valuation. Keep the three roots with largest total contact
above 10, and map them by $m'$ onto $0,1,\infty$ in any order.
The cross-ratio determinant formula gives $h(m')\le41b$.
For $u=m'(x)$ we have
$$
 h(u)\le P/4+.01l+55b,\qquad
 \sum_{v\mid10} n_v\max_{a\in\{0,1,\infty\}}\rho_v(u,a)
                       \ge 3P/4-275b.                         \tag{4}
$$
Indeed the three targets have distinct reductions, so the maximum
equals the sum. The loss is at most $3(2h(m')+\log2)$ after
retaining at least $3(P-2h(m)-\log 2)/4$. None of these exact
target values occurs since $m(y)\ne1$.

## Field of definition

Take a Galois field $E$ containing the preceding data, all conjugates
of the covers and $i$. It can be chosen with
$$
                      \mathcal D_E\le55b+1100.                 \tag{5}
$$
For details, let $J_H$ be the primitive squarefree part of $H(X,1)$
and $a_H$ its original leading scalar in $H$, including content.
In degree zero or one omit the discriminant of $J_H$. Away from primes
dividing
$$
               6 a_H\,\mathrm{disc}(J_H)\,\mathrm{disc}(F)
$$
the normalized factors of $H$ are integral with unit scalar and
distinct directions have distinct reductions. Their splitting field
is unramified there. The coefficients of $Q$ are integral with unit
discriminant by (2), so its roots also split over an unramified
extension. This statement for binary forms includes a root reducing
to infinity, by changing affine charts. The value $Q(0)$ is the
discriminant of $s$. It is either zero or a unit since $s$ is a
product of the chosen linear factors with unit scalar. Thus the
three selected nonzero roots are still distinct from zero on reduction.
In particular $m$ has good reduction and $\lambda,1-\lambda$ are units.

If $y$ reduces to one of the four roots of $Q$, its contact with
that root is even since $Q(y)$ is a nonzero square and homogenizing
uses a fourth power. Hence both $m(y)/\lambda$ and
$m(y)/\lambda-1$ have even valuations. Their square roots suffice
for (3), by adding and subtracting $x+x^{-1}$ and $x-x^{-1}$.
Thus the lift is unramified too. The same argument at $m(y)=1$
applies to all four $\alpha_j$. These properties pass to the normal
closure. The log radical of the displayed product is at most $55b$:
the coefficients of $J_H$ are bounded by $10^3 T$ by the factor
bound, and the two discriminants use Sylvester determinants of size
at most seven with the coefficient bounds $10^3T,80T^2$ respectively.
One may first remove any simple factor at infinity, retaining its
resultant with the remaining binary form.

The field splitting $H$ has degree at most $24$. There are at most
six conjugate choices of $r$, then at most $24$ ordered choices of
the three zeros of $Q$ for each. The degree of $E$ is bounded by
$2\cdot24^{1+6+2\cdot6\cdot24}$ by adjoining the splitting fields of
the two quartics for $x$ and the $\alpha_j$. All prime divisors of
the degree are 2 or 3. The local different bound used in the
[rank-two argument](a2-ray24-kummer.md) gives (5) since the logarithm
of this degree plus $\log6$ is less than $1100$.

## Finite-place comparison

Apply the same [single-interval pivot estimate](a2-ray24-kummer.md#1-a-numerical-consequence-of-the-spectral-inequality)
with *all* labels active, rational flags $0,1,\infty$, order $10$
and $I=[4/5,6/5)$. At each place over 10 use the closest flag with
weight $(\rho_v-10\log p)_+$. Their total mass $W$ is at least
$3P/4-275b-24$ by (4). Arrange the three images under $m'$ so
that the weight at $1$ is at most $W/3$. The six permutations
of the targets use unimodular integral matrices, so they just permute
the contacts. The bound for $h(m')$ holds for every ordering.
By (1), (4) and the product formula, the mass on each line is at most
$h(u)+\log2+10|R|<W/2$, where $R=\int_I du/u^2=5/12$.
This checks stability.

Here $J=1/6+\log(25/24)/2$. Relative to (10) in the rank-two
argument, the factor two disappears and only the flag $1$ has
positive height. The positive-sign reflected term in (2.4) is now
included. Together with the one-interval term and the Euclidean
height correction it costs less than $100$ after division by $10R$
(use $u,u'\ge 4/5$). We obtain
$$
 .42W < \left(\frac JR-\frac{\log\sqrt2}{30R}\right)W
             \le h(u)+5\mathcal D_E+100 .
$$
But
$$
 .42(3P/4-275b-24)>P/4+.01l+55b+5(55b+1100)+100
$$
by (1) and the bounds on $l,b$. The [rational checks](../checks/ray24/double_cover.py)
verify the strict margins. This proves the claim. Singular quartics
and rank-three lifts in which $z$ is already a linear form in $U$
require separate arguments.
