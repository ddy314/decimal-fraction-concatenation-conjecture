# The eight mixed forms and the rotated Gaussian basis

There is a rational eight-dimensional space of bilinear forms
in the two quaternion lifts with a specific divisibility
property. A zero of **any sum** of these forms gives an exact
linear equation on the Gaussian vector, its rotation and the
decimal power. We identify the whole space, prove an effective
gap for three independent equations, and characterize the
possible two-equation case. No plane is assumed.

## Results

Use the notation of [projection rigidity](a2-ray24-digit-synchrony.md).
Let $\mathcal B$ be the rational span of
$$
        \frac{P_h\overline{Q_l}-\overline{P_h}Q_l}{sr}.
$$
Equivalently, write both lifts in two coordinates over $D$.
Then $\mathcal B$ consists of the traces to $\mathbb Q$ of
all $D$-bilinear forms in the coordinates of the first lift
and the conjugate coordinates of the second. Indeed the
trace pairing on $D$ is perfect, and rank-one matrices span
the matrix space. Hence $\dim_{\mathbb Q}\mathcal B=8$.
The heights of rows here are measured in any fixed integral
bases, using the largest absolute coefficient.

**Theorem.** Suppose three rationally independent integral rows
in $\mathcal B$ of heights at most $B\ge2$ vanish at one solution.
Then
$$
                        E\ll 1+\log B .                         \tag{1}
$$
The implied constant is effective and uniform over the
templates. If just two independent rows vanish outside this
bound, both must come from a **single homogeneous equation
over $K$** as described below. Two independent rows individually
of the displayed projection type are already covered by
[projection rigidity](a2-ray24-digit-synchrony.md), including
congruences.

## An exact change of bilinear coordinates

Put $W=\Theta^2$, $z=q\Theta\bar\Theta$ and consider
$$
                H_0=\frac{c_0 z^2+i(X-sk)}{W g}
                                \ \in K(i).                  \tag{2}
$$
This is a Gaussian rotation with bounded denominator.
To see it, write a Gaussian element $a+ib$ over $K$ as the
column $(a,b)^t$ and let $J$ denote multiplication by $i$ on
these columns. Write $y$ for the column of $\bar g$ and $Y$
for the column of $iH_0$. Then
$$
 W Y=s y-B_0,\qquad
 B_0=\frac{Xy-c_0z^2 J y}{k},\qquad
                    W Y-\bar W Y^\sigma=2s y.               \tag{3}
$$
Here $B_0$ represents $(X-i c_0 z^2)/g$. The numerator equals
$-i(\sigma_G g^2+h_0 z k)$, so $B_0$ has bounded denominator.
On the side where $\Theta$ vanishes, $X-sk$ has order at least
$2E-O(1)$ at both decimal primes and $g$ is a unit. This
clears the denominator in (2) up to a fixed factor. Elsewhere
use (3). The archimedean bounds give $Y,y=O(\sqrt z)$ at
all embeddings. This is the [rotated Gaussian basis](a2-ray24-rotated-gram.md)
with the corresponding orientation and a rotation by $i$.
Two useful extra norm identities, obtained by multiplication,
are
$$
 \begin{aligned}
  H_0 H_0^\sigma&=q^2(2c_0\sigma_G-A\bar g^2),\\
  H_0 H_0^{\sigma\iota}
        &=q^2\big(A k+2c_0 h_0 z+2c_0 s/i\big).
 \end{aligned}                                                \tag{4}
$$

Use $U,V_0,t_0$ as in the projection theorem and put
$t_1=e^\sigma f^\tau/(e^*f)$. Define
$$
 C_j=V_0\begin{pmatrix}0&1\\-t_j&0\end{pmatrix}U^t,\qquad
 k_0=-8r q/e,\quad k_1=-8r/(H_- e),\quad
 j_a=-t_a k_{1-a}^\sigma/f^\tau\quad(a=0,1).
$$
The entire matrix identity is
$$
 \boxed{\begin{aligned}
 C_0&=\bar\Theta\begin{pmatrix}
      k_0\bar g&j_0 H_0^\sigma\\
      \nu^\tau k_0^\iota g&\nu^\tau j_0^\iota H_0^{\sigma\iota}
                        \end{pmatrix},\\
 C_1&=\Theta\begin{pmatrix}
      k_1 H_0&j_1\bar g\\
      \nu^\tau k_1^\iota H_0^\iota&\nu^\tau j_1^\iota g
                        \end{pmatrix}.
 \end{aligned}}                                               \tag{5}
$$
For the upper left entries multiply by $e\Theta g$.
By (3) of the [common lift](a2-ray24-digit-biquaternion.md)
the result is
$$
 V+\ell_- k/(s/i)-(t_j/t_0)(V+\ell_+ k/(s/i)).
$$
For $j=0$ this is $-8rzk$. For $j=1$ use
$t_1/t_0=H_+/H_-$ to obtain $-8r(c_0 z^2+i(X-sk))/H_-$.
The upper right entries follow by $\sigma$ and
$t_j^\sigma t_{1-j}=f^\tau/f$. For the lower row use
$\iota$ and $t_j^\iota/t_j=\nu/\nu^\tau$.

Since $t_0\ne t_1$, the eight entries on the left of (5)
give a basis over $H$ of the span of the eight distinct products
$$
             (V_0)_{a1}U_{b2},\quad (V_0)_{a2}U_{b1},
                                      \qquad 1\le a,b\le2 .
$$
The first columns of both matrices are the two coordinates
in the identity embedding of $D$, up to invertible fixed
changes, and the second columns use the conjugate embedding.
Thus this is precisely the scalar extension of $\mathcal B$.
On the right of (5) one obtains, by invertible fixed changes,
the four entries of $\Theta(Y,y)$ and their $\sigma$ transforms.
In particular **every** row $F\in\mathcal B$ has a unique
representation
$$
       F(u,v)=\operatorname{Tr}_{K/\mathbb Q}
                \big(\Theta(aY+b y)\big),\qquad
                           a,b\in K^{1\times2}.               \tag{6}
$$
Here uniqueness means a change of formal bilinear coordinates,
before evaluation on the solution. To verify descent directly,
define $\Theta H_0,\Theta\bar g$ formally by the first row of
$C_1$ in (5). These expressions are fixed by $\tau$ because
$\tau$ exchanges the columns of $U,V_0$ and
$t_1^\tau=t_1^{-1}$. Their $\iota$ transforms come from the
second row and the $\sigma$ transforms from $C_0$. Taking the
two components over $K$ therefore gives formal forms over $K$.
The eight trace coordinates (use multipliers $1,s$) give a
rational basis. Heights in (6) cost only a fixed factor.

For an individual projection pair the change of coordinates
has a particularly simple normalization. Write
$C'_j=N(l)C_jM(h)^t$ and put
$$
     \mathcal F=\frac{H_+}{t_1}
                     \big(t_0(C'_1)_{12}-(C'_1)_{21}\big).
$$
Then
$$
 \mathcal F\in K,\qquad
 \mathcal F-\mathcal F^\sigma=
                   8r(P_h\overline{Q_l}-\overline{P_h}Q_l).
$$
Indeed $\tau$ on $C'_1$ exchanges both rows and columns and
multiplies by $-1/t_1$. The transform under $\iota$ multiplies
the first row by one and the second by $\nu/\nu^\tau$.
These transformations fix $\mathcal F$. Direct substitution
under $\sigma$ gives
$$
     \mathcal F^\sigma=\frac{H_+}{t_1}
                     \big(t_1(C'_0)_{12}-(C'_0)_{21}\big).
$$
Subtract and use $H_+(t_1-t_0)/t_1=8r$. At a coincidence,
$\mathcal F$ is rational and has the factor $\Theta$ in (5).
Thus $\mathcal F/z$ is a bounded rational with fixed denominator
for fixed $h,l$. When the two trace planes hold, both transformed
matrices $M(h)U,N(l)V_0$ are traceless. Expansion then gives
exactly $H_+/t_1$ times the [earlier bilinear form (2)](a2-ray24-digit-biquaternion-graphs.md).

## The linear equation and its precision

If $F(u,v)=0$, then $\Theta(aY+b y)$ has trace zero.
It is divisible by $\Theta$ away from a fixed denominator.
Its conjugate is its negative, so it is also divisible by
$\bar\Theta$ there. The ideals of $\Theta,\bar\Theta$ are
coprime. The archimedean bound now gives
$$
          aY+b y=\lambda\bar\Theta,\qquad
          \lambda\in s\mathbb Q,\quad |\lambda|\ll B,          \tag{7}
$$
with bounded denominator. For a fixed row there are only
finitely many possible $\lambda$. Thus the finite quotient
extends to the entire space of sums. The same proof with
precision $E-j$ at both decimal primes costs an additional
factor $10^j$ in the denominator.

At either unit place we have the sharper relation
$$
       (2s a+W b)y-\lambda W\bar\Theta
                    =-\bar W aY^\sigma
                    \equiv0\pmod{p^{2E-O(1)}} .               \tag{8}
$$
This uses (3) exactly. In particular for any two rows the
determinant of the two linear rows $2s a+w b$, at $w=W$,
has valuation at least $E-O(1)$ at 5, as $y$ is primitive
there. The [power estimate](a2-ray24-compact-direction.md#the-direction-at-the-unit-place)
proves (1) unless this polynomial of degree at most two
vanishes identically. Its coefficient sum is $O(B^2)$ after
clearing the fixed denominator.

## The exceptional pencil of rows

Assume all pairwise determinants vanish identically. If one
row has $a,b$ independent over $K$, the coefficient comparison
at powers zero, one and two shows that every other pair
$(a',b')$ is its constant $K$-multiple. There are then at most
two rationally independent rows, and if there are two their
ratio lies in $K\setminus\mathbb Q$. Since the right hand
coefficients in (7) belong to $s\mathbb Q$, both must be zero.
This is the single homogeneous $K$-equation of the theorem.

In the remaining case all nonzero rows have $a,b$ proportional.
Their polynomial directions are constant and must be the same.
Write this common row direction as $d\in K^{1\times2}$. If the
pairs span only one dimension over $K$, the preceding conclusion
still holds. Otherwise two equations (7) yield
$$
                 d y=\eta\bar\Theta,\qquad
                 dY=\eta'\bar\Theta .                         \tag{9}
$$
All entries of $d,\eta,\eta'$ have absolute logarithmic
height $O(1+\log B)$ by solving the two-by-two system.

If $d,d^\sigma$ are dependent and $\eta\ne0$, (9) and its
conjugate express $\Theta/\bar\Theta$ by constants of these
heights, which proves (1) by its height at the split primes.
If $\eta=0$, a nonzero rational row of height polynomial in
$B$ annihilates $y$. Since $y$ is primitive and has squared
length $k>5z$, this proves (1) too. Here primitivity follows
from $g^2\mid V$, $g\bar g=k$ and $(X,k)=1$.

Suppose then that $d,d^\sigma$ are independent. We must have
$\eta\ne0$. Solve the first equation of (9) and its conjugate
for $y$ as an invertible real linear change of the two rational
coordinates of $\Theta$. In particular $k=y^t y$ is a nonzero
quadratic in those coordinates. From (3) and the second
equation of (9),
$$
 X=s k+c_0 z^2\frac{d J y}{d y}
                             - W k\,\frac{\eta'}{\eta}.         \tag{10}
$$
Regard $\Theta,\bar\Theta$ as independent variables and
$z=q\Theta\bar\Theta$. The right side is a polynomial because
$d y=\eta\bar\Theta$. Its degree-two part is $s k$ and all
other terms have degree four. Subtract its conjugate, which
also exchanges the variables. This gives a nonzero polynomial
with degree-two part $2s k$, vanishing at the actual point
since $X$ is rational. Its coefficients have logarithmic
height $O(1+\log B)$.

Clear denominators and remove common powers of $\bar\Theta$.
Specializing $\bar\Theta=0$ now gives a nonzero univariate
polynomial whose value at $\Theta$ has order at least $E-2$
at the unit place of 5. Multiply by the polynomial at
$-\Theta$ to obtain a polynomial in $W$. Its coefficients have
logarithmic size $O(1+\log B)$ and degree bounded absolutely.
The same power estimate gives (1). This rules out the remaining
case and proves the theorem.

## A single row with dependent coefficients

There is a further single-row consequence of the
[Gaussian interpolation](a2-ray24-digit-synchrony-interpolation.md).
For a nonzero row (6), if $a,b$ are dependent over $K$, its
vanishing alone implies (1).

Write $a=a_0 d$, $b=b_0 d$ with $d$ a nonzero row over $K$
and $a_0,b_0\in K$. Clear denominators so these are integral
with logarithmic sizes $O(L)$, $L=1+\log B$, allowing the same
cost in (7). By (8), at the unit side of each decimal prime,
$$
             v_p((2s a_0+W b_0)d y)\ge E-O(L).               \tag{11}
$$
If $d y=0$, primitivity of $y$ proves (1). Otherwise we claim
$$
 v_p(2s a_0+W b_0)
             \ll L(1+\log^+(E/L))^2                          \tag{12}
$$
unless (1) already holds. This is immediate if either coefficient
is zero. Otherwise put $\beta=-2s a_0/b_0$ and $W=\pi^{2n}$.
The case $W=\beta$ gives $E\ll L$ by heights, and only local
units $\beta$ need attention. For multiplicatively independent
$\pi,\beta$ use the
[two-logarithm inequality](a2-ray24-gram-congruences.md#two-logarithms)
of Bugeaud and Laurent at $p$. The field is the fixed quadratic
field $K$, the local residue degree is one, and the logarithmic
parameters can be taken to be a fixed large constant and $C L$.
The exponent parameter $b'$ is $O(1+E/L)$ for exponents $2n,1$.
This proves (12) at both primes. In the dependent case take
orders at the other prime above 5, where $\pi$ has order three.
Then $\beta^3=\pm\pi^j$ with $|j|\ll L$ since the only roots
of unity in $K$ are $\pm1$. Either $6n=j$ or the valuation is
$O(L+\log(2E))$ by taking a fixed even power and using the
binomial valuation formula. For $p=2$ take a power giving
order at least two for the difference from one.

It follows that $\eta=d y/\bar\Theta$ has absolute logarithmic
height $\ll L(1+\log^+(E/L))^2$. Indeed the only possible large
denominators are at the two primes of (11) and the archimedean
size is $\exp(O(L))$. Thus the two scalar coordinates of
$d y-\eta\bar\Theta=0$ give two independent rational linear
equations on $(x_0,x_1,y)$, since $\eta\ne0$ and the two
decimal columns alone have rank two. Clearing denominators
and applying part 1 of the interpolation theorem gives
$E\ll L(1+\log^+(E/L))^2$, hence $E\ll L$.

Consequently outside (1) every remaining row in the eight
dimensional space gives a nonconstant fractional linear
relation between $G$ and $W$ modulo $5^{E-O(1)}$ by (8).
For two independent such rows the exceptional homogeneous
$K$-equation gives the same relation modulo $5^{2E-O(1)}$,
since then $\lambda=0$.

## The full decimal congruence

More generally take integral rows in $\mathcal B$ of height
at most $B$ satisfying $v_p(F(u,v))\ge E-j$ at both $p=2,5$.
For
$$
                         E>C(1+j+\log B)
$$
their pairs $(a,b)$ span at most one dimension **over $K$**.
If present, a nonzero pair has independent $a,b$. Thus the
rational dimension is at most two even for congruences.
Conversely a row gives the companion pair $(sa,sb)$ to the
same precision up to a fixed loss after clearing denominators.

Indeed in (6) put $\lambda=(aY+b y)/\bar\Theta$. At each
decimal prime $\Theta(aY+b y)$ and its conjugate sum to order
at least $E-j$. At least one of them has order at least
$E-O(1)$ by the factors $\Theta,\bar\Theta$, so both have
order at least $E-j-O(1)$. This proves the companion assertion
and bounds the height of $\lambda$ by $O(1+j+\log B)$.
It need no longer have trace zero. The single-row proof above
still applies with $L=1+j+\log B$ and a loss of $j$ in (11).
Thus $a,b$ are independent outside the claimed bound. The
determinant argument following (8), with the same loss, now
shows that all pairs are proportional over $K$.

This leaves one nonconstant projective correspondence in the
Gaussian and decimal directions. Neither the dimension bound
nor the interpolation theorem forces such a correspondence
to exist or rules it out on its own.
