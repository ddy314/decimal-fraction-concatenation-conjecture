# Uniform exclusion of relations quadratic in the first coordinate

Use the [two marked lines](a2-ray24.md#joint-count)
$$
 x=X/k,\qquad y=z/k,\qquad p(Y)=65975+372000Y-2214144Y^2,
 \qquad z^2=\frac{100(x^2+31)}{p(y)}.
$$
Here $z=10^E$, $L=\log z>4600000$, $5z<k<6z$, and
$\gcd(k,z)=1$. We use **Theorem 10.2** of
[*Absolute spectral height inequalities on the projective line*](https://raw.githubusercontent.com/openai/math/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf)
as a conditional input. The proof works at a single point, allowing
the equation and its splitting field to depend on that point.

**Theorem.** Let $F\in\mathbb Z[T,Y]$ be nonzero, of degree at most
two in $T$ and at most $d\ge1$ in $Y$. Put
$$
 W=\sum |[T^i Y^j]F|\,6^i,\qquad
 b=\log(10^9\,2^{4d}W^2),\qquad N=3d+5.
$$
Then
$$
           F(x,y)=0\quad\Longrightarrow\quad
           L<(800N+1500)b.                                      \tag{1}
$$
There is no squarefreeness hypothesis on the integers of the ray.
The unconditional bound for $d\le3$ in the
[small relations argument](a2-ray24.md#a-lower-bound-for-small-relations)
is considerably stronger in its range.

**Consequence for common primes.** Write
$J_0=k^2p(y)/25$ and $S=816z^2-31$. Then
$$
                 \gcd(J_0,S)< z^{2-1/50000}.                   \tag{2}
$$
Indeed, with $g$ the gcd, $u=J_0/g$, $v=S/g$, the relation
$$
 100v(x^2+31)p(y)-25u y^2\big(81600(x^2+31)-31p(y)\big)=0
$$
has $d=4$, is nonzero at the polynomial level and has
$W\le 3\cdot10^{15}z^2/g$, using $J_0<100000z^2$. Failure of (2)
would give $b\le105+2L/50000$ and $15100b<L$.

A second consequence is the exclusion of small coefficients in
any relation $A k^2+B kz+C z^2+H=0$. Indeed
$$
        100(x^2+31)(A+By+Cy^2)+H y^2p(y)=0
$$
has $d=4$ and $W\le 3\cdot10^6\max(|A|,|B|,|C|,|H|)$.
These exclusions use the sizes of the coefficients themselves,
without controlling the number of prime factors of $k$ or $J_0$.

## The spectral test used in both cases

Use the [height and valuation conventions](a2-ray24-kummer.md).
Write $\rho_v$ for projective contact, the valuation of the determinant
of locally primitive representatives. For $u$ over a finite Galois
field $M$ containing $i$, with $u\notin\{0,1,\infty\}$, set
$$
 W_*=\sum_{v\mid10}n_v
 \left(\max_{\alpha\in\{0,1,\infty\}}\rho_v(u,\alpha)-10\log p_v\right)_+,
 \qquad \mathcal D_M=[M:\mathbb Q]^{-1}\log|\mathrm{disc}(M)|.
$$
We will obtain
$$
 h(u)\le L/4+20b,\qquad W_*\ge3L/4-90b,\qquad
                   \mathcal D_M\le(10N+5)b.                  \tag{3}
$$
For $L\ge(800N+1500)b$ these bounds are incompatible. Indeed they
give $W_*/2>h(u)+10$. Each flag has mass at most $h(u)+\log2$
by the product formula, so the additional mark mass $10(5/12)$
preserves stability. The [three-target comparison](a2-ray24-double-cover.md#finite-place-comparison)
with all labels, interval $[4/5,6/5)$, order ten and smallest flag
mass at $1$ gives
$$
                      .42 W_*\le h(u)+5\mathcal D_M+100 .
$$
The six permutations of the rational targets preserve the contacts
and change the height by at most $\log 2$. We allow this change
inside the bound $20b$ below. Substitution in the last display
would give $.065L\le(50N+82.8)b+100$, which is impossible.
This is the only use of the preprint inequality.

## Reduction to a squarefree equation

Suppose $F(x,y)=0$ and $L\ge(800N+1500)b$. Write
$F=A(Y)T^2+B(Y)T+C(Y)$, cancelling any common power of $Y$.
At the decimal primes $x^2\equiv-31\bmod z$ by the joint
identity and $y\equiv0\bmod z$. Thus
$$
           z\mid (C(0)-31A(0))^2+31B(0)^2 .
$$
The right side is at most $W^2$. Consequently
$C(0)=31A(0)$, $B(0)=0$ and $A(0)\ne0$. Define
$$
 \Delta=B^2-4AC=R^2D,
$$
where $R,D\in\mathbb Z[Y]$, $D$ has no multiple root, and the
constant square part is included in $R$. The integer
$\Delta(0)=-124 A(0)^2$ is negative, so $D(0)=-31m^2$ with
$m$ a nonzero integer. Neither $\Delta(y)$ nor $A(y)$ vanishes,
by the rational root bound and $k>5z$. We have
$$
          w=(2A(y)x+B(y))/R(y)\in\mathbb Q,\qquad w^2=D(y).
$$
In particular $D$ is nonconstant. For the coefficient sum norm,
$\|\Delta\|_1\le5W^2$ and
$\|D\|_1,\|R\|_1\le 2^{2d}5W^2\le e^b$ by the factor bound
from Mahler measure.

Use the following polynomial $P$ to control all the bad reductions.
If $\deg D\ge3$, take $P=YD$. Otherwise put
$$
   V=(C-31A)^2+31B^2,\qquad P=Y D p A V .
$$
Here $V\ne0$, since otherwise $x^2=-31$. In both cases
$\deg P\le N$ and $\|P\|_1\le e^{3b}$, using
$\|V\|_1\le W^2$ by the definition of $W$. The primitive
squarefree part $P_0$ has coefficient sum at most
$2^N\|P\|_1\le e^{4b}$. All its roots have height at most $4b$.
Call primes outside the divisors of
$$
                   2\cdot5\cdot31\ \mathrm{lc}(P)\
                      \mathrm{disc}(P_0)                     \tag{4}
$$
good. The log radical of (4) is at most $(8N+4)b$. In fact the
discriminant is bounded by $N^N$ times the $(2N-2)$-th power
of the Mahler measure, by the Vandermonde determinant and
Hadamard's inequality. The Mahler measure of $P_0$ is at most
$\|P\|_1\le e^{3b}$ and $\log N\le b$. Good reduction keeps all
distinct roots distinct, integral and disjoint from infinity,
and preserves the degrees of the indicated factors.

We will construct $M$ unramified at all good primes, with
$\log [M:\mathbb Q]\le2Nb$. This gives the last bound of (3) by
the local different estimate
$\mathcal D_M\le\sum_{p\ {\rm ramified}}\log p+\log [M:\mathbb Q]$.
All heights of elements below are absolute logarithmic sup heights.

## Three or more finite branch points

Choose any three distinct roots $\beta_1,\beta_2,\beta_3$ of $D$.
They are nonzero. Let $f$ send $(\beta_1,\beta_3,0)$ to
$(0,\infty,1)$ and $\lambda=f(\beta_2)$. Take a lift $t$ with
$$
             f(y)=\frac{\lambda}{4}(t+t^{-1})^2 .
$$
The sum of the heights of the roots of $D$ is at most $b$ by
Mahler measure. The determinant formula for cross ratios gives
$h(f)\le3b$, $h(\lambda)\le5b$, and the duplication height
bound $2h(t)\le h(t+t^{-1})+\log 2$ gives
$h(t)\le L/4+3b$, using $h(y)=\log k\le L+2$.
Here matrix heights are projective on the entries.

The four inverse images of $1$ under the displayed right hand side
are distinct, with sum of heights at most $6b$, by the polynomial
$\lambda(T^2+1)^2-4T^2$. By the [four-sheeted contact calculation](a2-ray24-double-cover.md#a-four-sheeted-lift-with-three-rational-targets),
their contacts with $t$ above 10 sum to at least
$L-2h(f)-\log2\ge L-7b$. Keep the three with largest total
contacts, and map them to the three rational targets by $f'$.
Then $h(f')\le13b$, and $u=f'(t)$ has
$$
 h(u)\le L/4+17b,\quad
 W_*\ge\tfrac34(L-7b)-3(26b+\log2)-10\log10 .
$$
This proves the first two estimates of (3). The contact loss
$2h(f')+\log2$ is charged for each of the three retained points.
None of the targets occurs since $f(y)\ne1$.

For clarity the field need not contain square roots of all the
individual $y-\beta_i$. A pole of $y$ can give odd valuations there.
Split $D$, of degree $n\le2d$, and adjoin $i$ and the square roots of
all nonzero roots, all pairwise differences, and the ratios
$(y-\beta_i)/(y-\beta_1)$ for all other roots. These data suffice
for all conjugates. Indeed $f(y)/\lambda$ and $f(y)/\lambda-1$
are ratios of differences of these types by the cross-ratio
formula, as are $1/\lambda$ and $1/\lambda-1$. Their square roots
give $t$ and the inverse images by addition and subtraction.
The field is Galois, since changing the reference root replaces
the ratios by quotients. At every good prime a contact of $y$
with a root of $D$ has even order by $w^2=D(y)$. At a pole of
$y$ each ratio has order zero. Thus all these quadratic extensions
are unramified there. The log degree is at most
$\log(n!)+(1+2n+\binom n2)\log 2\le2Nb$ as required.

## One or two finite branch points

Write $D(Y)=r^2+d_1Y+d_2Y^2$ with $r=m\sqrt{-31}$ and set
$\kappa=d_1^2-4r^2d_2\ne0$. Over $K=\mathbb Q(\sqrt{-31})$
use the parameter
$$
 U=2r(w-r)/y-d_1,\qquad
 y=\frac{-4r^2 U}{U^2+2d_1U+\kappa},\qquad
 w=r+\frac{U+d_1}{2r}y .                                    \tag{5}
$$
Write $U_0$ for its value at our point. The conjugate of $U_0$
over $K/\mathbb Q$ is $\kappa/U_0$. The sum of the two root heights
of $T^2+(2d_1+4r^2/y)T+\kappa$ is at most $h(y)+3b$ by the
coefficient bound on $D$ and Mahler measure. In particular
$h(U_0)\le L/2+2b$.

Let $Z(U)$ denote $100(x^2+31)/p(y)$ in this parameter, with
$x=(R(y)w-B(y))/(2A(y))$. It takes the nonzero value $z^2$ at
$U_0$. Both preimages $0,\infty$ of $y=0$ are zeros of $Z$,
since $x^2=-31$ there and $A(0)p(0)\ne0$. Thus $Z$ has a pole
$\alpha\notin\{0,\infty\}$, over a root of $Ap$ or $y=\infty$.
Equation (5) gives $h(\alpha)\le7b$. Indeed over a finite nonzero
$\beta$ the same quadratic root bound gives $h(\beta)+3b$ for
the sum, and for $\beta=\infty$ one drops $4r^2/\beta$.

We verify that at a good prime $U_0$, $\alpha$ and $U_0-\alpha$
are units. First, (5) has degree two on reduction, since $r$
and $\kappa$ are units by (4) and separability of $D$ (for
degree one use its leading coefficient). Its branch values are
the roots of $D$, with infinity added in degree one. This follows
also from the discriminant of the quadratic in $U$, or the inverse
in (5). Distinct geometric points above the roots of $P$ and
infinity remain distinct. Different fibres are disjoint, and two
points in one fibre occur only over a nonbranch value, which
stays nonbranch on reduction. Since $y=z/k$ cannot reduce to
zero, $U_0$ is a unit. The same holds for $\alpha$.

All zeros and poles of $Z$ are among these geometric points. For
the numerator use
$$
  \big((Rw-B)^2+124A^2\big)
  \big((Rw+B)^2+124A^2\big)=16A^2 V.                            \tag{6}
$$
The identity also shows that this numerator stays nonzero as a
rational function on reduction. More explicitly, the Gauss
valuation in the parameter $U$ of each of $A(y),p(y),V(y)$
is zero because the reduction of $y$ is nonconstant. The two
factors on the left have nonnegative Gauss valuations by (5),
so each has valuation zero. Hence the Gauss valuation of $Z$
is zero. Its primitive linear factors at a good prime therefore
give its entire order upon evaluation. If $U_0$ reduced to
$\alpha$, only the pole could contribute, contradicting
$Z(U_0)=z^2$ a unit. This proves the assertion including the
case of multiple poles or cancelled factors.

Split $P_0$, adjoin $i,\sqrt{-31}$, and take all points above
its roots and infinity in (5), using both signs of $r$. One
square root of $D(\beta)$ per finite value suffices, since $w$
determines both parameters. At infinity one can take $\sqrt{d_2}$.
These steps are unramified at good primes by the same separation
of the branch values. Finally take
$$
                         t^2=1-U_0/\alpha
$$
and all conjugates. The unit argument shows that this is again
unramified at good primes. There are at most $4(N+1)$ conjugate
choices for the indicated pair $(U_0,\alpha)$, allowing both signs
for $r$ and at most two points in each fibre. This Galois field
has log degree at most $\log(N!)+(5N+8)\log2\le2Nb$.

It remains to bound the contacts. At each decimal place (5) gives
$\nu_v(y)\le\nu_v(4r^2)+|\nu_v(U_0)|$, by considering the sign
of $\nu_v(U_0)$. Therefore for $q=U_0/\alpha$,
$$
 \sum_{v\mid10} n_v|\nu_v(q)|\ge L-16b,\qquad
 \left|\sum_{v\mid10} n_v\nu_v(q)\right|\le 9b .
$$
For the second estimate use the conjugate product $\kappa$ of
$U_0$ and $h(\alpha)\le7b$. For the first, the sum of the
absolute finite valuations of $\alpha$ is at most $2h(\alpha)$.

If $\nu_v(q)>0$, the contacts of $t$ with $1,-1$ sum to
$\nu_v(q)$, even at 2. If $\nu_v(q)<0$, its contact with infinity
is $-\nu_v(q)/2$. Thus the total for these three targets above 10
is at least
$$
                \tfrac34(L-16b)-\tfrac14(9b).
$$
The map $t\mapsto u=(1+t)/2$ carries them to $1,0,\infty$.
This costs at most $3(2\log 2+\log 2)$ in total contact by the
determinant bound. The three new targets have distinct reductions,
so their contacts sum to the maximum. Subtracting $10\log10$
still gives the required bound for $W_*$. Neither $q=0$ nor
$q=1$ can occur since $U_0$ is finite nonzero and $Z(U_0)$ is
finite. Finally
$$
 h(t)\le\tfrac12(h(U_0)+h(\alpha)+\log2)\le L/4+5b.
$$
This completes (3) in the last case and proves (1).

The [exact checks](../checks/ray24/spectra_agent_both_overlap.py)
verify the identities, the numerical margins and the degree and
height budgets. The proof excludes every relation in (1) below
the indicated threshold. It leaves open candidates without such
a relation, in particular those with small $\gcd(J_0,S)$.
