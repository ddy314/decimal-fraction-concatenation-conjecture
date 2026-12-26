# A finite-place test for the rank-two exception

An [unconditional alternative](a2-ray24-graph-height.md) uses
the ideal class of a product of primes over 2 and 5 in the field
of the quadratic. It gives a weaker uniform bound and a power
saving when that field is fixed and quadratic.

This argument uses **Theorem 10.2** of OpenAI,
[*Absolute spectral height inequalities on the projective line*](https://raw.githubusercontent.com/openai/math/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf),
December 14, 2026, pp. 194–196, together with its local definitions.
The numerical application and the choices of covering functions below
are separate from the manuscript. We state the result conditional on
that theorem. In particular the elementary [intersection bound](a2-ray24-intersection.md)
does not depend on this file.

Write $l=e\log 10>4600000$, $z=10^e$. All heights $h$ below use
absolute logarithmic maximum norms, including $h(a)=h([a:1])$.
Use $n_v=[E_v:\mathbb Q_p]/[E:\mathbb Q]$ at finite places of a number
field $E$, $\nu_v(p)=\log p$ and $\mathcal D_E=\log|\mathrm{disc}(E)|/[E:\mathbb Q]$.

**Claim.** In the [rank-two graph](a2-ray24-intersection.md#the-bottom-two-ranks)
with $K\le z^{1/50}$ one has
$$
                        H'>z^{1/4000}.                         \tag{8}
$$
In particular even the identity (6) cannot occur at smaller height.
The proof uses two facts about the same primitive pair $A$. A binary
quartic takes a fixed nonzero value on it, and a quadratic takes a small
multiple of $10^e$. The former controls ramification while the latter
gives a large contact at 2 and 5. Taking a sixth root lowers the
height and keeps a contact with the set of sixth roots of unity.

## 1. A numerical consequence of the spectral inequality

Let $E/\mathbb Q$ be finite Galois containing $\mu_{6}$, and take
$x\in E$ with $x^{6}\ne1$. For each $v\mid 10$ select
$\zeta_v\in\mu_{6}$ maximizing $\nu_v(x-\zeta_v)$ and put
$$
 w_v=\max(0,\nu_v(x-\zeta_v)-8\log p),\qquad
 W=\sum_{v\mid10} n_v w_v.
$$
The following three bounds
$$
 h(x)\le .09l,\qquad W\ge .49l,\qquad \mathcal D_E\le .011l       \tag{9}
$$
are incompatible on Theorem 10.2.

**Choice of data.** Use standard Euclidean metrics. For $v\mid10$ the
first flag row is $(\zeta_v,1)$, completed by $(1,0)$, of weights
$w_v/2,-w_v/2$. Set the weights elsewhere to zero. Put $N=8$,
$I=[2/3,4/3)$ and $R=\int_I du/u^2=3/4$. With $G=\mathrm{Gal}(E/\mathbb Q)$
take order $N$ on $I$ for $g\in G_0=\mathrm{Gal}(E/\mathbb Q(\mu_{6}))$
and zero otherwise. There are $|G|/2$ active labels. The stability line
is $g^{-1}[x:1]$, so every evaluated line is $[x:1]$. At every active
label the evaluated flag is the same as the flag since $g$ fixes
$\zeta_v$. The flag mass on any one root of unity is at most
$h(x)+\log 2$ by the product formula for $x-\zeta$. The total mark
mass is $NR/2=3$. Thus (9) gives stability even if all marks are
counted on one line.

Use the orders themselves as envelopes in (10.3) of the manuscript.
Every product of two complex conjugations fixes $\mu_{6}$, and a
single conjugation exchanges active and inactive labels. Use a separate
class at each active label. There is no reflected contribution and the
single-interval term of (2.3) divided by $2|G|$ is
$$
 \frac{N^2 R}{8}(2\log 2-\Gamma_0),\qquad
 \Gamma_0=\gamma+\log(2\pi).
$$
This also follows from (10.14) with the coefficient field
$\mathbb Q(\mu_{6})$ and only its identity embedding active. We use
the local rings over the full $E$ to bound the layers.

**Local lower bound.** No two distinct frequencies in $I$ have ratio
a power of any prime $p$. There can still be contacts between labels
at the same frequency. By (6.3) the sum of these contacts at a fixed
label, over all other labels on the same component, is $p^{-s}\delta_v$
for frequency $u=p^s u_0$, $1\le u_0<p$, where
$\delta_v=\nu_v(\mathfrak D_{E_v/\mathbb Q_p})$. This is the different
formula for a uniformizer over the maximal unramified subfield.
Restricting the other labels to $G_0$ only decreases this sum. In
(10.2) the scalar contacts are unordered and have coefficient $1/2$.
Together with the separate different term their total cost, after
division by $|G|$, is at most $N^2 R\delta_v/4$.

At a zero weight place every isolated pivot is nonnegative. Indeed the
primitive row on the active component has coefficients in its local
integer ring, included in $S_E$ of §6.2. Requiring earlier readings to
vanish at that slot gives divisibility by the corresponding power of
$\xi_\tau$ in this ring. Requiring other slots to vanish can only raise
the minimum.

At a positive weight place write $t=x-\zeta_v$ in the evaluated flag
basis. In the component for label $g$ use the local coefficient
$g^{-1}t$ in the second tensor factor. It is divisible there by $p^k$
with $k=\lfloor\nu_v(t)/\log p\rfloor$. For layer $0\le j<N$ expand
$p^k=(\langle p\rangle_s+\xi_s)^k$, where the bracket has valuation
$\log p$ under the evaluation at $s$. Since $\xi_s$ lies in
$(\xi_\tau)$, modulo $\xi_\tau^{j+1}$ every surviving term contains
a bracket of valuation at least $(k-j)\log p$. After the shifts the
two entries of the row therefore have a common bracket factor of
evaluated valuation at least
$$
 \min\{uw_v/2,(k-j)\log p-uw_v/2\}
 \ \ge\ w_v\min\{u/2,1-u/2\}.
$$
To divide by $\xi_\tau^j$ on the preceding kernel, first factor out this
bracket modulo $\xi_\tau^{j+1}$. Its evaluation is nonzero, so successively
reducing modulo $\xi_\tau$ shows the remaining integral sum is divisible
by $\xi_\tau^j$. This proves the pivot bound, first for shifts in the
value group and then by continuity. The factors $p^{-s}$ turn
$dR(u_0)$ into $dR(u)$.

Set $J=\int_I\min\{u/2,1-u/2\}\,du/u^2=1/4+\log(9/8)/2$.
The preceding estimates, (10.2), (10.5) and
$\sum n_v\delta_v=\mathcal D_E$ give, after multiplying by $2/(NR)$,
$$
 \left(\frac JR-\frac{2\log\sqrt2}{NR}\right)W
 \le h(x)+\log\sqrt2+\frac N2\mathcal D_E
        +\frac N4(2\log2-\Gamma_0).                              \tag{10}
$$
The coefficient on the left exceeds $.29$. Under (9) this gives
a left side above $.142l$ and a right side below $.135l$.
More generally (10) applies whenever the chosen masses are stable.
This argument uses only one interval and charges all same-frequency
ramification, including that of the cover.

For any $t=x^6\ne0,1$ at a place over 10,
$$
 \nu_v(x-\zeta_v)\ge\nu_v(t-1)-\nu_v(6).                       \tag{11}
$$
Every other term in the factorization of $x^6-1$ has valuation at
most $\nu_v(\zeta_v-\zeta)$ by maximality and the ultrametric inequality.
The product of these five root differences has valuation $\nu_v(6)$.

## 2. Three marked directions on the parameter line

Suppose (8) fails. In fact the following argument only needs the
common coefficient and denominator bound $T\le z^{1/4000}$ in the
graph equations. Put $b=\log(10^5 T)<.000253l$. The rational root
bound excludes a nonzero quartic $Q$ in the
[intersection proof](a2-ray24-intersection.md#the-bottom-two-ranks).
Thus
$$
 F(A)=Dz,\qquad f(A)=c,\qquad f=\det L,\quad c=496D^2,
 \qquad D[vv^t,L(v)]=4F(v)^2.                                  \tag{12}
$$
Here $1\le D\le T$, $|F|_\infty\le T$, $|f|_\infty\le 6T^2$,
and $.47l<h([A_1:A_2])\le .52l$.

For a form $H$ and a pair $a$ define
$$
 d_v(H,a)=\nu_v(H(a))-\min_i\nu_v(H_i)
                     -(\deg H)\min_j\nu_v(a_j).
$$
This nonnegative number adds on products by the nonarchimedean
Gauss norm. For a linear factor with zero $B$ it is the projective
contact $\rho_v([a],B)$, given by the valuation of the determinant
of the two pairs after local normalization. Use a splitting field,
with the same normalized sums after any extension. By primitivity
$$
 \sum_{v\mid10} n_v d_v(F,A)\ge l-b,\qquad
 \sum_{v\text{ finite}} n_v d_v(f,A)\le \log c\le 2b.
$$
In particular some zero $B$ of $F$ contributes at least $(l-b)/2$
and is not a zero of $f$.

There must be two more distinct geometric zeros of $Ff$. Otherwise
$f$ has a unique zero, rational by Galois invariance, and $B$ also
is rational. Then $f$ is a positive multiple of the fourth power of
a rational linear form, since $f(A)>0$. But at $B$ the last identity
of (12) gives an isotropic vector for the symmetric matrix $L(B)$ of
positive determinant. This is impossible over the reals.

Choose two such further zeros $B_1,B_2$. The sum of the heights of
$B,B_1,B_2$ is at most $3b$. Indeed the sum over the zeros of an
integral binary form with multiplicities is bounded by the log
Euclidean coefficient norm, by the Mahler measure bound with a
possible factor at infinity removed. Take the cross-ratio map $m$
sending $B,B_1,B_2$ to $1,0,\infty$, respectively, and let $t=m(A)$.
Then $t\ne0,1,\infty$ and the projective matrix height of $m$ is
at most $7b$ by the determinant formula. In particular
$h(t)\le .52l+7b+\log2$. At finite places $m$ can decrease contact
by at most $\nu_v(\det m)-2\min_{ij}\nu_v(m_{ij})$, by applying
the determinant identity to the inverse. The sum of these losses
is at most $2h(m)+\log 2$ by the product formula. Hence for $x^6=t$
$$
 h(x)<.09l,\qquad W\ge (l-b)/2-15b-\log6-8\log10>.49l
$$
by (11).

## 3. The ramification bound

Let $E$ contain the splitting field of $Ff$, $\mu_6$ and the sixth
roots of all conjugates of $t$, taking the resulting Galois extension.
Form the primitive squarefree part $J_0$ of $(Ff)(X,1)$.
Its coefficients are at most $2^6\sqrt{15}\cdot6T^3<10^4 T^3$
by the Mahler measure bound for factors. In degree at most six
the Sylvester determinant for $J_0,J_0'$ has absolute value at most
$11!(6\cdot 10^4 T^3)^{11}<\exp(34b)$.

Outside primes dividing
$$
                30\,c D\,a_F a_f\,\mathrm{disc}(J_0),
$$
where $a_F,a_f$ are leading nonzero coefficients after removing
powers of $Y$, all finite slopes are integral and distinct slopes
have distinct reductions. The splitting field is unramified by
simple-root lifting. The given point avoids all these directions
on reduction by (12), including infinity if it is marked. The cross
ratio and all its conjugates are units there. Adjoining the sixth
roots gives unramified extensions as well. The log radical of the
displayed product is at most $41b$.

The splitting field has degree at most $2\cdot24$, and there are
at most $48$ conjugates of $t$. At a ramified prime of index $e_p$
the different exponent is at most $e_p-1+e_p v_p(e_p)$, by the
derivative of an Eisenstein polynomial over the maximal unramified
subfield. Thus
$$
 \mathcal D_E\le 41b+\log(2\cdot48\cdot 6^{48})<.011l .
$$
All of (9) holds, proving the contradiction. The
[arithmetic check](../checks/ray24/kummer.py) verifies the margins.
It does not verify the spectral theorem or replace the number-field
arguments above.
