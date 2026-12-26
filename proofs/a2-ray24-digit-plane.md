# An effective gap after the first direction at fourth precision

Fix $E\ge3$, $z=10^E$ and any of the four
[branches](a2-ray24-fourth-root.md#the-branch-and-the-shortest-vector).
Use
$$
 d=2639z^2/4-31,\quad h=25z/2,\quad C=744z^2/5,\quad
 H=C^2/18,\quad G=hC/3=620z^3,\quad m=H/G=248z/125 .
$$
Thus $R^2\equiv d\pmod{2H}$, $R\equiv z\pmod{31}$ and $R$ is a
unit modulo $H$. Consider the *whole* lattice
$$
 D=\{(k,X,j)\in\mathbb Z^3: RX-dk-3G j=0\bmod H\}.
$$
In particular $j$ is allowed to vary. Put
$$
 \begin{aligned}
 \theta&=k/z-5.44j,& \eta&=X/z^2+132.74j+41\theta,\\
 Y&=(\theta/.09,\eta/.08,j/1.25),&
 \Lambda&=Y(D).
 \end{aligned}                                                    \tag{1}
$$
The decimal constants are exact. Measure vectors by Euclidean length,
write $\lambda_i,\mu_i$ for the successive minima of $\Lambda$ and
$\Lambda^*$ respectively, and set $\ell=\log z$.

**Theorem.** For any two independent vectors $Y_1,Y_2\in\Lambda$,
$$
 \boxed{\quad |Y_1||Y_2|>
       M=\max\left(50,\frac{\ell}{10^{10}\log^2(4000\ell)}\right).\quad}
                                                                    \tag{2}
$$
The constant 50 is elementary. The growing term uses the
[two-logarithm estimate](a2-ray24-angular-effective.md).
Both bounds are uniform in the signs. Neither requires a solution.

The consequences for the [digit test](a2-ray24-digit-gap.md) concern
a **larger family of columns**. Keep the short columns there. Allow
also all rows integral on $D$ of dual length strictly below one, viewed
as rational polynomial columns by the lifting rule below.

* The evaluated rank is at least two. The monic minor gcd for the
  enlarged family is either $1$ or $T-B$.
* In the second case the annihilating line contains a unique vector
  from $D$ with $j=1$. This vector satisfies the original conic
  **exactly**, with $|k/z-5.44|<.055$ and $N=(X+30zk)/31$ integral.
  Test the original windows and coprimalities on this one vector.
* Every solution forces the second case. In fact it forces rank two
  already for the integral rows of dual length at most $2.21/M$.

No spanning claim is made for the original list of 13 columns.
The degree-one conclusion concerns the enlarged test.
It leaves the possible occurrence of a single short direction of
$\Lambda$ open.

## A cross product and the constant bound

Use subscripts to distinguish the two input triples. Write
$$
 (r,b,-Gu)=(k_1,X_1,j_1)\times(k_2,X_2,j_2).
$$
Since $X_i\equiv R k_i+3G j_i/R\pmod H$, all of $r,b,u$ are
integers and
$$
 r+Rb=0\bmod H,\qquad Ru=3b\bmod m.                              \tag{3}
$$
Conversely $(r,b,-Gu)/H$ for all triples satisfying (3) are exactly
the integral rows on $D$. Pair with $(1,R,0),(0,H,0),(0,3Gt,1)$
where $Rt\equiv1\pmod m$. These form a basis by the congruence.

Let $V=|Y_1||Y_2|$. Every two-coordinate minor of $Y_1,Y_2$ has
modulus at most $V$. Expanding the cross product in (1) gives
$$
 |b|\le .1125z V,\qquad |r|\le4.7125z^2 V,\qquad |u|<.018 V.       \tag{4}
$$
Indeed the last coefficient can be taken to be
$$
 \frac{1.25(5.44\cdot.08+|41\cdot5.44-132.74|\cdot.09)+.08\cdot.09}{620}.
$$
For $V\le50$ this gives $u=0$. Then $m\mid r,b$ by (3) since
$3$ is a unit modulo $m$, so
$$
 G\mid (r/m)^2-d(b/m)^2 .
$$
By (4) its modulus is below $6z^2 V^2<G$. As $d\equiv8\pmod{13}$
is nonsquare, $r=b=0$. This contradicts independence.

## The growing bound, including indefinite and zero norms

Set $K=5V$. If $z\le1000K$ then $\ell<2\cdot10^9K\log^2(4000K)$
immediately. Otherwise consider the integers from
[the fourth-root calculation](a2-ray24-fourth-root.md#the-branch-and-the-shortest-vector)
$$
 Q=(r^2-db^2)/H,\qquad P=(9b^2+6ru+d u^2)/m^2,\qquad
 N_0=-(3r+du)/m .
$$
Here (3) suffices for integrality, including for uncentred $u$.
We have $|Q|<K^2$, $|P|<172K^2$ by (4), even using just
$|r|\le Kz^2$, $|b|\le Kz$, $|u|\le K$. The two identities are
$$
 N_0^2=A(z/2)^2-31P,\quad A=2639P+11250Q,\qquad
 (3b)^2=m^2P+2muN_0+du^2.                                      \tag{5}
$$
We do not know the sign of $P$. In particular a Gaussian image at
a solution cannot be assumed for this step.

If $P\ne0$, then $A<0$ is impossible by $z>1000K$. In the case
$A=0$ write $N_0=31n$, $P=-31n^2$. The second identity becomes
$$
 (3b)^2+31(u-mn)^2=2639(zu/2)^2.
$$
This form is anisotropic over $\mathbb Q$. In a primitive integral
zero the nonsquare $-31\bmod13$ forces both entries on the left
divisible by 13, and $13\parallel2639$ then forces the last entry
divisible by 13 as well. Thus $u=b=n=0$, impossible. We have
$0<A<500000K^2$.

If $P=0$, then $N_0^2=18h^2Q$, so $Q=2q^2$, $N_0=6hq$ with
$q\in\mathbb Z$ by integrality of $Q$. Here $u=0$ would give
$b=0$ and $H\mid r$, impossible by size and independence. Thus
$$
 (15b)^2=25\left(2639u^2+\frac{5952}{5}qu\right)(z/2)^2-775u^2.
$$
Again the coefficient of $(z/2)^2$ is positive and below $500000K^2$.

In all cases we have
$$
 W^2=A'(z/2)^2-B',\qquad 1\le A'\le3264T_0^2,\quad
 1\le |B'|\le31T_0^2,\qquad T_0=20K.
$$
The [regulator estimate and its uniform consequence](a2-ray24-angular-effective.md#a-regulator-bound-with-a-reduced-pair-of-logarithms)
give $\ell<10^8 T_0\log^2(200T_0)$. For clarity, the same proof
works for signed $B'$. Use $|B'|$ in all logarithms, gcds and the
square case. In the contradiction range $\ell\ge100U$ the bound
$z/2\le\alpha<2z\sqrt{A'}$ still gives $\ell<w<3\ell$.
If $\beta$ is a unit it is $\pm\varepsilon^n$, and raising to
the 24th power kills either sign. Otherwise the trace
$2-A'z^2/B'$ has denominator $|B'|/\gcd(|B'|,A'z^2)$ as before.
The remainder of the height calculation, valuation estimate and
regulator bound uses only the two displayed upper bounds.
We obtain $\ell<2\cdot10^9K\log^2(4000K)$. For $K\le\ell$ use
$K=5V$ in this inequality. For $K>\ell$ the claim is immediate.
This proves (2).

## Only one possible missing direction

In dimension three
$$
                 \mu_2\le\frac{12}{\pi\sqrt3\,\lambda_2}
                           <\frac{2.21}{\lambda_2}.              \tag{6}
$$
Indeed for a primitive shortest dual row the plane it annihilates
in $\Lambda$ has covolume $\mu_1\det\Lambda$ in the plane,
by completing a basis. Planar Gauss reduction gives a lower bound
$\sqrt3\lambda_1\lambda_2/2$ on this covolume. Also
$\lambda_1\mu_3\ge1$ by integer pairing. Apply Minkowski's second
theorem $\mu_1\mu_2\mu_3\le6/(\pi\det\Lambda)$.

Now $\lambda_2>\sqrt M$ gives $\mu_2<.313$. If the rows of length
below one fail to span three dimensions, take the primitive normal
$y\in\Lambda$ to their plane. A row pairing to one with $y$ has
perpendicular component of length $1/|y|$. Reduce its planar
component using two independent rows of length at most $\mu_2$,
rounding the orthogonal component to the first row and then the
parallel one. The squared distance remaining is at most $\mu_2^2/2$.
Since this row is outside the plane,
$$
             1\le 1/|y|^2+\mu_2^2/2.
$$
Thus $|y|<1.026$. Every shorter lattice vector would pair to zero
with the same two rows, so $|y|=\lambda_1$. Substituting
$\lambda_2>M/1.026$ into (6) gives $\mu_2<.046$, hence
$|y|<1.001$. More precisely the error in this length cutoff is
$O(M^{-2})$ effectively.

For any vector from $D$ the quantity
$$
             \frac{X^2-dk^2-6Gjk+C^2 j^2}{2H}                 \tag{7}
$$
is integral by expanding $(X-Rk)^2+2k(RX-dk-3Gj)+(d-R^2)k^2$
and using $G^2=2h^2H$. If $|Y|<1.001$ then $|j|\le1$,
$|\theta|<.091$, $|\eta|<.081$. The numerator in (7) divided by
$z^4$ is
$$
 .17j^2-13.4j\theta+1021.25\theta^2
 -2(132.74j+41\theta)\eta+\eta^2
 +31(5.44j+\theta)^2/z^2 .
$$
Its modulus is below $33<2H/z^4$. Thus (7) is zero.
For $j=0$ this forces the zero vector. Orienting $y$ with $j=1$
gives $|\theta|<.055$ by (1) and the asserted conic. Modulo 31
the branch implies $X\equiv zk$, so $N$ is integral.

Conversely every solution lies in $D$ with $j=1$ and has
$|\theta|<.05$ by the [sharpened window](a2-ray24.md#opposite-sign-branches-cannot-both-contain-a-solution).
At $\eta=0$ the preceding expression has modulus below $3.4$.
Factoring the difference of the two squares and using $X<-119z^2$
gives $|\eta|<.014$. Therefore $|Y|<1$ and every dual row of length
below one annihilates $Y$. By (2) and (6), already two independent
rows have length below $2.21/M$ at a solution.

## Lifting the rows to the digit test

Use the notation of the [block construction](a2-ray24-digit-gap.md),
in particular $E=90b_0+c$, $B=10^{b_0}$, $b_0\ge600$, and choose
the local signs matching $R$. An evaluated column $(P,L_0,H_0)$
defines the row
$$
          (k,X,j)\longmapsto
          \frac{400}{B^{360}}(kH_0+8XP-60z^3 jL_0).              \tag{8}
$$
This is an invertible rational change of column coordinates. For every
original integral column it is integral on $D$. In fact
$8X\equiv 8Rk+24G j/R\pmod H$. The local root $\rho^2=d$ lifting
$R$ satisfies $\rho=s+2639 z^2/(8s)-(\rho-s)^2/(2s)$, and
$\rho-s$ is divisible by $z^2/8$ locally at 2 and by $z^2$ at 5.
Thus $400(8R+F)$ and $400(24G/R-60z^3 F)$ vanish modulo $B^{360}$
for $F=(248-2639z^2)/s$. The two truncation congruences prove
the assertion. Each original short column gives dual length below
one by the same geometric sums as in the digit test, taking
$|k|<7z$, $|X|<170z^2$, $|j|\le1.25$ throughout the real unit ball.

Let $A(T)$ be the three-column matrix there with determinant
$aT^{450}$. Add **all** $v=A(T)u(T)$ with $u\in\mathbb Q[T]^3$
of degree at most five for which (8) is integral on $D$ and has
dual length below one. This relaxes the coefficient bound and
integrality of the individual polynomials. A finite generating list
for the gcd suffices. For each eligible row take a constant $u$
using the inverse of (8) and $A(B)^{-1}$. Include also
$(T-B)e_i$ in $u$-coordinates. These latter columns evaluate to
zero. All other lifts differ from the chosen one by polynomial
combinations of them. As in the digit test the normalized minors
are the minors in $u$-coordinates times $a$. Three independent
constant lifts give gcd one. Two independent constant lifts together
with some $(T-B)e_i$ give a nonzero constant times $T-B$.
In the rank-two case all minors vanish at $B$, proving the claim.

Thus a single simple specialization root in the enlarged test still
requires an exclusion argument. The real reduction proves an exact
conic condition at that root and gives effective separation from every
other independent obstruction. It supplies no lower bound above one
for $\lambda_1$ itself.

The [checker](../checks/ray24/digit_agent_plane.py) verifies the
identities and numerical margins by exact arithmetic. It checks
152 full dual bases and 456 cross products at $3\le E\le40$,
the slope and intercept at $E=54000,54089$ for all four signs,
and the two gcd outcomes on model lifts.
