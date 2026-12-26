# At most seven split angular directions

Suppose there is a solution at $z=10^E$, $E\ge2418706$. Use the
[Gaussian coordinates](a2-ray24-angular-thue.md) and write
$$
    \mathcal L=\{p+iq\in\mathbb Z[i]: 6h\mid Wp+Uq\},
    \qquad K=z^{1/2000},\qquad h=25z/2.
$$
Count a direction just once, regardless of sign and integer multiples.

**Theorem.** Among all directions of $\mathcal L$ represented at
length $T\le K\sqrt z$, at most **seven** give reducible angular
quartics over $\mathbb Q$. At most five of them can have both
$$
              \sqrt A\ge T/K^2,\qquad |Z|\ge zT/K^2.           \tag{1}
$$
Here $A,Z$ are the quantities in (2) and (5) of the angular quartic
calculation. Both inequalities concern directions. The theorem
also applies simultaneously to the entire [fourth-precision
lattice](a2-ray24-fourth-root.md#gaussian-image) in the ball
$V\le4Kz^{5/2}$, where $Z=375b$ in root coordinates $(r,b)$.

More generally, among all these directions, at most **five** admit
a rational root of height at most $10^{23}K^{16}$ in the equation
$$
             A w^2-Dw+f^2c^2=0,\qquad f=496.                 \tag{2}
$$
The height of a rational number is the larger absolute entry of its
coprime numerator and denominator. This assertion does not require (1).
The proof uses the interpolation of six distinct directions. No
distribution assumption on reduced bases or on decimal residues is needed.
A separate [discriminant calculation](#a-square-parameter-without-a-radius-cutoff)
works even for directions of arbitrary length. Finally a
[forced dihedral quartic](#forcing-irreducible-quartics-even-for-very-unequal-minima)
gives an equivalent test on a smooth intersection of quadrics with
one orbit on each of its two marked fibres. This also works when
the ball contains just one direction.

## The two exceptional strips

Write $\sigma=M+iN$, $g^2=U+iW$, $|g|^2=k$, $t=z/2$. For $\zeta=p+iq$
in the lattice put
$$
 \begin{gathered}
 P=T^2=p^2+q^2,\qquad h\mu+in=\sigma\bar\zeta,
      \qquad R+iI=\zeta g^2,\\
 c=125I/(6h),\quad A=3264P-625\mu^2,\quad D=2639c^2+f^2P,
       \qquad Z=125(R+\mu k)/6 .
 \end{gathered}
$$
By the [angular identities](a2-ray24-angular-thue.md) all the displayed
values except possibly $T$ are integers and
$$
 n^2=A t^2-31P,\qquad Z^2=D t^2+2fc t n-31c^2,\qquad
 |c|<9.2T,\quad D<715^2T^2 .
$$
For the fourth-precision image one has $R+\mu k=18b$.
Indeed multiply (8) of the
[image formula](a2-ray24-fourth-root.md#gaussian-image) by $g^2$.
The real part is $(-kXr+(C(C-hk)-dk^2)b)/H$ in that notation.
Adding $k\mu$ leaves $C^2 b/H=18b$.

The covolume of $\mathcal L$ is $6h=75z$ by $\gcd(U,W)=1$.
Two distinct directions in the ball therefore have absolute sine
at least $75/K^2$. The linear form $n$ has norm $|\sigma|>28z$.
The linear form $Z$ has norm at least
$(125/6)k(|\sigma|/h-1)>100z$. Failure of the first inequality in
(1) implies $|n|<tT/K^2$. For each failure separately, the unit
direction has projection of modulus below $1/K^2$ on a fixed unit
normal. The determinant of any two such unit vectors is below
$2/K^2$, so each strip contains at most one direction.

The case $I=0$ requires $T\ge k$ by Gaussian primitivity and is
outside the ball. Also $A>0$ is never a square. In a putative
identity $a^2+625\mu^2=3264P$ the left side has even 3-adic
order and the right side odd order, since $3\parallel3264$ and
both sums of squares have even order. In particular $\mu^2\ne P$
as well, by the nonsquareness of $2639t^2-31$ modulo 13 applied
to $n^2$.

## A small rational root from each split direction

If the angular quartic splits, its
[square criterion](a2-ray24-angular-thue.md#which-quartics-split)
gives nonzero rational $r,s$ with $rs=fc$ and $r^2+A s^2=D$.
Write $s=a/b$ in lowest terms with $b>0$ (here $b$ is a denominator).
The number $r+s\sqrt A$ is integral. Its trace and norm give
$2r,4As^2\in\mathbb Z$, so $b^2\mid4A$ and $b\mid2r$ by $rs=fc$.
We have
$$
  (Z-rt-sn)(Z+rt+sn)=31(s^2 P-c^2)\ne0 .
$$
Indeed vanishing forces $r^2=f^2 P$ and $A=2639P$.
One factor has modulus at least $|Z|$ and both have modulus at
least $1/(2b)$. Thus
$$
 |Z|\le 62 b(s^2P+c^2),\qquad
             |Z|\sqrt A<10^8 T^4.                            \tag{3}
$$
The second inequality uses $c^2<85P$, $b\le2\sqrt A$, $As^2\le D$ and
$A\le3264T^2$. In (1) we also have $|Z|<10^8 bK^4 T^2$, so
$T/b\le10^8 K^8$. Now $w=r^2/A$ satisfies (2), and the integer
pair $((2r/b)^2,4A/b^2)$ proves the height bound in the theorem.

For clarity, this gives a finite description of the possible split
data in these strips' complement. Write $B=A/b^2$, $v=r/(fb)$,
$L=(B-2639v^2)/f^2$. Then
$$
   c=va,\quad P=L a^2+v^2 b^2,\quad
 625\mu^2=3264 L a^2+(3264v^2-B)b^2,
$$
$$
 (2b Z-2f v b^2t-2a n)(2b Z+2f v b^2t+2a n)=124L a^4 .
$$
For a fixed radius multiplier and fixed positive lower bounds in
(1), the same estimates bound $4B,2fv$ and the smaller absolute
integer factor independently of the exponent. For the last assertion
use $|Z|\ge zT/K^2$ and $2b\cdot31(s^2P+c^2)/|Z|$
as an upper bound. The multiplier $K=z^{1/2000}$ is allowed to grow
in the theorem itself.

## Interpolating six directions

Suppose six directions admit the roots in the more general assertion.
Use the first two representatives as a real basis of the angular
plane. All six directions have integral projective coordinates
$\theta_i=(x_i,y_i)$ with $|\theta_i|_\infty\le K^2$. Indeed use
the two cross determinants with the basis divided by $75z$.
Here and below forms such as $A_\theta$ are evaluated on the vector
whose coordinates in this basis are $\theta$. In particular
$c_\theta=C_1 x+C_2 y$ for integers $C_1,C_2$.

The primitive direction of $C=(C_1,C_2)$ has maximum coordinate
greater than $2\sqrt z/K$. In fact its primitive perpendicular
gives a nonzero angular vector with $I=0$, of length at least
$k>5z$. Consequently any nonzero integral homogeneous binary
polynomial vanishing at $C$ has maximum coefficient greater than
$2\sqrt z/K$, by the rational root test after removing coordinate
factors. Both $C_i$ are nonzero.

First we check irreducibility of the equation
$$
       G(\theta,w)=A_\theta w^2-D_\theta w+f^2 c_\theta^2.
$$
Its coefficients are linearly independent binary quadratics.
Indeed in the original Euclidean plane the normals of $c,\mu$
are proportional to $(W,U)$ and $(M,N)$. Their determinant and
dot product are nonzero by $C_{\rm ray}-hk\ne0$ and $X\ne0$,
where $C_{\rm ray}=744z^2/5$. Thus $P,\mu^2,c^2$ are independent,
as seen by putting one normal on a coordinate axis. Also $A$ is
positive definite by $A t^2=n^2+31P$. If the discriminant were
a square in $\mathbb Q(x,y)$, unique factorization would give
$$
                (D-J)(D+J)=4f^2 A c^2
$$
with $J$ a rational binary quadratic. The two factors would have
to be scalar multiples of $A,c^2$ in some order. This contradicts
independence. The polynomial is primitive, so it is irreducible,
also after bihomogenizing in $w$.

For the six marked pairs $(\theta_i,w_i)$ the six evaluation rows
on forms of bidegree $(2,2)$ are independent. Here is an elementary
separation argument. Under the embedding
$(x:y),(u:v)\mapsto(xu:xv:yu:yv)$ no three marks are collinear.
A line through three lies on the determinant quadric by degree,
hence has one fixed projection. The first projections are distinct
and any one second projection occurs at most twice by irreducibility.
Any plane contains at most four marks. Its equation has bidegree
$(1,1)$ and the resultant with $G$ in the second variable is
nonzero of degree four in the first. For any target, take two
of the other five. The plane through them and the target misses
at least two of the remaining three. Take one missed mark to
complete the pair to a triple whose plane avoids the target.
Another plane through the remaining pair avoids the target too.
The product of the two plane equations separates the target.

Write $w_i=u_i/v_i$ in lowest terms. The six equations are linear
in the nine coefficients of the binary quadratics $A,D,c^2$.
Each row uses the three multipliers $u_i^2,-u_i v_i,f^2 v_i^2$
times $(x_i^2,x_i y_i,y_i^2)$ and has height at most
$M_0=10^{52}K^{36}$. Every six-rowed minor has modulus at most
$B_0=720M_0^6$. The first six columns must be independent.
Indeed, if the first block has rank $r<6$,
take $r$ independent columns of it and a last-block column
outside their span. Choose $r+1$ rows witnessing independence.
The signed $r$-rowed cofactors of the first $r$ columns give a
combination of these rows with first block zero and last block
nonzero, bounded by $B_0$ by expansion. This contradicts the
primitive direction bound for $C$, allowing a factor two for
the middle coefficient of $c^2$.

Thus Cramer's rule expresses $A,D$ as linear functions of the
three coefficients of $c^2$, with common denominator and
numerators bounded by $B_0$. Replace $C$ by a free variable
$Y=(Y_1,Y_2)$ in these functions and write
$$
  L_\theta(Y)=(xY_1+yY_2)^2,\qquad
  H_\theta(Y)=\frac{3264(D_\theta(Y)-2639L_\theta(Y))
                              - f^2 A_\theta(Y)}{625 f^2}.
$$
All six interpolation identities now hold identically in $Y$.
At $Y=C$ the last form is $\mu_\theta^2$. The discriminant of
$H$ in $\theta$ vanishes identically in $Y$. Indeed after clearing
the common denominator its three coefficient forms have coefficients
at most $10^{10}B_0$. The discriminant has coefficients bounded by
$10^{24}B_0^2<2\sqrt z/K$, so vanishing at $C$ suffices. The last
inequality follows from $10^{654}K^{433}<\sqrt z$ throughout the
stated range.

## Why the interpolation cannot preserve a square

By unique factorization of the three coefficients of a binary
quadratic with zero discriminant, $H$ is of one of the types
$$
 (\theta^t T Y)^2 d,\qquad \ell(\theta)^2 F(Y).
$$
Here $T$ is a rational matrix, $d$ a nonzero rational scalar,
$\ell$ a linear form and $F$ a binary quadratic. Indeed divide out
the common factor in $Y$, and the two outer coefficients left are
coprime with square product up to a constant. The zero outer
coefficient case is immediate. A rank-one $F$ belongs to the first
type, so in the second take $F$ of rank two. In the first type $T$
is nonscalar by independence of $\mu,c$ at $C$.

Put $w_0=f^2/3264$. Each mark gives the identity
$$
 w_i(w_i-w_0)A_{\theta_i}(Y)
 -625w_0 w_i H_{\theta_i}(Y)
 +(f^2-2639 w_i)L_{\theta_i}(Y)=0.                            \tag{4}
$$
No $w_i$ is zero since $c_{\theta_i}\ne0$. Nor can $w_i=w_0$,
since (4) at $C$ would give $f^2\mu_{\theta_i}^2=3264c_{\theta_i}^2$.

Consider the wedge $H_\theta\wedge L_\theta$ in the three
coefficients in $Y$, as a triple of binary quartics in $\theta$.
Its gcd has degree $e=2$ except when $T$ has rank one, where
$e=3$. For the first type the entries, up to fixed nonzero
multipliers, are $\det(T^t\theta,\theta)$ times the coefficients
of the product of the two linear forms. For invertible $T$ the
product has no projective zero as a coefficient vector. For rank
one the product contributes one more linear factor. For the second
type the gcd is $\ell^2$ since a rank-two form is never proportional
to a square.

The determinant of $A_\theta,H_\theta,L_\theta$ in the $Y$-coefficients
has degree six in $\theta$. After removing the above gcd its
quotient vanishes at all six marks, by (4) and $w_i(w_i-w_0)\ne0$.
Indeed the divided wedge still annihilates $H,L$ identically.
Thus this determinant vanishes identically and we can write
$$
          A_\theta=\alpha(\theta) H_\theta+
                           \beta(\theta) L_\theta             \tag{5}
$$
over the rational function field. Take a least common homogeneous
denominator $d$ for $\alpha,\beta$, with numerators $a,b$ of the
same degree. By taking wedges, every pole order is bounded by the
corresponding order in the gcd. If a mark lies on its zero set, both
numerator wedges vanish there by (4), so the bound on that pole
drops by at least one. With $m$ such marks we obtain
$\deg d\le e-m$.

When $e=2$, at the other $6-m$ marks the triple $(d:a:b)$ is
proportional to
$$
        (w(w-w_0):625w_0w:2639w-f^2).                        \tag{6}
$$
This parametrizes a nonsingular conic, being an invertible linear
change of the quadratic Veronese parametrization. Its equation
on the triple has degree at most $2(2-m)<6-m$, and therefore
vanishes identically. Inverting that parametrization gives a
rational function $w(\theta)$, finite and nonzero generically
since it is so on the unexceptional marks. Equation (5) evaluated
at $Y=C$ now factors $G$ over $\mathbb Q(x,y)$, a contradiction.

### The remaining rank-one map

For $e=3$ a further identity uses both Gaussian coordinates.
Write $P_\theta(Y)=(A_\theta(Y)+625H_\theta(Y))/3264$ and put
$J(Y_1,Y_2)=(-Y_2,Y_1)$. With determinants of symmetric matrices
of binary forms in $\theta$, the identity is
$$
  \left(P_{JY}(Y)+H_{JY}(Y)-(496/25)^2\det P(Y)\right)^2
                      =4P_{JY}(Y)H_{JY}(Y).                  \tag{7}
$$
First take $Y=C$ and let $B$ be the matrix whose two columns
are the chosen angular vectors in Euclidean coordinates.
Then $BJC=(125\det B/(6h))(-U,W)^t$ by $BJB^t=(\det B)J$.
For $v=125\det B/(6h)$ this gives
$$
    P_{JC}(C)=v^2 k^2,\qquad
    \mu_{JC}=-v(C_{\rm ray}/h-k),\qquad
    v C_{\rm ray}/h=(496/25)\det B .
$$
This proves (7) at $C$. To extend it identically, clear the common
denominator of $P,H$ in $Y$ by a positive integer $d_0\le10^{14}B_0$
so that their coefficients after clearing have the same bound.
Put $R_0=10^{14}B_0$. The coefficient sums of the cleared
$P_{JY},H_{JY}$ are at most $9R_0$, and that of the determinant
of the cleared $P$ is at most $12R_0^2$. Multiplication of the
difference in (7) by $(4\cdot625d_0^2)^2$ gives an integral
binary octic of coefficient sum below
$10^{16}R_0^4<2\sqrt z/K$, since $10^{1332}K^{865}<\sqrt z$.
The primitive direction bound proves (7).

Choose dual rational coordinates on $Y$ and $\theta$ preserving
their pairing so $H=\ell(\theta)^2 Y_1^2$ up to a scalar.
Equation (7) is unchanged under this change: both $P_{JY},H_{JY}$
and the determinant acquire the same square of a determinant.
In (5), comparing the coefficients of $Y_1Y_2,Y_2^2$ shows that
$\beta=B_1(x,y)/y$ for a linear form $B_1$, since their common
denominator divides $\gcd(2xy,y^2)$. At $Y=(0,1)$ therefore
$3264P_\theta(Y)=yB_1(x,y)$, and $P_{JY}(Y)=H_{JY}(Y)=0$.
Equation (7) gives $\det P(Y)=0$, forcing $y\mid B_1$.
Thus $\beta$ is constant. The only possible denominator in
$\alpha$ divides $\ell^2$, by the coefficient of $Y_1^2$.
At any marked zero of $\ell$ the numerator also vanishes by (4)
unless $Y_1^2,L_\theta$ are proportional there.

For precision, there are at most two exceptional directions in
this case, from $y\ell=0$. With at most one marked exceptional
direction, (6) holds at least five times, more than twice the
bound two on the denominator degree. With two marked exceptional
directions they are distinct, so the marked zero of $\ell$
does cancel one order and (6) holds at least four times with
denominator degree at most one. Either way we obtain the same
contradiction. This proves the assertion on rational roots and,
by (1)–(3), the theorem.

## A square parameter without a radius cutoff

The following restriction applies to **all** rational directions of the
angular plane. Let $w=(a/b)^2$ be a nonzero rational square, with
$\gcd(a,b)=1$, $b>0$ and $H=\max(|a|,b)$. If (2) holds on one such
direction, then
$$
 \left|5b\big((2639a^2-f^2b^2)k+14880a^2t\big)\right|
                                  <3\cdot10^8 H^6 .             \tag{8}
$$
Consequently there is at most **one value** of $w$ of this kind
with $H\le z^{1/9}$, covering at most two directions.

To prove this, make a rational rotation in the $(p,q)$ plane using
the unit vector $(U,-W)/k$ as the first axis and $(W,U)/k$ as
the second. In the new coordinates $x,y$,
$$
   c=5ky/(6t),\quad
   \mu=((C_{\rm ray}-hk)x+Xy)/(kh),\qquad P=x^2+y^2 .
$$
The binary discriminant of $G$ in those coordinates is
$$
  \frac{w}{9t^2}\left(
    25\big((2639 k+14880t)w-f^2 k\big)^2+
                   1116 w^2(f^2-3264w)\right).                \tag{9}
$$
This follows by expanding and using
$X^2=(3264t^2-31)k^2-(C_{\rm ray}-hk)^2$.
A rational zero requires this discriminant to be a rational square.
Since $w$ is a square, the expression inside the parentheses
multiplied by $b^6$ is an integer square. Call its root $Y$, and
let $L$ denote the signed quantity on the left of (8). Then
$$
             (Y-L)(Y+L)=1116 a^4(f^2 b^2-3264a^2)\ne0.
$$
Both factors are integers, and at least one has modulus at least
$|L|$. This proves (8). For two distinct parameters of heights
$H_i\le H_*$, put $q_i=2639a_i^2-f^2b_i^2$. Eliminate $k$.
The absolute cross determinant $|q_1a_2^2-q_2a_1^2|$ is at least
$f^2$ and $|q_i|\le(2639+f^2)H_*^2$. Thus
$$
              14880 f^2 t \le 2(2639+f^2)\,6\cdot10^7 H_*^8.
$$
This fails for $H_*\le z^{1/9}$. Each fixed $w$ leaves a nonzero
binary quadratic by the independence used above. In the split
case the two roots of (2) are $r^2/A$ and $s^2$, so (8) applies
even to the root not used in the interpolation argument.

## The size of a nonsplit equation

There is no hidden large content in (2) on a primitive lattice
vector. Here primitivity is in $\mathcal L$. With
$u=I/(6h)$, choose a lattice vector $\zeta_0$ at $u=1$, using
$\gcd(U,W)=1$. Then $\zeta=j\bar g^2+u\zeta_0$ with
$\gcd(j,u)=1$. In particular
$$
     P\equiv j^2 k^2\pmod u,\qquad
     \mu\equiv j(1488z/125-k)\pmod u .
$$
Since $\gcd(k,1488z/125)=1$, these imply
$\gcd(P,\mu^2,u^2)=1$. This uses also $3\nmid k$.
If $d$ divides the three coefficients $A,D,f^2c^2$, then
$d\mid f^4 P$, $d\mid625 f^4\mu^2$ and $d\mid125^2 f^2 u^2$.
Thus $d\le 125^2 f^4$. The largest coefficient of the primitive
equation is at least $P/(125^2 f^2)$, by $D\ge f^2P$.

For example, if two independent directions occur in the ball then
every nonzero lattice point has length at least $75\sqrt z/K$,
by taking its determinant with one of them. An irrational root of
(2) therefore has a primitive minimal polynomial with largest
coefficient at least $75^2 z/(125^2 f^2 K^2)$. A rational root
is subject instead to the interpolation restriction above.
Irreducibility of (2) is sufficient for irreducibility of the
angular quartic, but is not needed for it.

## Forcing irreducible quartics even for very unequal minima

There is also a result in the opposite direction, with no hypothesis
on the second minimum. Take **any integral basis** $e_1,e_2$ of the
angular lattice or of the fourth-precision image. Among the vectors
$$
                    e_2+j e_1,\qquad -5\le j\le5
$$
at least one gives a quartic with Galois group the dihedral group
of order eight. Among $-104\le j\le104$ one can additionally
require that this same quartic be irreducible modulo 19.
Both assertions apply to every translate of the respective interval.
After allowing the two basis vectors to be interchanged, $|j|\le236$
suffices to force the dihedral group together with $P$ nonsquare
and irreducibility modulo 43.
In particular a proof excluding just the latter collection of
integer points on irreducible quartics would suffice. In a reduced
basis the three length bounds are respectively $6,105,237$ times
the second minimum.

To see this, put $\Delta=D^2-4f^2c^2 A$. At each of $p=11,19,43$ the
basis determinant is a unit, since its absolute value is $75z$ or
$225z$. The rotation in the proof of (9) is invertible since $p$
is inert in $\mathbb Z[i]$ and $(a,b)=1$ for $g=a+ib$. Use
directions $(x,1)$ in the rotated plane. In particular $c$ is
nonzero. The table gives counts of pairs $(z,k)$ checked modulo $p$
and the minimum number of directions over these pairs. The tests
on a direction include $P\ne0$, $\mu^2\ne P$, and the two indicated
Legendre symbols. At 43 require also $\mu\ne0$ and $(P/43)=-1$.

| $p$ | Pairs | $(A/p)$ | $(\Delta/p)$ | Minimum |
|---:|---:|---:|---:|---:|
| 11 | 14 | $+1$ | $-1$ | 2 |
| 19 | 162 | $-1$ | $-1$ | 2 |
| 43 | 462 | $-1$ | $-1$ | 1 |

The exact loop uses all $z$ in the group generated by 10, all
nonzero $k$, and every root of
$X^2=(3264t^2-31)k^2-(C_{\rm ray}-hk)^2$. Both signs give
the same counts by replacing $x$ with $-x$. These are tests on
projective directions, as scaling preserves the two symbols and
the nonvanishings. The pencil $e_2+j e_1$ misses at most one
direction modulo each prime. Choose one permitted residue at 11,
and for the second assertion combine it with one at 19 by CRT.
For the last assertion, ensure the good direction at 43 is not
$e_1$ by interchanging the two basis vectors if necessary. One
good choice at 11 still remains. Use the centred representative
modulo $11\cdot43=473$.

For the algebraic conclusion, put $F=\mathbb Q(\sqrt A)$ and
$B_\pm=D\pm 2fc\sqrt A$. Modulo 11 the first row shows that
$\Delta$ is nonsquare in $F$ since neither $\Delta$ nor
$\Delta/A$ is a rational square. Neither $B_+$ nor $B_-$ can
be square in $F$ since their norm is $\Delta$. Their square
classes are therefore independent. The quadratic factors in
the [angular splitting test](a2-ray24-angular-thue.md#which-quartics-split)
show that the splitting field is exactly
$F(\sqrt{B_+},\sqrt{B_-})$. Indeed every root recovers the
chosen sign of $\sqrt A$ by $J/I$ and the two discriminants are
the indicated $B_\pm$ times nonzero squares. Thus its order is
eight, and its faithful action preserves a partition of the four
roots into two pairs. The group of all permutations preserving this
partition is dihedral of order eight.

At 19 or 43, the same two factors are conjugate over the quadratic
extension of the residue field. Their discriminants are nonsquares
there because their square classes have nonsquare norm $\Delta$.
The argument recovering $\sqrt A$ by $J/I$ remains valid by the
nonvanishings in the table, so each projective root has degree
four. This proves both irreducibility assertions.

## A single marked genus-one curve required by every solution

Use the last choice, at 11 and 43. The parameters in the resulting
curve are just $P,c,\mu$, with $P>0$ and $c\mu(P-\mu^2)\ne0$.
They can be found without constructing the Gaussian coordinates.
Take a Gauss-reduced basis of the fourth-precision lattice and
compute the [two centred lifts](a2-ray24-fourth-sieve.md).
For each ordering of the basis and $|j|\le236$ take the same
combination $e_2+je_1$ of the rows and of the lifts. Do not centre
this new lift again. Compute $P,Q$ as in the
[one-vector formulas](a2-ray24-fourth-root.md#the-branch-and-the-shortest-vector),
put $c=125u$ and take $\mu$ to be either integer square root of
$P-18Q$. Keep **the first** triple with $P,A>0$ satisfying all the
nonvanishing and Legendre conditions above at 11 and 43. If none exists, a solution
is impossible. In fact at a solution the linearity of the lifts makes
every such choice the image of its indicated root vector, up to
the immaterial sign choice on $\mu$. Thus the first retained triple
works. There are at most 946 trials, independent of the exponent.

For the retained triple use homogeneous coordinates $(n,Z,t,v)$,
now treating $t$ as a variable, and the curve
$$
   n^2=A t^2-31P v^2,\qquad
   Z^2=D t^2+2fc t n-31c^2 v^2 .                             \tag{10}
$$
It is smooth of genus one. The projection forgetting $Z$ is a
double cover of the smooth first conic with four distinct simple
branch points. Indeed at $Z=0$ neither $t$ nor $v$ can vanish,
using $\Delta\ne0$. Set $v=1$ and solve the second equation for
$n$. The resulting equation is
$$
 \Delta t^4-62 c^2(D-2f^2P)t^2+31^2 c^4=0 .
$$
The discriminant in $t^2$ is
$62^2 c^4\cdot4 f^2 c^2(A-2639P)\ne0$. Thus there are four
distinct roots and simple branch points. This proves geometric
integrality and smoothness, and the double-cover genus formula
gives genus one.

* At $t=0$ the signs of $n=\pm\sqrt{-31P}$ and
  $Z=\pm c\sqrt{-31}$ in the chart $v=1$ give one orbit of four
  under the biquadratic field $\mathbb Q(\sqrt{-31},\sqrt P)$,
  since $P$ is positive and nonsquare.
* At $v=0$ set $t=1$. The two choices $n=\pm\sqrt A$ and the
  corresponding square roots of $B_\pm$ give one orbit of four
  with dihedral splitting field, by the two tests above. They
  form one orbit also under Frobenius at 43 by the finite-field
  argument.

These statements concern the actual marked fibres on the smooth
curve. In particular passage to the normalization of a plane model
cannot split either orbit.

### A quartic in the original integer $k$

In the chart $v=1$ put
$$
   L=\frac{125}6(P-\mu^2)k-fPt,\quad
   B=L^2+(c^2 A-\mu^2D)t^2-31c^2(P-\mu^2).
$$
For an original solution the identities for $J$ and $Z$ in the
[angular calculation](a2-ray24-angular-thue.md#the-equation) give
$L=c n-\mu Z$. It follows that
$$
    \boxed{B^2=4c^2(L+f\mu^2 t)^2(A t^2-31P).}                \tag{11}
$$
This quartic is an alternative plane equation for (10). Wherever
$L+f\mu^2 t\ne0$, its inverse is
$$
      n=B/(2c(L+f\mu^2 t)),\qquad Z=(cn-L)/\mu .
$$
Indeed the first equation in (10) follows by (11) and the second
by the definition of $B$. The excluded line would require
$k=6ft/125$, above the original window at $t=z/2$.
On $t=0$ this projection still separates the four points since
$c\mu\ne0$ and $P$ is nonsquare. At infinity the same inverse
works after deleting the constant terms and putting $t=1$, since
$L=c n-\mu Z$ has degree four ($n$ has degree two and $Z$ degree
four).
This also proves that the leading binary form is irreducible
modulo 43. In particular (11) is irreducible over $\mathbb Q$.

For the exact test use $t=z/2$, take integer roots in the $k$
window and recover
$$
 R=6Z/125-\mu k,\qquad I=6ct/5,\qquad
                 X=(25t\mu I+nR)/P .
$$
This satisfies the original conic over the rationals. Indeed
$Pk+\mu R=(6/125)(fPt+cn)$ and (10) gives
$$
      P Z^2-(fPt+cn)^2=-625c^2 t^2(P-\mu^2).
$$
Subtracting $(Pk+\mu R)^2$ from $P(R+\mu k)^2$ then proves
$R^2+I^2=Pk^2$. The real part of
$(25t\mu+i n)(R+i I)$ is $P(C_{\rm ray}-hk)$, and the norm
gives the required conic. Allowing both signs of $\mu$ gives both
signs for $X$. It remains to test integrality, the original
windows and coprimalities, and the branch congruence. These checks
are sufficient by the original reduction, and necessary by the
construction. Thus a single solution would survive a curve with
**both fibres irreducible** on each branch where it occurs.

## Consequences and limits

In particular the ball cannot contain eight distinct split directions.
If the second Euclidean minimum of $\mathcal L$ is at most
$K\sqrt z/8$, choose independent vectors $u,v$ at most that long.
The $\lfloor K\sqrt z/|v|\rfloor$ vectors $u+jv$ starting at
$j=0$ are pairwise nonparallel and lie in the ball if $|u|\le|v|$.
At least all but seven give irreducible quartics. If the second
minimum exceeds $K\sqrt z/8$, Gauss reduction gives a first vector
with $T<700\sqrt z/K$ since the covolume is $75z$.
For a split first vector (3) then forces
$$
             |Z|\sqrt A < 4.9\cdot10^{13}zT^2/K^2 .
$$
In particular an argument based on producing many split quartics
at this scale cannot assume generic splitting. This leaves open
the first solution with irreducible quartics and the possibility
of a very short vector in an exceptional strip.

The [simultaneous descent](a2-ray24-angle-joint.md) treats many
directions at a time and the [section calculation](a2-ray24-angle-joint-sections.md)
allows the parameter to vary rationally with the direction.

The [exact checks](../checks/ray24/angle_agent_directions.py)
cover the scaling and interpolation identities, both types of
rank-one map, the local direction tables, the two curve models,
the size estimates and the integral conic witness outside the digit
window. For a separate check of irreducibility at infinity they
also test all 3,720 distinct normalized parameter tuples retained
at 43 directly for roots over $\mathbb F_{43^2}$.

~~~sh
python3 checks/ray24/angle_agent_directions.py
~~~
