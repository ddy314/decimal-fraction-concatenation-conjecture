# Simultaneous two-descent in the angular directions

Assume one solution at $z=10^E$, $E\ge2418706$. Write $L=\log z$,
$K=z^{1/2000}$. Use either the angular lattice or its
[fourth-precision sublattice](a2-ray24-fourth-root.md#gaussian-image).
Write $T_2$ for its second Euclidean minimum and fix an oriented
Gauss-reduced basis $e_1,e_2$ in order of length.

**Theorem.** One can choose $\lfloor L/100000\rfloor$ primitive
directions of length at most $K T_2$ with all the following properties.
The same statements hold for $\lfloor z^{1/30000}\rfloor$ directions
if independence in the first assertion is requested on **every subset
of at most three directions**.

* The eight integers
  $$ P,\quad A,\quad B=P-\mu^2,\quad \Delta,\quad
                        c,\quad\mu,\quad n,\quad Z                 \tag{1} $$
  on each direction are jointly independent modulo rational squares,
  including across the specified directions. In fact the absolute
  squarefree kernel of **any nonempty product** exceeds $z^{1/100000}$,
  even after multiplication by any product of $z,k,X,S,d,C/h-k$.
* Each [marked genus-one curve](a2-ray24-angle-directions.md#a-single-marked-genus-one-curve-required-by-every-solution)
  has both marked fibres irreducible, with dihedral group of order
  eight at infinity and an irreducible quartic modulo 43 there.
  The dihedral splitting fields are jointly linearly disjoint over
  $\mathbb Q$ on the same subsets as in the first assertion.
* On the elliptic curve (4) below and its twist by $-31$ there must
  be rational points of infinite order. Neither point is twice a
  rational point modulo torsion. No two different directions have
  rationally isogenous curves, even allowing arbitrary quadratic twists.
* For each untwisted point the denominator of its reduced
  $x$-coordinate is divisible by $D_*^2$, where
  $$                 D_*> z^{49/50}T_2>z^{1.48}.              \tag{2} $$
  The $D_*$ are pairwise coprime. All their primes are primes of
  good reduction larger than $\lfloor K/10^6\rfloor$. At the two
  decimal primes the points instead satisfy the exact contacts (6).

The same $t=z/2$ is used on every curve. The size bound applies at
the natural scale when $T_2=O(\sqrt z)$ and also covers unequal
minima. A [two-direction version](#two-directions-at-a-constant-multiple-of-the-second-minimum)
has length at most $3\cdot10^7 T_2$ and a bounded determinant
multiple. The conclusion is necessary. In particular it does not bound
the number of these positive-rank curves from above.

The simultaneous family admits a converse and a complete description of its rational sections. A
[linear denominator passing simultaneous tests](a2-ray24-angle-joint-rigidity.md)
recovers the underlying Gaussian conic. Over the
[field of directions](a2-ray24-angle-joint-rank.md) the two points
generate the full group modulo torsion after adjoining $\sqrt{-31}$.
On the [original genus-one curve](a2-ray24-angle-joint-sections.md)
there are exactly four rational sections for each parameter degree
$6j(j+1)$ and none for any other degree.

## The two points

Use the [angular notation](a2-ray24-angular-thue.md#the-equation)
$\sigma=M+iN$, $g^2=U+iW$, $|g|^2=k$, $h=25t$, $f=496$,
$C=6ft^2/5$, $d=2639t^2-31$, $S=3264t^2-31$.
For $\zeta=p+iq$ put
$$
 \begin{gathered}
 R+iI=\zeta g^2,\qquad h\mu+i n=\sigma\bar\zeta,\qquad
 u=I/(6h),\quad c=125u,\quad Z=125(R+k\mu)/6,\\
 P=p^2+q^2,\quad A=3264P-625\mu^2,\quad D=2639c^2+f^2P,\qquad
 \Delta=D^2-4f^2 c^2 A.
 \end{gathered}
$$
In particular $P,A$ are positive definite. We have
$$
        n^2=A t^2-31P,\qquad Z^2=D t^2+2fc t n-31 c^2 .        \tag{3}
$$
Define
$$
 \begin{gathered}
 a=-31(PD-2Ac^2),\qquad b_0=775^2 c^4 B,\qquad b=A b_0,\\
                 \mathcal E:\quad y^2=x(x^2+ax+b).            \tag{4}
 \end{gathered}
$$
For example (4) comes from the determinant of the pencil of (3),
homogenizing with a fourth coordinate. The determinant at the
combination $\lambda$ times the first quadric plus the second is
$-31(P\lambda+c^2)(A\lambda^2+D\lambda+f^2c^2)$. Use
$x=-31A(P\lambda+c^2)$ and multiply the determinant by $(31AP)^2$.
In particular
$$
                  a^2-4b=31^2 P^2\Delta.
$$
Only the explicit curve and points will be needed.

Put $G=Dn t+fc(n^2+A t^2)$, $s^2=-31$. Two points on (4) are
$$
 \mathcal P=\left(\frac{b_0}{Z^2},\frac{b_0 G}{Z^3}\right),
 \qquad
 \mathcal Q=(-31 A c^2,31s AP f c^2).                        \tag{5}
$$
Indeed $G^2=b_0+a Z^2+A Z^4$ follows by substituting (3), and
substitution of the second point uses $Ac^2-PD+f^2P^2=625c^2B$.
The second point gives a rational point on the twist by $-31$,
using the model with coefficients $-31a,31^2 b$ and coordinates
$(-31x,-31s y)$.

Suppose (1) is independent. The only nonzero rational point of
order two on either model is $\mathcal T=(0,0)$, since $\Delta$ is
nonsquare. The square class map has value $1$ at the identity,
$b$ at $\mathcal T$, and $x$ elsewhere. It is a homomorphism by the
line law. For a nonvertical line the product of the three nonzero
abscissas is the squared intercept, or the two remaining abscissas
have product $b$ if the line passes through $\mathcal T$. Vertical
lines give equal classes. Since $b$ has nonsquare class $AB$, there
is no point of order four. Torsion maps into $\{1,AB\}$ since odd
torsion maps to $1$. The classes of the two rational points, on
their respective models, are $B$ and $A$. Neither belongs to this
set. This proves both assertions about divisibility and order.

Translation by $\mathcal T$ sends $x$ to $b/x$. For the two points put
$$
 R_*=\frac{x(\mathcal P)}{x(\mathcal Q+\mathcal T)}
       =\frac{-31 c^2}{Z^2}.
$$
On the selected directions the simultaneous bounds are
$$
 \boxed{\quad v_2(R_*-1)=E+4,\qquad v_5(R_*-1)=E-3,\qquad
                       |R_*|< 10 K^2/z^2 .\quad}              \tag{6}
$$
Indeed we arrange $u,n$ to be units at both primes and
$|Z|\ge20z T_2$. Equation (3) gives $v_2(Z)=0$, $v_5(Z)=3$.
In $Z^2+31c^2=t(Dt+2fcn)$ the second summand in parentheses
has valuations $5,3$ respectively, strictly smaller than those
of the first. At infinity use $|c|<10 K T_2$.

## Separating the curves and their fields

For an elliptic curve (4) with $b,a^2-4b$ nonsquare, consider the
pair of square classes $\{b,a^2-4b\}$. It is unchanged by quadratic
twisting. Curves connected by a rational isogeny must have
intersecting pairs, provided both curves meet these nonsquareness
conditions. Here are details. An odd degree isogeny preserves the
Galois module of points of order dividing two, hence the field
$\mathbb Q(\sqrt{a^2-4b})$. For even degree the kernel meets the
two-torsion nontrivially and contains $\mathcal T$, by Galois
stability. The isogeny then factors through
$$
       (x,y)\longmapsto (x+a+b/x,\ y(1-b/x^2)).
$$
Indeed this map to the model with coefficients $-2a,a^2-4b$ has
degree two and identifies exactly the translates by $\mathcal T$
on a generic fibre. The invariant function field is therefore its
pullback. The new pair is the old pair interchanged since the new
quadratic discriminant is $16b$. Iteration reduces to odd degree.
Our pairs are $\{AB,\Delta\}$, disjoint by (1).

By the [splitting calculation](a2-ray24-angle-directions.md#forcing-irreducible-quartics-even-for-very-unequal-minima)
the dihedral field has quadratic subfields with classes
$A,\Delta,A\Delta$. Indeed it contains the square roots of $A$ and
$\Delta$, and the dihedral group of order eight has abelianization
of order four. The independence in (1) proves the disjointness
claim by induction. A nontrivial intersection with the compositum
of the preceding fields would be Galois of degree a power of two
and contain a quadratic field. On the preceding direct product every
quadratic character is a product of characters of the factors.
This contradicts independence. The same argument allows the
additional quadratic fields of the other entries of (1), after
removing $A,\Delta$.

## A progression with two prescribed decimal units

Write $\ell\wedge m$ for the determinant of the columns of values
of two linear forms at $e_1,e_2$. Their oriented basis determinant
is $6h\delta$ for $\delta=1$ or $3$. Direct expansion gives
$$
 u\wedge n=-\delta X,\qquad
 Z\wedge\mu=125\delta X,\qquad
 Z\wedge c=125\delta f t k.                                   \tag{7}
$$
In particular $u,n$ are independent modulo 2 and 5. Prescribe them
both to be units at these primes. At 11 and 43 prescribe the
projective residues from the [dihedral test](a2-ray24-angle-directions.md#forcing-irreducible-quartics-even-for-very-unequal-minima).
The four primes are distinct. Put
$$
            m=4730,\qquad m'=7m,\qquad J=\lfloor K/10^6\rfloor.
$$
By (7) the content of $Z$ divides $125\delta$, since $(X,ftk)=1$.
Choose $v=e_2+q_0 e_1$ with $0\le q_0\le5$ such that none of
$c,\mu,n,Z$ vanishes there and $7\nmid Z(v)$. Each nonzero linear
form rules out at most one integer, and the last test rules out
at most one more since $Z$ has content prime to 7.

Let $b_1$ be the product of those of the four prescribed primes
where the chosen direction is $v$ modulo that prime. Choose
$N_1=b_1 7^r$ with
$$
                  100T_2/|e_1|\le 7^r<700T_2/|e_1|.
$$
There is an integer $|a_1|\le m'/2$, equal to $1$ modulo 7 and
modulo $b_1$, for which $N_1 e_1+a_1 v$ meets all four projective
conditions. At each remaining prime the first coordinate in the
basis $e_1,v$ is a unit and determines the scaling. Thus all vectors
$$
            \zeta_j=N_1 e_1+(a_1+\epsilon m'j)v,\qquad
                         1\le j\le J                          \tag{8}
$$
are primitive in the given lattice, on distinct directions. The sign
$\epsilon=\pm1$ makes $N_1 Z(e_1)+a_1 Z(v)$ and $\epsilon Z(v)$
have the same weak sign. The power of 7 keeps the transverse
displacement comparable to $T_2$ even if the minima are very unequal.

The lengths are at most $(700m+6m'(1+J))T_2<K T_2$. Since the sine
of the basis angle is at least $\sqrt3/2$, we have
$$
       \sqrt{75z}\le T_2\le260z,\qquad
       \max_i |Z(e_i)|/|e_i|\ge\|Z\|/2>50z.
$$
Here $\|Z\|$ is the Euclidean norm of the linear form on the angular
plane. It lies between $100z$ and $400z$ by the triangle inequalities
applied to $125(R+k\mu)/6$ and the ray window. The sign choice
gives $|Z(\zeta_j)|\ge m' |Z(v)|$ and
$|Z(\zeta_j)|\ge2N_1|Z(e_1)|/3$ by $|a_1|\le m'/2$.
Use $|Z(e_2)|\le |Z(v)|+5|Z(e_1)|$ for the second basis vector.
Consequently
$$
                  20zT_2\le |Z(\zeta_j)|<z^{2.01}.            \tag{9}
$$
This proves (6) throughout (8).

## Large coprime parts of the denominators

Put $F=125\delta$ and evaluate the binary forms on the perpendicular
to the column of $Z$ in basis coordinates. The values there are
$$
 \begin{aligned}
 P_\perp&=F^2(C^2+X^2), & B_\perp&=F^2 C^2,\\
 A_\perp&=F^2(3264C^2+2639 X^2),& c_\perp^2&=F^2 f^2 t^2 k^2,\\
 \Delta_\perp&=31(F f)^4 k^3(31k-4hC).                       \tag{10}
 \end{aligned}
$$
For the first equation multiply $\|Z\|^2$ by the squared basis
determinant and use $X^2=S k^2-(C-hk)^2$. Use (7) for $B,A,c^2$.
For the last one expand
$\Delta=(2639c^2-f^2P)^2-2500 f^2 c^2 B$ and use
$X^2+C^2=d k^2+2hC k$. In particular $\Delta_\perp<0$.

Exclude the primes of
$$
 N_*=2\cdot3\cdot5\cdot11\cdot31\cdot43\cdot
        ktX S d(C/h-k)(C^2+X^2)(3264 C^2+2639 X^2)(31k-4hC).
$$
This integer is nonzero and $|N_*|<z^{30}$ by the window.
By (7) the content of $Z$ divides $F$, since $(X,ftk)=1$.
Thus at a prime outside $N_*$ with $Z(\zeta_j)=0$ on reduction,
the direction is exactly the perpendicular used in (10). In
particular $c,P,A,B,\Delta$ are units there. The discriminant of
(4) is $16b^2(a^2-4b)$, a unit. At each such prime the entire
squared prime power in $Z^2$ survives in the denominator of
$x(\mathcal P)$.

Write $Z(\zeta_j)=g(a'+b'j)$ with $g>0$ and $(a',b')=1$.
Then $g\mid Fm'N_1$ by (8) and the content bound. Since
$7\nmid Z(\zeta_j)$, this implies $g\le Fm^2$. For every prime
power there is at most one root class of $a'+b'j$. Keep in $D_*$
the part of $Z(\zeta_j)$ at primes greater than $J$ outside $N_*$,
taking absolute values. These parts are pairwise coprime by the root
class property. The mean of $\log(|Z|/D_*)$ is at most
$$
 \log(Fm^2)+4\log J+\frac{9\cdot2.01 L}{\log J}
       +\frac{60L}{J}+\frac{30L\cdot2.01L}{J\log J}
                         < L/100 .                             \tag{11}
$$
Indeed at each removed prime sum $1/p^a+1/J$ up to the bound
$p^a\le z^{2.01}$. For primes up to $J$ use
$\sum_{p\le J}(\log p)/p\le2\log J$ by the factorial and
$\pi(J)\le9J/\log J$. The latter follows by bounding
$\sum_{p\le x}\log p\le4x$ using the central binomial coefficient
on dyadic intervals and splitting at $\sqrt x$. For larger removed
primes use $\log|N_*|<30L$. The last inequality uses
$L>5500000$ and $L/2100\le\log J\le L/2000$.
At least half the indices then have loss below $L/50$, giving (2)
by (9). We select among these indices in what follows.

## The eight forms have no geometric square relation

View the entries of (1) as binary forms on the angular plane.
No nonempty product is a square over $\mathbb C$. The linear forms
$c,\mu,n,Z$ have distinct real zeros. In addition to (7), use
$$
  \mu\wedge u=\delta(C/h-k),\qquad
  \mu\wedge n=-6\delta S,\qquad
  Z\wedge n=-125\delta(d k+h C).
$$
None of these four rational directions is a zero of $B$, since
$n^2=dP+h^2B$ and $B=0$ would give $(n/\mu)^2=d$, impossible
modulo 13. None is a zero of $\Delta$ either. At $c=0$ use
$\Delta=f^4P^2$, at $Z=0$ use (10), and at $n=0$ use $B<0$ in
the expression for $\Delta$ above. At $\mu=0$ a zero would make
$x=f^2P/c^2$ a rational root of
$(2639+x)^2-4\cdot3264x$, whose discriminant is
$16\cdot3264\cdot625$, nonsquare. This removes all linear factors
from any putative square product.

The indefinite form $B$ has two distinct real zeros. The form
$\Delta$ changes sign between $c=0$ and $Z=0$. Moreover $B$ cannot
divide $\Delta$, for then $2639 c^2-f^2P$ would be proportional
to $B$ by vanishing at its two zeros. In the orthonormal axes
$(U,-W)/k,(W,U)/k$ the former form is diagonal, whereas
$\mu=((C-hk)x+Xy)/(kh)$ has both coefficients nonzero. Hence $B$,
$\Delta$ and $B\Delta$ each have an odd-order real zero. Finally
$P,A$ are nonproportional positive definite quadratics, with
disjoint pairs of simple complex zeros. This proves the claim.

The substitution (8) is an invertible projective change of coordinates
followed by dehomogenization. The only zero that can be lost is $v$.
Every nonsquare product of even degree has at least two odd-order
zeros. An odd-degree product contains a linear factor, contributing
a simple zero which is different from $v$ by construction. Thus
every nonempty product is still nonsquare over $\mathbb C(j)$.

## An elementary uniform sieve for a fixed square class

Let $F_0(j)$ be any nonempty product of entries of (1) on (8).
For every fixed rational square class the number of indices
$1\le j\le J$ in that class satisfies
$$
                       \#\{j\}\le 5 J^{4/5}.                  \tag{12}
$$
Here are the details including the size dependence. The degree is at
most 14 and the coefficient sum is below $z^{40}$. Indeed the
constant and linear parts of (8) have lengths at most $K T_2$,
and each linear input $p,q,c,\mu,n,Z$ has coefficient sum at most
$10^6 z^{2.001}$. Apply the displayed formulas for the other four
entries. The squarefree product $H_0$ of the distinct primitive
irreducible factors of $F_0$ has coefficient sum below $z^{700}$
since its leading coefficient is bounded by $z^{40}$ and the roots by
$1+z^{40}$ by the Cauchy bound. Exclude prime divisors of the
leading coefficient of $F_0$ and of
$\operatorname{Res}(H_0,H_0')$. Their product is below $z^{21000}$
by the determinant of size at most 27. At every remaining prime
the odd-multiplicity factors form a nonconstant squarefree polynomial
of degree at most 14 on reduction.

We give an elementary residue estimate to keep (12) self-contained.
For $p>10^6$ and a nonconstant squarefree polynomial $g$ modulo $p$
of degree at most 14, at most $.60p$ residues have $g(x)$ a nonzero
square. Allow a constant multiplier in $g$. Put
$e=(p-1)/2$, $I=50000$, $U=100$, $R=180$. Seek a polynomial
$$
            H(X)=\sum_{0\le i<I,\ 0\le u<U}
                   (a_{iu}+b_{iu} g(X)^e)X^{i+pu}.
$$
For $0\le r<R$ form $g^r H^{(r)}$, keeping $X^{pu}$ constant
under differentiation. Factor $g^e$ out of the second group,
then formally replace $g^e$ by $1$ and $X^{pu}$ by $X^u$.
This gives polynomials of degree below $I+U+14R$.
Indeed repeated differentiation of $g^e X^i$ followed by this
clearing increases the degree after removing $g^e$ by at most
$14$ per step. Require all these polynomials to vanish identically.
There is a nonzero coefficient vector since
$R(I+U+14R)<2IU$.

Such an $H$ is nonzero. In each group after removing its factor
$1$ or $g^e$, all exponents are distinct, and the order at a
simple root of $g$ is congruent modulo $p$ to some $i<I$. This
last fact follows by translating the indeterminate to that root,
using the Frobenius binomial formula. The two sets of possible
residues after restoring $g^e$ are disjoint. Now every residue
where $g(x)$ is a nonzero square is a zero of $H$ of order at least
$R$, since $R<p$. Our bound follows from
$$
       \deg H/R\le (I+(U-1)p+14e)/R<.60p .
$$
For the target square class use a squarefree integer representative.
If $p$ divides it, only zeros of $F_0$ are possible. Otherwise apply
the estimate to the odd-multiplicity part with the appropriate
scalar. Including zeros of the other factors, at most $.61p$
residue classes are possible.

Put $Y=J^{4/5}$. For the unexcluded primes in $(10^6 L,Y]$ we have
$$
      \sum_p\frac{\log p}{p}
      \ge \log Y-6-2\log(10^6 L)-21000/10^6
      \ge .77\log J .
$$
For the full sum use $\log(\lfloor Y\rfloor!)$ and
$\sum_{n\ge2}\log n/(n(n-1))<4$, by comparison with an integral.
The discarded initial sum is bounded by the factorial upper
estimate as in (11). The last inequality uses $L>5500000$ and
$\log J\ge L/2100$. If there are $m_0>0$ indices in question,
the number of unordered pairs agreeing modulo such a prime is at
least $(m_0^2/(.61p)-m_0)/2$ by Cauchy. Multiply the nonzero
differences over all pairs and take logarithms. This gives
$$
   m_0\left(\sum_p\frac{\log p}{.61p}-\log J\right)
       \le\sum_p\log p\le Y\log Y ,
$$
proving (12).

## Selecting the simultaneous family

Begin with the indices surviving (11). When choosing a new direction
forbid any nonempty product of its eight entries from having the
class of a product of earlier entries times a product of
$z,k,X,S,d,C/h-k$ times a nonzero signed squarefree integer of
absolute value at most $z^{1/100000}$. This also removes repeats.
In the larger family use only products involving at most two earlier
directions. The most recently selected member of a putative relation
shows that these tests suffice.

By (12) the total number of forbidden indices at any step is at most
$$
    5 J^{4/5} 2^{36} z^{1/100000}
       \max\left(2^{8 L/100000},z^{2/30000}\right)<J/2.
$$
The first case counts subsets of all the previous entries.
The second counts up to two previous indices and their subsets.
For the strict inequality use $\log 2<.7$, $\log J\ge L/2100$
and $L>5500000$. Thus a full choice always exists. This proves
the theorem.

## Two directions at a constant multiple of the second minimum

There is a version at length $3\cdot10^7 T_2$, without the growing
factor $K$. One can force **two** primitive directions whose mutual
determinant is nonzero and at most $2\cdot10^{13}$ times the lattice
determinant in absolute value. Both have the two irreducible marked
fibres, the dihedral splitting group and irreducibility at 43.
Both have the two infinite-order points in (5), with the same
nondivisibility and separation up to isogeny and twist as above.
Both satisfy (6) with $K$ replaced by $3\cdot10^7$. They satisfy
(2) with coprime $D_*$, here **without** the assertion of good
reduction or the lower cutoff on their primes.

At 11 add $(B/11)=-1$ and $\mu\ne0$ to the previous test.
The minimum number of permitted directions is now one, over the
14 possible $(z,k)$ residue pairs. At 47 prescribe
$$
             (AB/47)=(\Delta/47)=\epsilon_0
$$
with opposite signs for the two directions. Over the 1104 possible
$(z,k)$ pairs the minimum number of choices is two for $+1$ and
four for $-1$. To reproduce the two small tables, take $z$ in the
group generated by 10, $k$ nonzero and both roots $X$ of the conic
whenever they exist. Both primes are inert in the Gaussian integers
and $g$ is primitive, so $k$ is a unit. In the rotated axes used
above run through $(x,1)$, using $P=x^2+1$,
$c=5k/(6t)$ and $\mu=((C-hk)x+X)/(kh)$. This is the loop
in the [checker](../checks/ray24/angle_agent_joint.py).
The signs at 11 and 43 make $A,B$ independent and $\Delta$
nonsquare. The two pairs $\{AB,\Delta\}$ cannot intersect because
of the test at 47. This proves the group assertions once the
directions are chosen.

Set $m_0=4730\cdot47$. Replace $e_2$ by
$e_2'=e_2\pm\lceil T_2/|e_1|\rceil e_1$, choosing addition of
absolute values under $Z$. Then $|e_2'|\le3T_2$ and
$|Z(e_2')|\ge50 z T_2$. For each sign at 47 choose the residues
at 2 and 5 as before and the indicated projective directions at
11, 43 and 47. In the basis $e_1,e_2'$ let $b_1$ be the product of
the primes at which the second coordinate must vanish. As in (8)
use CRT to choose $|a_1|\le m_0/2$ with
$a_1 e_1+b_1 e_2'$ meeting the conditions, first coordinate
$1$ at the primes of $b_1$. In each progression take
$$
      w_j=(a_1\pm m_0 j)e_1+b_1 e_2',\qquad 1\le j\le128 ,
$$
with the sign chosen to increase $|Z|$. All are primitive,
$|w_j|\le132m_0 T_2$ and $|Z(w_j)|\ge 2|b_1Z(e_2')|/3$.
The two progressions have distinct directions modulo 47, and the
absolute determinant in basis coordinates is at most $264m_0^2$
for any pair across them.

Write $g_j=\gcd(Z(w_j),k)$. The content of each progression of
$Z$-values divides $125\delta m_0^2$, coprime to $k$ by Gaussian
primitivity at the inert primes and $(k,930)=1$. For every $p\mid k$
and $1\le a\le v_p(k)$ at most $1+\lfloor127/p^a\rfloor$ indices
have $p^a\mid Z(w_j)$. Consequently
$$
                   \prod_{j=1}^{128}g_j\mid k\cdot127!.
$$
Choose one index from each progression with $g_j\le128 k^{1/128}$.

For any primitive direction $w$, the gcd of $Z(w)$ with a form
evaluated at $w$ divides the value of that form on the perpendicular
to $Z$. Indeed extend $w$ to an integral basis. In this basis the
perpendicular is a multiple of $w$ modulo $Z(w)$.
Hence at the chosen indices, using (7), (10) and the exact orders
$0,3$ of $Z$ at 2 and 5,
$$
 \gcd(Z,c)\le 125 F f g_j,\qquad
 \gcd(Z,B)\le (125\cdot375\cdot3\cdot31)^2,\qquad
 \gcd(Z,775c^2 B)\le10^{32}g_j^2 .
$$
Here $F=125\delta$ as in (10). The square of
$|Z|/\gcd(Z,775c^2 B)$ divides the reduced denominator by (5).
The common divisor of the two $Z$-values is at most
$375\cdot264m_0^2<10^{16}$ by their determinant and the content
of $Z$. Remove the common gcd of the two denominator factors from
both. They remain above $z^{49/50}T_2$ since
$k<6z$ and $z^{1/50-2/128}>10^{60}$. This proves the constant
multiple assertion.

The [exact checks](../checks/ray24/angle_agent_joint.py) cover the
two points, the identities of binary forms, the margins in the sieve
and the integral conic example outside the real window.

The argument uses the arithmetic of one simultaneous pair throughout.
Positive rank of the twist alone is automatic from the indicated
square classes. The untwisted points use both squares of (3).
Excluding the common $t=z/2$ for the untwisted points with (2) and
(6) remains open.
