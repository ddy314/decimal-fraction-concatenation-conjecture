# A small square-value test for the quadratic shape

The only spectral input here is **Theorem 10.2 of the December 14
preprint** [*Absolute spectral height inequalities on the projective line*](https://raw.githubusercontent.com/openai/math/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf).
All conclusions using it are conditional. Use $z=10^E$ and $L=\log z$.
Write $h$ for the absolute logarithmic sup height and normalize
$\nu_v(p)=\log p$, $n_v=[M_v:\mathbb Q_p]/[M:\mathbb Q]$ in a number
field $M$.

**Square-value test.** Let $Q\in\mathbb Z[Z]$ have degree two or
four, $Q(0)\ne0$, and at least one root of odd multiplicity.
If $Q(z)$ is a square in $\mathbb Q$, then
$$
             L<1100\log(16\|Q\|_1)+20000 .                   \tag{1}
$$
The estimate includes a square multiplied by a squarefree
quadratic. The sign of $Q(0)$ is unrestricted.

**Quadratic shape.** At a legal point write $x=X/k,y=z/k$ and
$j(Y)=Y^2(65975+372000Y-2214144Y^2)$. If a primitive irreducible
integer polynomial
$$
              f(T,Y)=(T^2+31)(a+bY+cY^2)+d j(Y)
$$
of bidegree $(2,4)$ vanishes at $(x,y)$, then
$$
                 L<45000+2200\log\|f\|_1 .                   \tag{2}
$$
The [compression estimate](a2-ray24-spectra-shape-compression.md)
uses (2) for arbitrarily long coefficient lists.

## Proof of the square-value test

Write $B=\log(16\|Q\|_1)$. We may assume $L\ge1100B+20000$.
Remove the square part over the integers, including the integer
content as needed, writing $Q=f_0 g^2$ with $f_0$ squarefree over
$\mathbb Q$. Here $\|f_0\|_1\le e^B$ by the one-variable Mahler
measure bound and $\deg f_0=n$ is two or four by parity. We have
$f_0(z)\in\mathbb Q^{\times 2}$ since $Q(z)\ne0$ by the root
bound. All roots of $f_0$ are nonzero, and the sum of their absolute
logarithmic heights is at most $B$ by multiplicativity of Mahler
measure applied to the primitive irreducible factors.

Choose two distinct roots $\alpha,\beta$. Take $a_1^2=z-\alpha$,
$b_1^2=z-\beta$, and $a_0,b_0$ defined in the same way at zero.
Put
$$
 u=\frac{a_1+b_1}{a_1-b_1},\qquad u_0=\frac{a_0+b_0}{a_0-b_0}.
$$
Both are nonzero and finite. Direct multiplication gives
$$
 \begin{aligned}
 u+u^{-1}&=(4z-2\alpha-2\beta)/(\beta-\alpha),\\
 (u-u_0)(u-u_0^{-1})&=4u z/(\beta-\alpha).
 \end{aligned}                                                \tag{3}
$$
The first identity and its version at zero give
$h(u)\le L+B+\log16$, $h(u_0)\le B+\log16$.
Indeed the pair on the right has height at most $L+B+\log8$
by bounding both entries at each place. Passing to a root of
$U^2-(u+u^{-1})U+1$ costs at most $\log2$.

At finite places the negative valuations of $u$ have total
normalized cost at most $2B+\log2$. For the right side of (3)
the numerator has denominator cost at most $B$ by integrality
of $z$, and $h(\beta-\alpha)\le B+\log2$. At a pole of $u$
the sum $u+u^{-1}$ has the same pole. Hence the second identity
in (3), divided on its left by $u_0u_0^{-1}=1$, gives a choice
$u_*=u_0$ or $u_0^{-1}$ with
$$
        \sum_{v\mid10}n_v\nu_v(u/u_*-1)
                    \ge (L-3B-2\log2)/2.                    \tag{4}
$$

Take $x_0^{12}=u/u_*\ne1$. In a Galois field $M$ containing the
data and $\mu_{12}$ choose the nearest $\zeta_v\in\mu_{12}$ to
$x_0$ at $v\mid10$. Set
$$
 w_v=(\nu_v(x_0-\zeta_v)-16\log p)_+,\qquad
 W=\sum_{v\mid10} n_v w_v .
$$
Then
$$
               h(x_0)\le L/12+B/4+1,\qquad
               W\ge L/2-2B-41.                              \tag{5}
$$
In fact the product of the differences of the other eleven
roots from $\zeta_v$ has valuation $\nu_v(12)$. For any other
root $\eta$, maximality of the contact with $\zeta_v$ gives
$\nu_v(x_0-\eta)\le\nu_v(\zeta_v-\eta)$. This and (4) prove
the bound for $W$.

### The field and its different

Split $f_0$, include $\mu_{12}$ and adjoin the two indicated
square roots for every root of $f_0$, at zero and at $z$.
Finally adjoin twelfth roots of all conjugates of $u/u_*$.
These choices give a totally imaginary Galois field with
$$
          [M:\mathbb Q]\le 4!\cdot4\cdot2^8\cdot12^{48}.
$$
Indeed for each ordered pair of distinct roots there are at
most four ratios, by inversion of either $u$ or $u_0$.

Outside the primes dividing
$$
                6\,\mathrm{lc}(f_0)\,f_0(0)\,
                              \mathrm{disc}(f_0)
$$
the splitting field is unramified and the roots are distinct
units on reduction. At most one difference $z-\alpha_i$ has
positive order. This order must be even since $f_0(z)$ is a
rational square. The square roots thus give unramified extensions.
All sums and differences used in (3) are units by their products
$\beta-\alpha$, so the final radicals are unramified there too.
The log radical of the displayed integer is at most $8B+8$ by
the discriminant bound $n^n\mathcal M(f_0)^{2n-2}$, where
$\mathcal M$ denotes Mahler measure. Using the local different
bound $e_v-1+e_v v_p(e_v)$ and $e_v\mid[M:\mathbb Q]$ gives
$$
     \mathcal D_M=[M:\mathbb Q]^{-1}\log|\mathrm{disc}(M)|
                           \le 8B+150 .                       \tag{6}
$$

### One interval with a quarter of the labels

We detail the changes in the
[sixth-root calculation](a2-ray24-kummer.md#1-a-numerical-consequence-of-the-spectral-inequality).
Use $N=16$ on $I=[2/3,4/3)$ and only the labels
$g\in\mathrm{Gal}(M/\mathbb Q(\mu_{12}))$, of density $1/4$.
Use the line $g^{-1}[x_0:1]$ before evaluation, the flag
$[\zeta_v:1]$ of weight $w_v$ at the decimal places, and
weight zero elsewhere. The metrics are Euclidean. Every single
flag line has weight at most $h(x_0)+\log2$ by the product
formula. All marks together have mass $NR/4=3$ where
$R=\int_I du/u^2=3/4$. By (5) these data are stable.

Products of two complex conjugations fix $\mu_{12}$ while a
single conjugation inverts it. Thus the order profile itself
is an admissible envelope and no reflected pair contributes,
using singleton classes. The archimedean contribution is
nonpositive, by the single-interval factor
$2\log2-\gamma_{\rm Euler}-\log(2\pi)<0$.

At each active label $g$ the evaluated mark is $[x_0:1]$ and
$g$ fixes the selected root of unity. As in the cited local
calculation, the margin $16\log p$ leaves at least $w_v$ in
the second coefficient after taking the integral part in
powers of $p$ and losing at most fifteen bracket powers.
Each isolated pivot at frequency $u$ gives at least
$w_v\min(u/2,1-u/2)$ before the frequency discount.
There are no interactions between different frequencies in
$I$ at ratios that are prime powers. The sum of scalar
contacts at a label with the other active labels at that
frequency is at most the local different after the frequency
discount. The unordered pairs with coefficient $1/2$ and
the explicit different term in (10.2) therefore cost at most
$N^2R\mathcal D_M/8$ together, including the density $1/4$.

Consequently the gain term before this cost is at least
$NJW/4$, where $J=1/4+\log(9/8)/2$. The flag heights cost
$W\log\sqrt2$ and the marks at most $NR(h(x_0)+\log\sqrt2)/4$.
By (10.5) of the preprint,
$$
 \left(\frac JR-\frac{4\log\sqrt2}{NR}\right) W
             \le h(x_0)+\log\sqrt2+\frac N2\mathcal D_M .
$$
The coefficient exceeds $.29$. By (5) and (6) we get
$$
             .29(L/2-2B-41)\le L/12+B/4+2+8(8B+150),
$$
contrary to $L\ge1100B+20000$. This proves (1).

## Proof for the quadratic shape

Put $H=\|f\|_1$. We have $a,b,c,d\in\mathbb Z$ by reading the
coefficient of $T^2$ and using primitivity of $j$. Each has
modulus at most $H$, and $ad\ne0$ by irreducibility and the
bidegree. Since $100(x^2+31)=k^2 j(y)$, we have
$$
 a k^2+b k z+c z^2=-100d,\qquad
 w=2ak+bz,\qquad w^2=(b^2-4ac)z^2-400ad .
$$
If $b^2\ne4ac$, this gives the required quadratic in (1).

Otherwise $w^2=-400ad$ and $|w|\le20H$. Substituting
$k=(w-bz)/(2a)$ into $X^2=F(k,z)$ gives $(20aX)^2=Q(z)$ with
$$
 \begin{aligned}
 Q(Z)={}&(65975Z^2-3100)(w-bZ)^2
           +372000(2a)Z^3(w-bZ)\\
       &-2214144(2a)^2 Z^4 .
 \end{aligned}
$$
The leading coefficient is nonzero since
$65975t^2+372000t-2214144$ has no rational root. The constant
term is strictly negative, and $Q(z)>0$ since $X\ne0$. Hence
some root has odd multiplicity. In either case the polynomial
has coefficient sum below $10^8 H^2$. Applying (1) gives (2).

The [checks](../checks/ray24/spectra_agent_shape_square.py) verify
the two reductions, the height and ramification budgets, and the
interval inequalities with rational arithmetic.
