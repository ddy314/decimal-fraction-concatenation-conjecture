# A single vector test at every factorization of the norm modulus

Use the [product root](a2-ray24-digit-transport-crt.md) $R$ modulo
$M=C^2 S/g^2$, where $g^2\mid S$. In particular
$$
       (R,M)=1,\qquad R^2-d\equiv M\pmod {2M},\qquad 8\mid M .
$$
For **any** $t s=M$, including noncoprime factors, form the lattices
and integral quadratic and bilinear forms
$$
 \begin{aligned}
   \Lambda_t&=\{(B,L):L\equiv R B\pmod t\}\subset\mathbb Z^2,\\
   Q_t(B,L)&=(L^2-d B^2)/t,\\
   A_t((B,L),(D,P))&=(L P-d B D)/t.
 \end{aligned}
$$
Use $\|u\|^2=d B^2+L^2$ as the positive metric, and let $m_t$
be its minimum length on nonzero vectors in $\Lambda_t$.
The forms have determinant $-d$ on any lattice basis, since the
lattice has index $t$. In particular $Q_t$ has no nonzero rational
zero, as $d\equiv8\bmod13$.

For the original fourth-precision lattice take
$t=H=C^2/18$, $s=18 S/g^2$. The choice $t=C^2$ instead separates
the two coprime moduli completely. Other choices can move arbitrary
prime powers between the two sides.

## Transport theorem

A hit of the [two continued fraction intervals](a2-ray24-digit-transport-crt.md)
is equivalent to a positive pair $x,y$ with
$$
       y^2-d x^2=M,\qquad y+R x\equiv0\pmod M,\qquad
                        130 z^2<g x<135 z^2.                   \tag{1}
$$
Indeed the proof of the digit bounds there uses only these conditions.

For each factorization $ts=M$, (1) is equivalent to an
orientation-reversing integral isometry from $(\Lambda_t,Q_t)$
onto $(\Lambda_s,Q_s)$ of the form
$$
 T_t(x,y)=\frac1t
     \begin{pmatrix} y&x\\ -d x&-y\end{pmatrix},
       \qquad y>0,\quad 130 z^2<g x<135 z^2 .                 \tag{2}
$$
No integrality or congruence on the two **real** parameters of (2)
needs to be imposed in the isometry test. Moreover one has
$$
  T_s(x,y) T_t(x,y)=I,\qquad
  \frac{8}{17}\frac{m_t}{\sqrt t}
    <\frac{m_s}{\sqrt s}<
  \frac{17}{8}\frac{m_t}{\sqrt t}.                            \tag{3}
$$

**Proof.** Put $D_0=\operatorname{diag}(-d,1)$. The numerator
matrix $U$ in (2) satisfies $U^2=(y^2-dx^2)I$ and
$U^t D_0 U=(y^2-dx^2)D_0$. At (1) the images of $(0,t)$ and
$(1,R)$ are integral. The first is $(x,-y)$ and the second
satisfies
$$
    t(L'-R B')=(R^2-d)x-2R(y+R x)\equiv0\pmod M .
$$
Thus both images are in $\Lambda_s$. The absolute determinant
$s/t$ gives equality of lattices.

Conversely an isometry of the form (2) has $y^2-dx^2=M$.
The image of $(0,t)$ gives integrality, and the image of $(1,R)$
gives $M\mid2R(y+R x)$. Thus $M/2\mid y+R x$. If $x$ is even,
$4\mid y-Rx$ and
$$
 M=(y+R x)(y-R x)+(R^2-d)x^2
$$
would be divisible by $2M$. Hence $x$ is odd, $y-R x$ has
2-adic order one, and the second summand is $M$ modulo $2M$.
It follows that $M\mid y+R x$. This recovers the extra bit even
if both factors are even.

In the positive metric the singular values of $U$ are
$y\pm\sqrt d\,x$. The bounds on $d$ and $M$ in the product-root
argument give $5400<g y/z^3<5500$ and
$$
       (y+\sqrt d\,x)/\sqrt M
              < (5500+26\cdot135)/\sqrt{18060000}<17/8.
$$
The two normalized singular values are reciprocal. Apply this estimate
to shortest vectors in both directions to get (3).

In particular at $t=H$, for $(B,L)=(b,-r)$, the image is exactly
$$
                  (\mu_*/g,-N_0/g)
$$
in the [fourth-root notation](a2-ray24-fourth-root.md#gaussian-image)
with the actual lifts, since $x=-X/g$, $y=Y/g$.
Thus $g$ divides *both* lifts on the entire fourth-precision lattice.
After division they give the entire complementary lattice. This
identifies its congruence as well as its determinant.

## Rounding one vector and extending the isometry

Use any shortest vector $u=(B,L)$ of $\Lambda_t$. In **any**
Gauss-reduced basis of $\Lambda_s$, round both coordinates of
$$
    T_t\left(\frac{265 z^2}{2g},\frac{5450 z^3}{g}\right)u       \tag{4}
$$
to nearest integers, obtaining $u'=(B',L')$. At a hit, the errors
in the two coordinates are each less than $1/14$. This holds
regardless of the ratio of the two successive minima.

Indeed the operator error in (4) compared with (2) is at most
$$
 \frac{(50+26\cdot 5/2) z^3}{g t}
          <\frac{\sqrt M}{36 t}.
$$
By (3) the error vector has length less than $17 m_s/288$.
The sine of the angle of a reduced basis is at least $\sqrt3/2$
and both lengths are at least $m_s$, giving the claim.

The following tests are necessary and sufficient for (1).

* Require $u'$ primitive in $\Lambda_s$ and $Q_t(u)=Q_s(u')=q$.
  Complete to bases $u,v$ and $u',v'$ with determinants $t,-s$.
* Require the single congruence
  $$
                   A_t(u,v)\equiv A_s(u',v')\pmod {|q|}.       \tag{5}
  $$
* Put
  $$
       x=\frac{L B'+B L'}q,\qquad
       y=-\frac{d B B'+L L'}q .                               \tag{6}
  $$
  Test the two real inequalities in (2).

**Proof.** The rounding estimate forces the image of $u$.
An isometry must preserve the norm and send a basis to a basis.
With the indicated determinants, all possible second images are
$v'+n u'$ with $n\in\mathbb Z$. Equality of cross terms gives
exactly (5). Since $q\ne0$, it also fixes $n$. The two Gram
determinants are $-d$, so equality of the remaining diagonal
entries follows. Conversely these conditions construct an integral
isometry of negative determinant. Every such real linear map has
the form in (2). Indeed for a first column $(a,b)$ the second
must be $(-b/d,-a)$ by orthogonality, the two prescribed norms
and the orientation. Solving for the parameters from $u,u'$ gives
(6). The transport theorem now supplies all of (1).

Only one vector is rounded, even for a highly skew basis. After a
hit, test $X=-g x$, $k=(g y-hC)/d$ as in the product-root argument.
The criterion works for arbitrary $t$. Satisfying it at one choice
forces it at every choice, so imposing many such splittings cannot
by itself filter out a norm hit with nonintegral $k$. No estimate
here proves that hits are absent as the exponent varies.

The [checker](../checks/ray24/digit_agent_transport_split.py)
verifies the matrix identities, exact margins, the dyadic converse,
and the rounding and extension tests on model norm pairs.

## The three transported frames and generic divisibility

At a legal point take the three bases of the
[polynomial calculation](a2-ray24-digit-transport.md) at
$$
   t=C,\quad G=hC/3,\quad H=C^2/18,\qquad m=H/G.
$$
The rows have convention $(B,L)$ throughout. These are bases of
$\Lambda_t$ for the same product root. In fact
$R X\equiv Y\pmod{C^2}$ and
$X^2-Yk=3Gk-18H$ give $R k\equiv X$ modulo both $G$ and $C$,
since $X$ is a unit modulo $C^2$. For the Gaussian rows use
$k b=Xa+C Ja$ and $(k,C)=1$. Here $3\nmid k$ follows from the
prime factors of $k$ being $1$ modulo four. The primitive row
$(k,X)$ extends to a basis at $G$. The fourth basis has exactly
the claimed congruence by definition.

Thus transport supplies three further full bases. At the middle
one it sends the distinguished row to
$$
                T_G(x,y)(k,X)^t=
                  \frac3g(6m-k,-X)^t.                         \tag{7}
$$
The complementary moduli, in order, are $C S/g^2$, $18m S/g^2$,
$18 S/g^2$. At fixed $g$ the real weight pairs of the transported
rows in the balanced scaling are respectively $(3/2,5/2)$,
$(1,2)$ and $(1/2,3/2)$, as upper bounds.

**Corollary on fixed polynomials.** Fix $g$ as a constant, and use
the generic charts and orders of the polynomial calculation. Allow
all entries of these six frames, their inverses, transition matrices
and products. One can also adjoin the full bases of every
[powered root lattice](a2-ray24-digit-transport-crt.md#what-taking-powers-adds)
and their inverses. Suppose the polynomial expression, after
substitution, is regular at the generic points of **every** component
above $S=0$. Then it satisfies exactly the same contact bound and
equality classification as before, using the residual fourth degree
after substitution and cancellation. In particular no strict gain
at both decimal signs is possible in this class.

**Proof.** Denote the original coordinate ring with $z$ inverted
by $\mathcal A$, over $\overline{\mathbb Q}$. Formula (2) involves
only Laurent powers of $z$ in the forward direction. The powered
basis can be taken as
$$
                   (x_n,-y_n),\qquad (y_n,-d x_n).
$$
Both rows satisfy the root congruence and their determinant is $M_n$.
Thus all entries are in $\mathcal A$, and taking inverses only
requires $\mathcal A[1/S]$ by the determinant formulas.

The ring $\mathcal A/(S)$ is reduced. To see this, $S$ has two
distinct nonzero roots. At either one $d=-h^2\ne0$ and the base
conic in the coordinates $X,Y$ is the union of the two distinct
lines $Y=\pm i h X$. The third frame is an affine line by its
global parameter and the fourth frame is a smooth fixed-determinant
matrix variety. The Gaussian frame is locally a product with a
multiplicative group. Indeed its four identities express the
rank-one matrix
$$
       \begin{pmatrix} k&X-i C\\ X+i C&d k+2h C\end{pmatrix}
$$
as an outer product. On the open set where a chosen entry is a
unit, its first factor can be any unit and the other entries are
then forced. These open sets cover because $C$ is a unit. This
also shows that each line is reached by the original generic
coordinates after specializing $S$.

Write the expression as $P/S^j$ with $P\in\mathcal A$.
For $j>0$ the regularity assumption forces $P$ to vanish generically
on every component above $S=0$. Reducedness gives $P\in S\mathcal A$.
Iterating cancels every such denominator, and the original
[contact theorem](a2-ray24-digit-transport.md#statement-and-interpretation)
applies.

The regularity condition allows division by powers of $S$ justified
by polynomial identities on all components. It does not cover
congruences using only one component at a chosen prime, coefficients
depending on root digits, or estimates exploiting a variable $g$.
The integral isometry criterion (1)–(6) has none of these generic
assumptions.
