# Exact rank over the field of angular directions

Assume a single solution with $E\ge8$. Take the
[simultaneous elliptic curve](a2-ray24-angle-joint.md#the-two-points)
over the field of rational functions in the angular direction $r$,
for example by setting $(p,q)=(r,1)$. Write $s^2=-31$, $K=\mathbb Q(s)$.

**Theorem.** The ranks of the family and of its quadratic twist are
$$
 \boxed{\quad
 \operatorname{rank}\mathcal E(\mathbb Q(r))=1,\qquad
 \operatorname{rank}\mathcal E^{(-31)}(\mathbb Q(r))=1,\qquad
 \operatorname{rank}\mathcal E(K(r))=2 .\quad}
$$
In particular the sections from the two simultaneous squares and
from the twist span the whole space over $\mathbb Q$ after tensoring
the last group with $\mathbb Q$. This is an assertion about all
rational sections, with no degree bound on numerator or denominator.
The [full group calculation](#heights-and-the-full-groups) below
shows that the two sections freely generate modulo the point of
order two. This yields a [classification of the sections of the
two squares](a2-ray24-angle-joint-sections.md). It does not bound
ranks on individual specializations.

We first use the original real window to control a cubic with
moving coefficients. This step matters for the rank upper bound.
We then descend over the algebraic closure of the **constant field**
and take invariants after removing the common two-torsion point.
The last step accounts for the possible loss from constant twists.

## The pencil has a transitive action on its three partitions

Use $t=z/2$, $h=25t$, $C=6ft^2/5$, $f=496$,
$d=2639t^2-31$, $S=3264t^2-31$. In the rational orthonormal
coordinates $(x,y)$ along $(U,-W)/k,(W,U)/k$ the data are
$$
 \begin{aligned}
 P&=x^2+y^2,& c&=5ky/(6t),&
        \mu&=((C-hk)x+Xy)/(kh),\\
 A&=3264P-625\mu^2,& B&=P-\mu^2,&
 D&=2639c^2+f^2P,\qquad \Delta=D^2-4f^2c^2 A .
 \end{aligned}
$$
The binary forms can be treated as functions in any rational
projective coordinate, keeping their indicated degrees. Changes
of chart multiply $a,b$ in the Weierstrass equation below by
fourth and eighth powers of a common function, giving isomorphic
curves.

Over $K$ the quartic $\Delta$ has four distinct geometric zeros,
and its Galois permutation group contains a three-cycle.
To prove this, use the bidegree $(2,2)$ equation
$$
                  A w^2-D w+f^2 c^2=0.                         \tag{1}
$$
The discriminant in $w$ is $\Delta$. Its discriminant in $(x,y)$
is, by the [pencil identity](a2-ray24-angle-directions.md#a-square-parameter-without-a-radius-cutoff),
$$
       \frac{w}{9t^2}\left(25((2639k+14880t)w-f^2 k)^2+
                       1116 w^2(f^2-3264w)\right).
$$
The factor other than $w$ is irreducible over $\mathbb Q$.
Indeed the reciprocal cubic is
$$
             25v(2639k+14880t-f^2 k v)^2+
                            1116(f^2 v-3264).                  \tag{2}
$$
Every real root has $0<v<3264/f^2$. In this range the factor
$2639k+14880t-f^2kv$ exceeds $14880t-625k>3500z$ since $k<6z$.
Thus $v<1/z^2$. For $v=a_1/b_1$ in lowest terms, clearing (2) gives
$$
   25 a_1((2639k+14880t)b_1-f^2 k a_1)^2
               =1116 b_1^2(3264b_1-f^2 a_1).
$$
Hence $b_1\mid5f^2 k$, impossible since $5f^2 k<10^7 z<z^2$.
The cubic remains irreducible over the quadratic field $K$.

For clarity about the two discriminants, the second projection of
(1) has four simple branch points by (2), including $w=0$.
A whole projective line in one fibre would give at least a double
zero of the discriminant. Excluding this, the cover is locally an
ordinary quadratic with its leading coefficient a unit, by moving
the point at infinity in the fibre. Completing the square proves
smoothness. Its generic fibre is irreducible even over algebraically
closed constants since the discriminant has simple zeros. For the
other projection there is again no whole fibre, since at $c=0$
we have $D=f^2P\ne0$. The same local description and smoothness
force all four zeros of $\Delta$ to be simple.

Here is an elementary reason why the two Galois actions on the
three unordered partitions into pairs agree. On the common smooth
curve over algebraically closed constants, consider nonzero rational
functions with even order at every point, modulo squares. In a
quadratic presentation $Y^2=g(X_0)$, with $g$ a separable quartic
and infinity unbranched, this group consists of even subsets of the
four branch points modulo complement. Indeed, a function $F$ with
even orders has norm a square $h_0^2$ on the line. Write
$F/h_0=V/\bar V$, using $V=1+F/h_0$ unless $F/h_0=-1$, when
$V=Y$ works. Thus $F$ has the class of the base function
$h_0/(V\bar V)$. Its odd orders on the base must be at branch
points. Conversely every even subset gives such a base function
by multiplying the corresponding linear factors. A base function
that becomes a square in this quadratic extension was a square
or $g$ times a square, by comparing the coefficient of $Y$.
This identifies the three nonzero classes intrinsically and
equivariantly. Coordinates with infinity unbranched can be chosen
over $K$.

In the $w$-projection the three nonzero classes are permuted
transitively since one branch point is rational and the other
three form a cubic orbit. Thus the permutation group on the zeros
of $\Delta$ has order divisible by three and contains a three-cycle.
This argument allows a rational linear factor of $\Delta$.

## Two-isogeny descent over the geometric function field

Put $F=\overline{\mathbb Q}(r)$, $\Gamma=\operatorname{Gal}
(\overline{\mathbb Q}/K)$. Use the curves
$$
 \begin{aligned}
 \mathcal E&:\ y_1^2=x_1(x_1^2+a x_1+b),&
 a&=-31(PD-2Ac^2),& b&=775^2 c^4 AB,\\
 \mathcal E'&:\ y_1^2=x_1(x_1^2-2a x_1+b'),&
 b'&=a^2-4b=31^2P^2\Delta .
 \end{aligned}
$$
Here $b,b'$ are both nonsquares in $F$. For $b$ use that
$A,B$ have simple, disjoint zeros. Indeed their determinants are
$3264\cdot31/t^2$ and $-d/h^2$. Also $A=3264B+2639\mu^2$
and $P$ does not vanish at the real zero of $\mu$.
For $b'$ use the preceding paragraph. Also $P$ and $\Delta$ have
disjoint zeros. At $P=0$ the quotient $\mu/c$ has both real and
imaginary parts nonzero, since $X(C-hk)\ne0$ in the window.
But $\Delta/c^4=2639^2+2500 f^2(\mu/c)^2$ there.

Denote the points $(0,0)$ by $T,T'$ and use the isogenies
$$
 \begin{aligned}
 \phi(x_1,y_1)&=(x_1+a+b/x_1,\ y_1(1-b/x_1^2)),\\
 \psi(x_1,y_1)&=((x_1-2a+b'/x_1)/4,\ y_1(1-b'/x_1^2)/8).
 \end{aligned}
$$
They go from $\mathcal E$ to $\mathcal E'$ and back, with kernels
generated by $T,T'$ respectively and composite multiplication by
two. These are the usual two-isogeny formulas. Substitution checks
the equations and the composite by the tangent formula.

For each curve let $\alpha,\alpha'$ denote the square class maps
on $F$-points given by $x_1$, with the identity sent to $1$ and
the two-torsion points to $b,b'$. They are homomorphisms by the
line law. The kernel of $\alpha$ is the image of $\psi$. Indeed
$x_1\ne0$ on the image is a square by the displayed formula and
the equation for $\mathcal E'$. For $x_1$ a nonzero square, solve
for the other abscissa as
$a+2x_1\pm2\sqrt{x_1^2+a x_1+b}$, with square root in $F$ since
$x_1$ is a square. Its ordinate may be taken as the abscissa
times $\pm2\sqrt{x_1}$, choosing the sign to recover the original
point. The assertion for $\alpha'$ follows the same way by scaling
the double companion by $4,8$.

Identify square classes in $F$ with their even subsets of points
of the geometric projective line where the order is odd. This
identification works since the constants are algebraically closed.
At a place outside the zeros of $b$, a pole of $x_1$ has even
order by the leading cube, and a zero has even order by the
linear term. This applies at infinity by changing chart, since
the coordinate changes by a square. Consequently
$$
  \begin{array}{c|c|c}
           &\text{possible support}&\text{two-torsion class}\\ \hline
   \alpha  & c,\ A,\ B & A\cup B\\
   \alpha' & P,\ \Delta & \Delta .
  \end{array}
$$
The letters in the last two columns denote zero sets, so $c$ is
one point and $A$ two points. The exact sequence needed here is
$$
  0\longrightarrow
  \frac{\alpha'(\mathcal E'(F))}{\langle b'\rangle}
  \stackrel{\psi}{\longrightarrow}
  \frac{\mathcal E(F)}{2\mathcal E(F)+\langle T\rangle}
  \stackrel{\alpha}{\longrightarrow}
  \frac{\alpha(\mathcal E(F))}{\langle b\rangle}
  \longrightarrow 0.                                         \tag{3}
$$
This follows from the kernels above and $\psi\phi=[2]$, since
$T$ does not lie in the image of $\psi$. All maps commute with
$\Gamma$.

Each outer space in (3) has invariant subspace of dimension at
most one over $\mathbb F_2$.

* For $\alpha$, the splitting fields of $A$ and $B$ over $K$ are
  $K(\sqrt{51})$ and $K(\sqrt d)$. They are distinct quadratic
  extensions. The rational numbers $51,d,d/51$ are positive
  nonsquares, using $d\equiv8\bmod13$ and $51\equiv-1\bmod13$
  for the last two, and none becomes a square in the imaginary
  quadratic field $K$. Thus the two pairs can be interchanged
  independently. A flip of just one pair cannot change a subset
  by the full set $A\cup B$. An invariant class contains whole
  pairs, so parity excludes $c$. Modulo $A\cup B$ at most one
  dimension remains.
* For $\alpha'$, invariance modulo the four zeros of $\Delta$
  still requires the subset of the two zeros of $P$ to be
  invariant. They are conjugate over $K$. A three-cycle on the
  four zeros of $\Delta$ fixes the fourth point, so it cannot
  change the subset by the full four points. Thus the three
  cycled entries agree. The even parity of the subset of $\Delta$
  makes all four agree. Only the class of $P$ can remain.

Taking invariants is left exact, so the middle invariant space has
dimension at most two. This computation removes constant square
classes before estimating the rank. We justify that step next.

## Returning to the field of constants

Let $M=\mathcal E(F)/\langle T\rangle$ and $H=M^\Gamma$. The
only nonidentity point of order two over $F$ is $T$, by $b'$
nonsquare. There is no point of order four since $\alpha(T)=b$
is nonsquare. Therefore $M$ has no two-torsion.
If an invariant in $M$ is twice a class, that class is invariant
by uniqueness of division. Hence
$$
            H/2H\hookrightarrow(M/2M)^\Gamma,\qquad
                         \dim H/2H\le2 .                       \tag{4}
$$
Doubling representatives embeds $H$ as a subgroup $H_1$ of
$\mathcal E(K(r))$, containing $2\mathcal E(K(r))$. This handles
even the possibility that a representative itself changes by $T$
under conjugation.

For completeness the following elementary descent shows that
$H_1$ is finitely generated. It only needs $H_1/2H_1$ finite.
Choose a finite set of representatives $S_i$ in $H_1$. From
$P_0\in H_1$ choose successively
$$
                     P_j=2P_{j+1}+S_{i(j)}.                    \tag{5}
$$
For the degree height $h_0$ of the abscissa as a rational map
to the line, including the point at infinity, we have
$$
 h_0(2P)\ge4h_0(P)-O(1),\qquad
 h_0(P-S_i)\le2h_0(P)+O(1).                                   \tag{6}
$$
Exactly the same bounds hold for absolute logarithmic height over
$K$ on each fixed good specialization of the coefficients and the
representatives, with constants allowed to depend on that
specialization.

Here are details of the estimates. The duplication formula on the
line is the morphism of degree four given in affine coordinates by
$$
             (x^2-b)^2/(4x(x^2+a x+b)).
$$
The two homogeneous coordinates are coprime since $b b'\ne0$.
For the lower height bound, express sufficiently high equal powers
of both input coordinates as homogeneous polynomial combinations
of the two output coordinates, by the univariate Bézout identities
in the two charts. Bounding these identities place by place and
summing gives the asserted factor four, with a fixed coefficient
cost. For a finite representative with abscissa $u$, the abscissas
of the sum and difference are the two projective roots of the
quadratic with coefficients
$$
    (x-u)^2,\qquad-2(xu(x+u+2a)+b(x+u)),\qquad (xu-b)^2 .
$$
This follows by the line law. The three homogeneous coefficients
in $x$ of degree two never vanish together since $b b'\ne0$.
The height of either root is at most the projective coefficient
height plus $\log 2$, by the local root bound, with no additive
cost for degree height. A root at infinity has height zero. For
the identity representative the second inequality is immediate.
These arguments also work directly on the specialized abscissas
in (5). Omit the finitely many specializations where coefficients
or finite representatives have poles or the curve degenerates.
The homogeneous duplication map and quadratic relation still
hold at possible poles of the other abscissas.

By (5) and (6) the degree heights contract by a factor $1/2$
up to an additive constant. Eventually they stay below a fixed
integer $D_0$ independent of $P_0$. Choose $2D_0+1$ distinct
good specializations in $K$. At each of these the same contraction
makes all sufficiently late abscissas have bounded logarithmic
height with a uniform bound for that specialization. This gives
only finitely many values in the fixed number field, for example
by bounding the coefficients of their primitive minimal polynomials
of degree at most two. Two rational maps of degree at most $D_0$
agreeing at the chosen points coincide by cross multiplication.
Thus the set of possible terminal abscissas is finite, and each
has at most two points over it. Reversing (5) proves finite
generation.

By (4), $H_1$ has rank at most two. The same bound holds for
$\mathcal E(K(r))$ since its doubles lie in $H_1$.

## Attainment

Use the linear angular forms $n,Z$ supplied by the candidate. Then
$$
 \begin{aligned}
 n^2&=A t^2-31P,\qquad Z^2=D t^2+2fct n-31c^2,\\
 G&=Dnt+fc(n^2+A t^2),\qquad b_0=775^2c^4 B .
 \end{aligned}
$$
The [two sections](a2-ray24-angle-joint.md#the-two-points) are
$$
    \mathcal P=(b_0/Z^2,b_0 G/Z^3),\qquad
    \mathcal Q=(-31Ac^2,31s APfc^2).
$$
Even over $F$ their square classes are the individual pairs $B,A$.
Neither is zero nor the class of $T$. The line law and the
two-torsion calculation therefore show that both have infinite order.
Conjugation of $s$ fixes the first and negates the second, proving
independence. The two eigenspaces over $\mathbb Q$ are consequently
one-dimensional. They give the rational and twisted ranks in the
theorem via the twist map. In particular this supplies an upper
bound on the number of independent sections for the entire
simultaneous family, in addition to the
[uniqueness of a linear denominator](a2-ray24-angle-joint-rigidity.md).

## Heights and the full groups

The two displayed points generate the free part in the decompositions
$$
 \begin{aligned}
 \mathcal E(K(r))&=\mathbb Z\mathcal P\oplus\mathbb Z\mathcal Q
                               \oplus\langle T\rangle,\\
 \mathcal E(\mathbb Q(r))&=\mathbb Z\mathcal P\oplus\langle T\rangle,
                  \qquad |\langle T\rangle|=2 .               \tag{7}
 \end{aligned}
$$
On the twist the corresponding rational group is generated by the
image of $\mathcal Q$ and its two-torsion point.
We give the height argument directly from the group formulas.

### Local corrections

For a section $R$ over $F$, write its abscissa as $N/M_0$ with
coprime homogeneous binary forms of degrees $h(R),h(R)-4$.
One gets these by homogenizing to the common weight, since the
abscissa has weight four. At the identity take $(1,0)$ with
$h=0$, and at $T$ take $(0,1)$ with $h=4$. The duplication pair is
$$
       ((N^2-b M_0^2)^2,\ 4N M_0(N^2+a N M_0+b M_0^2)).        \tag{8}
$$
Hence $h(2R)=4h(R)-\sum_v e_v(R)$, where $e_v$ is the common
order in (8), counted over all geometric points of the base.

The zero sets of $c,A,B,P,\Delta$ are pairwise disjoint.
For the remaining cases after the two-descent calculation, at $c=0$
we have $\Delta=f^4P^2$ and $B\ne0$ since $d$ is nonsquare.
An intersection of $\Delta$ with $A$ would make $A$ proportional
to $D$ by conjugacy of the two roots. This fails since $A$ has a
nonzero mixed coefficient in the rotated axes and $D$ is diagonal.
At $B=0$ we have $\Delta=(2639c^2-f^2P)^2$. Again $B$ cannot be
proportional to the diagonal form, and its roots are conjugate.
The assertions involving $P$ and the remaining quadratics follow
from $P$ not vanishing at $\mu=0$. Thus the local orders of $b$
are four at $c$ and one at the four zeros of $AB$, while $b'$ has
order two at each zero of $P$ and one at each zero of $\Delta$.

Work in a regular chart at a base point, with $x=N/M_0$, and write
$\nu$ for the order in its local parameter. In (8) a common zero
occurs only at the node of the reduced cubic. Indeed a pole of $x$
has no common zero, and a finite abscissa must satisfy
$x^2=b$, $x(x^2+ax+b)=0$ on reduction. A nonsingular reduction
remains nonsingular after doubling. For $b=0$ on reduction the
numerator is nonzero away from the node $x=0$. For $b'=0$ on
reduction cancel $(x+a/2)^2$ to get $(x-a/2)^2/(4x)$ away from
$x=-a/2$. This takes the nodal value only at that same excluded
abscissa. Poles stay poles. At the other base points the cubic
is smooth.

* At $\nu(b)=m>0$ with $j=\nu(x)>0$, the common order is
  $2\min(j,m)$. Indeed when $j<m$ the denominator has order $2j$
  and the numerator has at least this order. When $j\ge m$ the
  numerator has order $2m$ and the denominator at least $2m$.
  In this last case doubling takes the point out of the node.
  For $m=4$, the cases $j=1,3$ give new order two of $x(2R)$,
  while $j=2$ gives new order at least four. The case $x=0$
  identically is included as $j=\infty$.
* At $\nu(b')=m>0$ a nodal reduction has $x$ a unit and
  $j=\nu(2x+a)>0$. The identity
  $4(x^2+ax+b)=(2x+a)^2-b'$ excludes $m=1$, since the right side
  would have odd order. For $m=2$ put $F_x=x^2+ax+b$.
  Using $x^2-b=x(2x+a)-F_x$ shows that the common order is two.
  If $j>1$ then $\nu(F_x)=2$ and the next abscissa reduces to
  zero. If $j=1$ and $\nu(F_x)>2$ the next abscissa is a pole.
  Otherwise $x(2R)/x$ reduces to
  $(2x+a)^2/((2x+a)^2-b')$ after cancelling order two, which
  cannot equal one. In all cases the new reduction is nonsingular.

Consequently $8R$ is nonsingular in every fibre and
$$
 \widehat h(R)=\lim_{j\to\infty}4^{-j}h(2^jR)
     =\frac{h(8R)}{64}
     =h(R)-\sum_v\left(\frac{e_v(R)}4+
                    \frac{e_v(2R)}{16}+\frac{e_v(4R)}{64}\right).
                                                                    \tag{9}
$$
In this normalization all contributions are multiples of $1/2$
except possibly at the single zero of $c$. There the total
correction for $j=1,2,3,\ge4$ is respectively $7/8,3/2,15/8,2$,
with zero off the node. In particular
$$
             \widehat h(R)\in\tfrac12\mathbb Z
                        \ \cup\ (\tfrac18+\tfrac12\mathbb Z). \tag{10}
$$
A vanishing height forces $8R$ to be the identity, so the full
torsion over $F$ is $\{O,T\}$ by the previous calculation.

### The parallelogram identity

For two sections with nonsingular reduction everywhere, use
abscissas $N/M_0$ and $U_0/V$. Homogenize the sum and difference
quadratic of (6). Its three coefficients are
$$
 \begin{aligned}
 &(NV-U_0M_0)^2,\\
 &-2((NV+U_0M_0)(NU_0+bM_0V)+2a NU_0M_0V),\\
 &(NU_0-b M_0 V)^2 .
 \end{aligned}
$$
They have no common zero. In a finite chart a common zero would
give equal abscissas with $x^2=b$ and $x(x^2+ax+b)=0$, a node.
When both abscissas are poles the last coefficient is nonzero.
The product of the two linear factors from the abscissas of the
sum and difference also has primitive coefficients by Gauss's
lemma. The two triples thus agree up to a nonzero constant.
Comparison of degrees gives
$h(R+S_1)+h(R-S_1)=2h(R)+2h(S_1)$ for these sections, using
the stated representatives at $O,T$ as well.
Apply this to $8R,8S_1$ and divide by 64 to get the same identity
for $\widehat h$ on arbitrary sections. Thus
$\widehat h(mR)=m^2\widehat h(R)$ by induction. Translation by
$T$ does not affect the height by (9).

### The two generators

The denominator $Z$ of the section $\mathcal P$ has no common
zero with $c B$ by the
[perpendicular evaluations](a2-ray24-angle-joint.md#large-coprime-parts-of-the-denominators).
Hence $h(\mathcal P)=6$. The abscissa vanishes to order four at
$c=0$ and to order one at both zeros of $B$. It does not meet a
node above $P=0$. Indeed the nodal abscissa there is $-31Ac^2$
and the ratio to it is $-31c^2/Z^2$. This is not one, since
$Z^2+31c^2=t(D t+2fc n)$ and $n/c$ has nonzero imaginary part
there, using $n=(Xx-(C-hk)y)/k$ in the rotated axes.
For $\mathcal Q$ we have $h=4$, order two at $c=0$, order one
at the zeros of $A$, and nodal reduction at both zeros of $P$.
Formula (9) gives
$$
 \widehat h(\mathcal P)=6-2-2/2=3,\qquad
 \widehat h(\mathcal Q)=4-3/2-2/2-2/2=1/2 .
$$
Conjugation preserves height and sends $\mathcal P+\mathcal Q$
to $\mathcal P-\mathcal Q$. The parallelogram identity thus
gives $\widehat h(\mathcal P+\mathcal Q)=7/2$.

In the free quotient of $\mathcal E(K(r))$ the two generators
of the respective rational eigenspaces are primitive. Indeed
divisibility of $\mathcal P$ by an integer $m>1$ modulo torsion
would require $m^2\mid24$ by (10), and divisibility of
$\mathcal Q$ would require $m^2\mid4$. The only possibility
$m=2$ in either case is excluded by the square classes $B,A$
modulo $\{1,AB\}$ even over $F$. For any element of the free
quotient, adding and subtracting its conjugate gives integral
multiples of these primitive generators. Therefore its double
lies in their span. The only possible missing class is a half of
$\mathcal P+\mathcal Q$ modulo torsion. Its height would be $7/8$,
excluded by (10). This proves (7).

In particular all nonidentity sections over $\mathbb Q(r)$ whose
abscissa has homogeneous denominator degree below eight are
$$
                T,\qquad \pm\mathcal P,\qquad
                            \pm(\mathcal P+T).
$$
Indeed $\widehat h\le h$ and $|m|\ge2$ gives height at least 12.
Among these, the sections with polynomial abscissa of homogeneous
degree four, allowing zero, are exactly $T$ and
$\pm(\mathcal P+T)$, since
$$
        x(\mathcal P+T)=A Z^2,\qquad y(\mathcal P+T)=-A Z G .
$$
This description permits arbitrary rational functions for both
coordinates before imposing the denominator bound.

The second section is defined before solving the two angular
squares. The rank calculation permits the first section, the one
forced by a solution in the window. It does not show that this
section fails the integral or decimal constraints.

[Exact checks](../checks/ray24/angle_agent_joint_rank.py)
