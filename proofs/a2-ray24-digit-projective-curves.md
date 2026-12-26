# Uniform avoidance of every projective curve by the decimal and Gaussian factors

The [linear interpolation method](a2-ray24-digit-synchrony-interpolation.md)
handles rational parametrizations and intersections of two quadrics.
Here we use **both** rotated coordinates and arbitrarily high
multiplicities. The resulting bound has no genus or smoothness
condition and requires no parametrization.

Use $s^2=-31$, $i^2=-1$ and
$$
 \begin{gathered}
 E=3a+j,\quad 0\le j\le2,\quad q=10^j,\quad
 \Theta=\pi^a,\quad \pi=(1\pm s)(1\pm 2s)/2,\\
 x=\Theta,\quad y=\bar\Theta,\quad u=g,\quad v=\bar g,\quad
 k=uv,\quad z=qxy=10^E,\quad c=744/5,\quad A=2639/4 .
 \end{gathered}
$$
Choose the signs so that $X-sk$ has the higher decimal orders
where $\Theta$ vanishes. Here $g$ is the Gaussian factor in
$c z^2-(25/2)zk+iX=\sigma_G g^2$.
Write $P$ for the four rational coordinates of $(\Theta,g)$ in
the bases $1,s$ and $1,i$. Thus $(x,y,u,v)$ is a fixed invertible
linear change from $P$ over $\mathbb Q(s,i)$.

**Theorem.** Suppose two coprime homogeneous integral equations
of positive degrees $d_1,d_2$ and coefficient heights at most
$B\ge2$ vanish at $P$ for a legal point. Then
$$
                  \boxed{ E\le C_{d_1,d_2}(1+\log B) . }       \tag{1}
$$
The constants are effective and independent of the sign choices.
In particular this is a power lower bound in $z$ for the
coefficient height of any pair of fixed degrees, including
reducible equations with no common factor. More generally it
applies to any system of bounded-degree equations defining a
projective locus of dimension at most one. Indeed equalize
degrees with monomial multiples and choose a second combination
avoiding all the irreducible factors of a first nonzero equation.
A grid of integers from zero through the degree suffices, by
applying the polynomial grid test to the product of one
nonvanishing linear condition for each factor.

## The two coordinates

Put
$$
 R=\frac{x^2(X+sk)}{z^2},\qquad T=\frac{y^2(X-sk)}{z^2},
 \qquad H=\frac{Ak^2+3720zk-c^2z^2}{q^2}.
$$
The conic gives
$$
           RT=H,\qquad q^2(y^2 R-x^2 T)=2s k .                \tag{2}
$$
All four entries of $P$ have fixed denominators and are
$O(\sqrt z)$ at every archimedean embedding, and $R,T$ have
fixed denominators and are $O(z)$. For the latter assertions
use the [rotated coordinates](a2-ray24-digit-synchrony-interpolation.md#interpolation-at-the-two-gaussian-factors).
At the primes over $k$, the two Gaussian factors are coprime,
$x,y$ are units, and
$$
 \begin{array}{ll}
              R\equiv i c x^2\bmod u,&
              R\equiv -i c x^2\bmod v .
 \end{array}                                                  \tag{3}
$$
These assertions hold in any extension with valuations
interpreted as ideal orders. Also $R$ is a unit at these
primes, since both $X$ and $z$ are. We will use the first
equation of (2) for a homogeneous calculation, and the second
to recover a nonhomogeneous equation at the end.

## Reduction to one integral curve

Set $D=d_1d_2$. Throughout this proof bounded means effectively
bounded in $D$ and small means of bounded algebraic degree
and absolute logarithmic height $O_D(1+\log B)$. A bounded
list of small numbers has a common denominator of logarithmic
size $O_D(1+\log B)$ and all its conjugates have logarithmic
size at most this large. We work over $\Omega=\overline{\mathbb Q}$.

Take an irreducible component $C$ of the projective intersection
through $[P]$ in the coordinates $(x,y,u,v)$. The intersection
is pure of dimension one, and $\deg C=d\le D$. We justify
below that $C$ has small defining equations and the required
linear algebra can be performed with small coefficients.
Let $\mathcal A=\Omega[x,y,u,v]/I(C)$ be the homogeneous
coordinate ring. It is a domain, and $xyuvH$ is nonzero in it
by the candidate. Write $h(l)=\dim\mathcal A_l$ for $l\ge0$.
The elementary bounds
$$
                  dl-d^2\le h(l)\le dl+1                      \tag{4}
$$
suffice. For the upper bound evaluate on $dl+1$ distinct
points and use Bézout. For the lower bound use a general
linear projection birational onto a plane curve of degree
$d$, whose coordinate ring injects. The dimensions of plane
forms modulo a single equation of degree $d$ give (4), also
for a line. For a nonplanar curve one can see generic
birationality by considering secants through two distinct
points. The incidence of these pairs and a point on the secant
has dimension three. A general centre is therefore on only
finitely many such secants or none, and can be chosen off
the curve. The image degree follows by pulling back a general
line. Planar curves allow a projection isomorphic on the
ambient plane.

## A strict surplus of sections

Give $R,T$ weight two and form the domain
$$
              \mathcal B=\mathcal A[R,T]/(RT-H).
$$
Indeed over the fraction field of $\mathcal A$ one can use
$T=H/R$, and the normal monomials $1,R^j,T^j$ for $j>0$
are independent already over that field. Take $n=8d+8$.
Seek a nonzero homogeneous element
$$
        F=\sum_{j=1}^n (A_j R^j+B_j T^j),\qquad
                          A_j,B_j\in\mathcal A_{2n-2j}.        \tag{5}
$$
We omit the constant monomial deliberately. The dimension
available is at least
$$
             2\sum_{j=1}^n h(2n-2j)
                   \ge 2d n(n-1)-2nd^2.                      \tag{6}
$$

Replace $T$ by $H/R$ in $R^n F$ and expand the resulting
polynomial in $R$ about $i c x^2$,
$$
                    R^n F=\sum_{j=0}^{2n} C_j(R-i c x^2)^j .
$$
The expansion is in $\mathcal A[R]$ and $C_j$ has degree
$4n-2j$. Impose the linear conditions
$$
                   C_j\in u^{\,n-j}\mathcal A_{3n-j},
                                     \qquad 0\le j<n.         \tag{7}
$$
Impose the same conditions at $-i c x^2$ with $v$ in place
of $u$. Each condition (7) costs at most
$$
             h(4n-2j)-h(3n-j)\le d(n-j)+d^2+1
$$
by injectivity of multiplication by $u^{n-j}$ and (4).
The total cost over both signs is at most
$$
                       d n(n+1)+2n(d^2+1).
$$
This is strictly less than (6), since $dn-3d-4d^2-2>0$.
No independence of conditions at singular or common points
is required. We obtain a nonzero $F$ as in (5), and the
linear equations give small representatives of its coefficients
and of all the multipliers in (7).

In particular one should not interpolate only the pure powers
of $R$. The second coordinate contributes another full set
of sections in (6), and the equation $RT=H$ keeps the cost
of the two Taylor expansions unchanged in leading order.

## Divisibility and the final dimension drop

Evaluate at the candidate. At each prime dividing $u$, the
terms of the first expansion with $j<n$ have at least $n$
copies of the order of $u$ by (3) and (7), apart from the
fixed and small coefficient denominators. For $j\ge n$ use
(3) alone. Divide by the local unit $R^n$. At primes dividing
$v$ use the other expansion. Outside $k$ there is no new
denominator. Thus
$$
                         \eta=F(P,R,T)/k^n                    \tag{8}
$$
has a small common denominator, where $P$ indicates evaluation
after the fixed coordinate change. This argument only requires
clearing a bounded list of coefficients, since the
multipliers in (7) have small representatives as well.
At all archimedean embeddings the numerator is at most
$B^{O_D(1)} z^n$, while $k>5z$. Therefore $\eta$ is small.

In the three-dimensional graded domain $\mathcal B$ the
homogeneous element $F-\eta k^n$ is nonzero by the omitted
constant term and normal form in (5). Its zero set has
dimension at most two. Each component is stable under the
weighted scaling by $\mathbb G_m$, since that group is
connected. On the open set $k\ne0$ the second equation of
(2) cannot hold identically on such a component. Its two
sides scale with respective weights four and two, and the
second side is nonzero. Consequently the full solution set
of these additional equations on $k\ne0$ has dimension at
most one.

Eliminating to $x,y$ gives a nonzero polynomial of bounded
degree with small coefficients vanishing at $(\Theta,\bar\Theta)$.
Take its coefficient norm to $\mathbb Q(s)$ after clearing
denominators. Remove the largest common power of the second
variable and set that variable to zero. The resulting nonzero
polynomial takes a value of order at least $E-2$ at $\Theta$
on the unit side above 5. Multiplying by the polynomial at
$-\Theta$ yields a polynomial in $\Theta^2$. The
[power estimate (5)](a2-ray24-compact-direction.md#the-direction-at-the-unit-place)
proves (1), including a constant specialization.

## Effective coefficient control

Here are details that avoid a height assumption on a
parametrization, a smooth model or generators of its ideal.
Use the elementary [bounded construction for algebraic systems](a2-ray24-ramified.md#bounded-constructions).
Only that algebraic construction is needed. Its univariate
projection argument also allows bounded first-order formulas
over $\Omega$ by replacing universal quantifiers with negated
existential ones. In particular a nonempty such system with
small coefficients has a solution in small numbers.

Every geometric component of degree at most $D$ is cut out
set-theoretically by forms of degrees at most $D$. Indeed
for an outside point choose a projection to a plane whose
centre is off the union of the lines joining the point to
the curve. The union has dimension at most two. The image
of the point lies off the projected curve, of degree at most
$D$. Pull back an equation separating them. Equalizing
degrees by monomial multiples and taking a basis gives a
bounded list. The same argument covers a line.

To select the individual components, cover the intersection
by a maximal number of irredundant closed subsets each given
inside the intersection by such a list of degree-$D$ forms.
The number is exactly the number of components. Every
component must lie in some member, and irredundancy requires
each member to contain a component contained in no other
member. With the maximum number achieved, require also that
no member can be strictly shrunk within this class while
retaining the cover. The resulting members are exactly the
individual components, since each can be shrunk to its own
component. These are bounded first-order conditions, including
strict containment and irredundancy, with at most $D$ members.
They therefore give small defining lists for all the components.

In each degree used above, the subspace of forms vanishing on
$C$ is specified by the condition of vanishing at all its
points. A basis with a maximal number of independent members
can be chosen small by the same argument. Thus (5) and (7)
are ordinary bounded linear algebra with small coefficients
in the actual coordinate ring. One can equivalently impose
the linear equations and nonvanishing in (5) directly by
first-order conditions.

Finally the locus projected to $x,y$ in the preceding section
is constructible with bounded degree and small coefficients,
by the same univariate elimination, using $k\ne0$. Its closure
has dimension at most one. In a disjunct containing the given
point there must therefore be a nonzero equality polynomial
in $x,y$, since a nonempty set described solely by inequations
would be dense. This supplies the small eliminant used above.
