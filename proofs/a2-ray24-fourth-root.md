# One vector at fourth precision

There is a second way to avoid the two-table intersection. It uses
the square root of $d$ at the full precision of the
[completed square](a2-ray24.md#four-local-sign-choices).
On each sign branch a solution forces one specified residue modulo
$248z/125$ to have absolute value less than $5\sqrt z/2$. If the
residue passes, a single integer must be a square. Its two signed
roots give all possible pairs by rational formulas. In particular
there is no search over numerators or over candidate Gaussian bases.

The same construction gives an [isomorphism](#gaussian-image) between
the entire root lattice and a sublattice of the angular congruence
lattice at a solution. This also identifies two cases of atypically
short vectors that can be excluded by elementary estimates. A
uniform exclusion of the first residue or of the ensuing square
has not been proved.

A [finite sieve independent of the exponent](a2-ray24-fourth-sieve.md)
justifies centring at **both** reduced basis vectors. With these
two residues the reconstruction avoids even the square test.
Combining the congruence with the primitive part of $S$ gives a
[continued fraction test](a2-ray24-digit-transport-crt.md) and
[reconstruction by rounding](a2-ray24-digit-transport-split.md)
for every splitting of the combined modulus. The resulting bases
satisfy a [joint contact bound](a2-ray24-digit-transport.md), also
when the [common divisor varies](a2-ray24-digit-transport-content.md).

## The branch and the shortest vector

For $E\ge3$ put $z=10^E$ and
$$
 \begin{aligned}
 d&=2639 z^2/4-31, &h&=25z/2, &C&=744 z^2/5, &S&=d+h^2,\\
 H&=C^2/18, &G&=hC/3=620z^3, &m&=H/G=248z/125 .
 \end{aligned}
$$
The four branches have roots $R$ modulo $H$ determined by
$$
 R^2\equiv d\pmod{2H},\qquad R\equiv z\pmod{31}
$$
and the two signs at each of $2,5$. In fact
$H=2^{4E+5}5^{4E-2}31^2$ and $R$ is a unit. At 2 the extra bit
makes the residue modulo 4 determine the root modulo the 2-part of
$H$. The prime 3 is absent.

Take **any** shortest nonzero vector $(r,b)$ of
$$
 \Gamma_R=\{(r,b)\in\mathbb Z^2:r+Rb\equiv0\pmod H\},\qquad
 V(r,b)^2=r^2+d b^2 .
$$
The covolume in this metric is $H\sqrt d$. The first vector of a
Gauss-reduced basis therefore satisfies
$$
 V^2\le 2H\sqrt{d/3},\qquad V<193z^{5/2}.                 \tag{1}
$$
This uses $25z<\sqrt d<26z$ and $H=(30752/25)z^4$.

Compute the centred lift $u$ and three more integers
$$
 \begin{gathered}
 u\equiv 3b/R\pmod m,\qquad -m/2\le u<m/2,\\
 Q=\frac{r^2-d b^2}{H},\qquad
 P=\frac{9 b^2+6r u+d u^2}{m^2},\qquad
 N_0=-\frac{3r+d u}{m}.                                    \tag{2}
 \end{gathered}
$$
Indeed $m^2\mid H$ since $G/m=2h^2$ is an integer. Modulo $m^2$ the
numerator of $P$ is $(3b-Ru)^2$. Integrality of $N_0,Q$ follows
directly and $Q\ne0$ since $d\equiv8\pmod{13}$. The definitions give
$$
 N_0^2+h^2(P-18Q)=SP.                                       \tag{3}
$$

## The exact test

First require
$$
 \boxed{\quad 0<|u|<\tfrac52\sqrt z,\qquad
          P-18Q=\mu^2\text{ for an integer }\mu.\quad}        \tag{4}
$$
For each distinct signed root compute
$$
 k=\frac{r u-b(m\mu-3b)}{mQ},\qquad
 X=\frac{r(m\mu-3b)-d b u}{mQ}.                              \tag{5}
$$
The branch has a solution if and only if one of these pairs passes
the [original integrality, window and coprimality tests](a2-ray24.md#1-integer-recovery-first-pair-tests-and-the-finite-certificate)
with $N=(X+30zk)/31$ and belongs to the branch.

**Proof.** At a solution let $Y=d k+3G$. We have
$$
 X^2=d k^2+6G k-18H,\qquad Y^2-dX^2=C^2 S,\qquad RX\equiv Y\pmod H .
$$
For every vector of $\Gamma_R$ the numbers
$$
 u_*=(r k+bX)/G,\qquad \mu_*=(rX+bY)/H                     \tag{6}
$$
are integers, with $Ru_*\equiv3b\pmod m$. For the first statement
multiply $r k+bX$ by $R$ and reduce modulo $H$. For the second
use $r+Rb\equiv0\pmod H$. For the shortest vector,
$$
 |u_*|\le V\sqrt{k^2+X^2/d}/G<193\cdot8\sqrt z/620<5\sqrt z/2.
$$
This uses the [sharpened window](a2-ray24.md#opposite-sign-branches-cannot-both-contain-a-solution)
$k<5.49z$ and $|X|<139z^2$. Thus $u_*=u$. If $u_*=0$ then
$m\mid b$ since $3$ is a unit modulo $m$, and $k\mid b$ by
$(k,X)=1$. But $(k,m)=1$ and
$|b|<193 z^{3/2}/25<mk$, which forces the zero vector.

Inverting (6) gives (5). For arbitrary $u,\mu$ let $k,X$ be given
by (5). Direct expansion gives
$$
 Q(X^2-d k^2-6G k+18H)=H(\mu^2-P+18Q).                       \tag{7}
$$
Thus (4) is necessary, and the square condition suffices for the
conic over the rationals. The remaining arithmetic and real tests
are essential. In fact the branch condition is automatic for an
integral pair in (5) if $b$ is a unit modulo $H$. In general check
$RX\equiv Y\pmod H$ directly.

## Gaussian image

Assume a solution on this branch. From the
[Gaussian descent](a2-ray24.md#a2-g25) take
$$
 g=a+i b_0,\quad g^2=U+iW,\quad |g|^2=k,\quad
 \sigma=M+iN,\quad \sigma g^2=T+iX,\quad T=C-hk,\quad |\sigma|^2=S.
$$
The letters $M,N$ in this section are the Gaussian coordinates.
For **every** $(r,b)\in\Gamma_R$ use the exact lifts $u,\mu$ in
(6), without centring. Define
$$
 \zeta=p+iq=
 \frac{i(k\sigma+h\bar g^2)r+(C\sigma-d\bar g^2)b}{H}.      \tag{8}
$$
Then (8) maps $\Gamma_R$ bijectively onto
$$
 \left\{p+iq\in\mathbb Z[i]:
  u=\frac{Wp+Uq}{6h}\in\mathbb Z,\quad
  d u+m(Np-Mq)\equiv0\pmod3\right\}.                         \tag{9}
$$
Its norm has the uniform comparison
$$
 \boxed{\quad \frac{V(r,b)}{36z^2}<|\zeta|<
                  \frac{V(r,b)}{4z^2}\quad}                  \tag{10}
$$
for every nonzero input. In particular the residue in (4) comes
from an actual angular congruence, including its quotient.

**Proof.** Multiply out (8), using $g^2\bar g^2=k^2$. We get
$$
 \operatorname{Im}(\zeta g^2)=6h u,\qquad
 \sigma\bar\zeta=h\mu+iN_0,\qquad
 N_0=-\frac{Y r+d X b}{H}=-\frac{3r+d u}{m}.                 \tag{11}
$$
Thus $|\zeta|^2=P=\mu^2+18Q$ by (3) and (7).
The first identity of (11) makes the imaginary part of
$\zeta g^2$ integral. Its real part is rational with integral square
$k^2P-36h^2u^2$, hence is integral too. As $(k,H)=1$ and (8)
has denominator dividing $H$, multiplication by $g^2$ proves
$\zeta\in\mathbb Z[i]$. Now (11) gives (9).

The absolute determinant of (8) is $18h/H$. For example, in (11)
the map to $(h\mu,N_0)$ has determinant of absolute value
$h(Y^2-dX^2)/H^2=18hS/H$ and multiplication by $\sigma$ changes
area by $S$. Thus the image has index $18h$ in $\mathbb Z[i]$.
The first condition of (9) costs $6h$ since $(U,W)=1$ by the
primitivity and opposite parities of $a,b_0$. On its kernel the last
congruence costs exactly three. Adding $6h$ times an arbitrary
integer pair fixes $Np-Mq$ modulo 3 and changes $u$ by any integer,
while $3\nmid d$. This proves equality of the two lattices.

For (10), $\sqrt{X^2+Y^2/d}<259z^2$ by the same window as above.
Using $|Q|\le V^2/H$ and $|\mu|\le259z^2 V/H$ gives
$$
 P\le\left((259/1230)^2+18/1230\right)V^2/z^4<V^2/(16z^4).
$$
The product of the two singular values in the metric $V$ is
$18h/(H\sqrt d)$. Divide by the upper bound for the larger one
to obtain the lower bound in (10).

## Two elementary exclusions and an additional conditional bound

For any nonzero vector with its exact lifts, (11) gives two simultaneous
representations
$$
 (\operatorname{Re}(\zeta g^2))^2=P k^2-(6h u)^2,\qquad
 N_0^2=(3264P-625\mu^2)(z/2)^2-31P.                         \tag{12}
$$
They rule out the following two types of small vectors.

* If $P$ is a square and $u\ne0$, then $2kP\ge5^{2E+4}$.
  Indeed the product of $k\sqrt P\pm\operatorname{Re}(\zeta g^2)$
  is $(6h u)^2$. The lesser 5-adic order is at most
  $v_5(\sqrt P)$ since $5\nmid k$. Both factors are positive and
  at most $2k\sqrt P$. In particular on the shortest vector this
  forces $V>4z^2\cdot25\cdot5^E/\sqrt{2k}$, with an extra power
  $\log_{10}5-1/2$ beyond $z^2$.
* If $3264P-625\mu^2$ is a square, necessarily $P\ge z/62$.
  The positive difference of the two squares in the second
  representation is $31P$, and their larger square root is at least
  $z/2$. Thus $V>4z^{5/2}/\sqrt{62}$.

For comparison, under the [spectral input to the angular estimate](a2-ray24-angular.md),
$Mp+Nq=h\mu$ is divisible by $z/2$. Thus
$2^8|\zeta|^{15}>z$ and every nonzero vector satisfies
$$
 V>4 z^2(z/2^8)^{1/15}.
$$
This last bound is conditional and still below the natural scale in
(1). None of these tests excludes the generic case in which both
quantities in (12) have nonsquare leading coefficients.
In the generic case the [two-logarithm estimate](a2-ray24-angular-effective.md)
gives an unconditional effective lower bound on $V/z^2$ tending to infinity.
The [angular Thue equation](a2-ray24-angular-thue.md) gives
$V>4z^2(z/(2\cdot10^{10}))^{1/4}$ whenever its quartic splits.

The [checker](../checks/ray24/fourth_root.py) uses both basis vectors
on the known $E=3$ integral conic point outside the real window.
It verifies both signed inverses, the exact image index and (11)
without centring its large lifts. It also checks (4) on the four
branches for $3\le E\le100$.

## A uniform product bound

For each $\delta>0$, simultaneously on all four branches and for
**every** nonzero $(r,b)\in\Gamma_R$ and integer $Ru\equiv3b\pmod m$,
$$
 V\ge z^{5/2-\delta},\qquad
 \boxed{\ V^2\max(1,|u|)\ge z^{6-\delta}\ }                 \tag{13}
$$
for all sufficiently large $E$. In particular every shortest vector
has centred residue of size $z^{1-o(1)}$. Both exponents in (13)
are sharp by (1) and centring. The starting exponent is ineffective.

We give the proof using only the ordinary
[Subspace Theorem for fixed forms](a2-ray24-diagonal.md#proof-of-the-box-bound).
Use $D=z^2$ and at each of $2,5$ let $s^2=-31$ have the chosen
sign. With $\kappa=2639/(8s)$ the two congruences imply
$$
 r+(s+\kappa D)b\equiv0\pmod{z^4},\qquad
 3b-su\equiv0\pmod z                                         \tag{14}
$$
up to fixed losses of precision. More precisely multiplying the
left sides by $2^7 5^3$ suffices. Indeed $R$ agrees to the available
precision with the lift $\rho^2=d$ of the prescribed sign.
Factoring $\rho^2-s^2$ gives $\rho-s$ divisible by $z^2/8$
at 2 and $z^2$ at 5. Now
$\rho-s-\kappa D=-(\rho-s)^2/(2s)$. The same fixed loss works
for the first congruence with precision $z^3$ if the modulus
$H$ in $r+Rb\equiv0$ is replaced by $G$.

Here is a useful two-coordinate consequence. For $j=3,4$ and a
fixed $\eta>0$, suppose on a sequence the nonzero integer pair
$(x,y)$ satisfies the first congruence in (14) to precision $z^j$
with fixed losses, $|x|\le z^{j-\eta}$ and $|y|\le z^{2-\eta}$.
Then $|xy|>z^{j-\eta}$ eventually. Otherwise take
$(D^i x,D^i y)_{0\le i<n}$ with the coordinate rows at infinity
and the rows $D^i y,D^i(x+(s+\kappa D)y)$ at the decimal places,
retaining the coordinate rows in the last block. The powers of $D$
cancel, giving a product $\ll_n z^{j-n\eta}$. For $n>j/\eta$
the theorem gives a fixed relation $A(D)x+B(D)y=0$ along a
subsequence. Cancel common powers so $(A(0),B(0))\ne(0,0)$.
Modulo $D$ the first congruence reduces to $x+sy\equiv0$ up to
fixed losses. Taking the norm of the determinant shows that $D$
divides a fixed nonzero multiple of $y$. Thus $y=0$, then $x=0$
by size. This proves the consequence, including the possibility of
a zero entry.

Apply it with $j=4$ and $|rb|\le V^2/(2\sqrt d)$ to prove the
first bound in (13). If $u=0$ then $m\mid r,b$. Apply it with
$j=3$ to $(r/m,b/m)$ to obtain the second bound. Indeed a violation
would give $V<z^{3-\delta/2}$, hence $|rb|/m^2\ll z^{3-\delta}$
and the required individual size bounds.

Suppose now the second bound fails with $u\ne0$. Using the first
bound with $\delta/4$ gives
$$
 |u|\le z^{1-\delta/2},\qquad |b|\le z^{2-\delta/2},
 \qquad |rbu|\le z^{5-\delta}.
$$
Take $n>5/\delta$ blocks $(D^i r,D^i b,D^i u)$, using coordinate
rows at infinity. At the finite places use $D^i$ times the two
forms in (14) and $u$, retaining the coordinates in the last block.
Again the shifted rows are fixed and independent. The product is
$\ll_n z^{5-n\delta}$. After passing to a subsequence there is
a nonzero fixed relation
$$
 A(D)r+B(D)b+F(D)u=0.                                       \tag{15}
$$
Cancel common powers. If $A(0)=0$, reduce modulo $z$ and use
$3b\equiv su$. This forces $z$ to divide a fixed nonzero multiple
of $u$ since $3F(0)+sB(0)\ne0$, a contradiction. Otherwise
eliminate $r$ from the first congruence in (14) to obtain
$$
 (B(D)-(s+\kappa D)A(D))b+F(D)u\equiv0\pmod{z^4}
$$
up to fixed losses. Write $h_0$ for an upper bound on the two
degrees. On the blocks $(D^i b,D^i u)_{0\le i<N}$ replace the
first coordinate row at the decimal places by $D^i$ times this
form for $i<N-h_0$. The leading block coefficient
$B(0)-sA(0)$ is nonzero. The product is
$\ll_N (z^3)^N z^{-4(N-h_0)}$. For $N>4h_0$ we get a relation
(15) with $A=0$, already excluded. This completes (13).

## An explicit threshold on the coefficients in (15)

For the shortest vector at a solution, even a single nonzero
integral polynomial relation (15) must have maximum coefficient
$$
                         B_*\ge z^{1/4}/625.                  \tag{16}
$$
The degrees can be arbitrary. To prove this, assume the contrary
and cancel common powers. Write $A_0,B_0,F_0$ for the constant
terms. Reducing (15) modulo $z/125$ and using (2) gives
$$
 z/125\mid \big((31A_0+3F_0)^2+31B_0^2\big)u .
$$
The expression in absolute value is at most
$1187 B_*^2(5\sqrt z/2)<z/125$. By (4), $B_0=0$ and
$31A_0+3F_0=0$. Thus $A_0\ne0$. Reducing (15) modulo $z^2$ now gives
$z^2\mid A_0(3r-31u)$. From (2),
$z^2\mid4 A_0 mN_0$, hence $z\mid32 A_0 N_0$ by taking the
orders at 2 and 5. Equation (3) gives
$$
 z^2\mid 4\cdot31\cdot32^2 A_0^2 P.
$$
But $0<P<2329z$ by (1) and (10). Since $B_*\ge1$ the assumed
failure of (16) requires $z>625^4$, making the last positive
multiple strictly less than $z^2$. This contradiction proves (16).

The calculation removes any need to descend through the exceptional
spaces in the three-coordinate step at a solution. It does not bound
the coefficients supplied by that step from above.
