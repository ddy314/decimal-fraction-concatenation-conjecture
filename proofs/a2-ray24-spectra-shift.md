# A strictly stable shifted test and its second layer

Put $z=10^E$, $L=\log z>4600000$, $K=\mathbb Q(s)$, $s^2=-31$.
The [six-form comparison](a2-ray24-spectral-frame.md) needs extra
slots for stability. We give a different construction using
$t=z+1$. There is **no auxiliary slot**. The finite flags alone
are strictly stable in dimension eleven, and at frequency one
the first layer gains $L/11$ over the height of the line, up to
a bounded error. The stability assertion is an exact rank inequality.

We then compute the obstruction to amplifying this first layer.
The arithmetic quantity which enters is
$$
     D(t)=\sum_{p\mid t,\ p\nmid v_p(t)}\log p.
$$
For **any** orders on a frequency interval of endpoint ratio at most
two, at the identity label with Euclidean metrics, the spectral
comparison has positive deficit if $D(t)>.239L$. This latter bound
follows conditionally from the
[twelfth-root comparison](a2-ray24-layers.md#a-comparison-for-twelfth-roots).
Thus even this strictly stable test cannot exclude a solution on those
inputs.

We use the definitions in Wenxuan Chen,
[*Spectral height inequalities in arbitrary rank*, v1, §§2–3](https://hexagonmath.org/pdf/2612.02852v1#page=3),
and the [normalizations](a2-ray24-spectra-pivots.md#a-general-comparison)
with the factor $1/[K:\mathbb Q]$ included. The deficit calculation
uses the local pivot rules. It does not assume Chen's proposed global
inequality for the shifted data.

## Three filtrations

Work first with twelve linear forms, denoted by $K_j,X_j,Z_j$.
Their values on a [candidate](a2-ray24.md#six-frame) are
$$
 \begin{array}{ll}
 K_j=248\cdot2639 k z^j &(0\le j\le4),\\
 X_j=-8\cdot2639 s X z^j &(0\le j\le3),\\
 Z_j=248\cdot14880 z^{3+j} &(0\le j\le2).
 \end{array}
$$
Use their displayed order. At the two places over each of $2,5$
use opposite signs $\sigma$ matching the branch there.
The following lists give bases of forms with the indicated orders
in units of $E\log p$.
$$
 \begin{array}{ll}
 K_j & j,\\
 Z_j & j+3,\\
 \sigma X_j-K_j+\frac{2639}{248}(K_{j+2}+Z_j)\quad(0\le j\le2)& j+4,\\
 \sigma X_3-K_3 &5.
 \end{array}                                                     \tag{1}
$$
Indeed the third row evaluates to $-2639 z^j g_{\sigma s}$ where
$g_s=248 k+8sX-z^2(2639k+14880z)$. The last row uses
$248 k+8\sigma sX$ of order at least $2E-O(1)$.
At $p\mid t$ use the list
$$
     B_j^*=\sum_{i=0}^j\binom ji B_i,\qquad
     B=K,X,Z,\qquad \text{order } j                            \tag{2}
$$
in units of $v_p(t)\log p$. This evaluates to $t^j B_0$.

Restrict the form space to the kernel of the functional
$$
 y(K_j)=-2639(-1)^j,\qquad y(X_j)=0,\qquad y(Z_j)=2391(-1)^j.
$$
A basis is $B_j-y(B_j)K_0/y(K_0)$ for every entry except $K_0$.
Let $Y$ be the row of their values. In each list sort by increasing
order, breaking ties by displayed order (in (2) use $K,X,Z$).
Let $f$ be the last form with $y(f)\ne0$. Replace each remaining
form $h$ by $h-y(h)f/y(f)$ and omit $f$. This preserves all prescribed
lower bounds up to fixed constants. For (2) scale the first remaining
form by $2391/2639$. Write $F_+, F_-, F_t$ for the resulting square
matrices, one form per row in the new basis. The lost orders are
$5,5,0$. The order lists are now
$$
 b_0=(0,1,2,3,3,4,4,4,5,5,6),\qquad
 b_t=(0,0,1,1,1,2,2,2,3,3,4).
$$
Their means are $B_0=37/11,B_t=19/11$. All three determinants
have modulus one and $F_t$ is integral.

Use row flags of $F^{-t}$ with weights $(B-b_i)l_p$, taking
$$
 l_p=E\log p\quad(p=2,5),\qquad
 l_p=\frac{L}{\log t}v_p(t)\log p\quad(p\mid t).
$$
Both sets of primes have total scale $L$. Use zero weights elsewhere.
If a rational flag basis is nonintegral locally, choose a unimodular
adapted basis as in Chen §2.1. In the dual this amounts to taking a
basis of the local integral lattice adapted to the tails of $F$.
In particular an integral form in a tail is an integral combination
of that tail in the adapted basis. Its shifted column is available
at that tail's first weight, by multiplying later inputs by brackets
of nonnegative valuation.

The row $Y$ is integral and $\log\|Y\|=5L+O(1)$ at infinity.
Its $K_4$ entry is $248\cdot2639 k(z^4-1)$, so the log norm
is at least $5L$. The finite common factor costs only $O(1)$ as
shown below. The isolated first pivot at frequency one is
$(B_0+B_t)L+O(1)$ after summing the places with their weights.
Indeed each adapted form has its stated lower bound up to a
bounded error, since all basis matrices are fixed and only finitely
many denominators occur. The upper bound follows from the order
zero columns below. Thus the first pivot exceeds the log norm
by $L/11+O(1)$ before charging the heights of the flags.

## Exact stability certificate

For each of the three matrices write $V_j(F)$ for the span of forms
of order at least $j$. For any subspace $U$ of the form space put
$$
 m(U)=\sum_{F} c_F\sum_{j\ge1}\dim(U\cap V_j(F)),\qquad
 (c_+,c_-,c_t)=(1/2,1/2,1).
$$

**Claim.** For every nonzero proper subspace over any extension of
$K$ in $\mathbb C$,
$$
           m(U)\le \frac{56}{11}\dim U-\frac1{22}.             \tag{3}
$$

The [exact verifier](../checks/ray24/spectra_agent_shift.py)
supplies an invertible integer matrix $A$ of size eleven. Right
multiply the coefficient rows by $A$. For each nonempty tail let $N$
be its matrix after multiplication and form the orthogonal projection
$P_j(F)=N^t(NN^t)^{-1}N$. All entries are rational. The certificate
checks
$$
 \max_i\sum_h |S_{ih}|<1/242,\qquad
 S=\sum_F c_F\sum_j P_j(F)-\tfrac{56}{11}I.
$$
This is the entire numerical input to (3). Indeed, for the orthogonal
projection $P$ onto $UA$, $\operatorname{tr}(P P_j(F))$ dominates
the intersection dimension, by starting an orthonormal basis of $UA$
with that intersection. The operator norm of $S$ is bounded by its
maximum absolute row sum. Therefore $m(U)$ exceeds the uncorrected
right side by at most $10/242<1/22$. Since $m(U)$ is half integral
and $56d/11$ is never half integral for $1\le d\le10$, (3) follows.
The change $A$ is used only for this certificate.

For a row subspace $W$ take $U=W^\perp$ under the natural pairing.
The finite mass of $W$ is exactly
$L(m(U)-56\dim U/11)$. Indeed, at level $j$ the codimension
in $W$ of its intersection with the row prefix of order below $j$
is $\dim V_j-\dim(U\cap V_j)$. Sum over $j$ and center.
Consequently the flags alone are strictly stable. Adding layers
of $KY$ of total normalized mass $R\le L/22$ still gives stability,
since the increase in excess mass is at most $10R/11$.

## The missing volume

We bound the local volumes **before** primitive normalization and
use the archimedean log norm of $Y$ in the slot cost. The correction
$U_v$ then cancels as in the [pivot comparison](a2-ray24-spectra-pivots.md).
Suppose only the identity label is active, with arbitrary step
orders $q(u)$ on $[b/2,b]$, $b>0$. There are no contacts between
distinct frequencies apart from endpoints. A pivot here is in
actual frequency units, integrated against $du/(2u^2)$.

* At 2 and 5 the first form of (1) after elimination is integral
  and has valuation $\nu_v(248\cdot2639)$, since $k$ is a unit.
  The last form, multiplied by 248, is integral and has valuation
  at most $6E\log p+\nu_v(248\cdot2639)$. For the latter bound use
  $g_sg_{-s}=z^4((2639k+14880z)^2-1984(744/5)^2)$, whose
  parenthesis has orders $0,-2$ at $2,5$. Both factors are integral.
  Either column works for every layer by multiplying by the current
  kernel generator to the layer index. Together these places cost
  at most $B_0 uL-6(u-1)_+L+\log(248\cdot2639)$ per layer.

* At all other primes choose the least valuation $a_v$ among
  $X_0$, $2639Z_0+2391K_0$ and $tZ_0$ (the last denotes $Z_1^*$).
  These are integral forms in the restricted basis.
  At places away from 10 one has
  $\sum n_v a_v<150$. To see this, put
  $C=248\cdot14880\cdot8\cdot31\cdot2639\cdot248\cdot2639$.
  Modulo valuation $(a_v-\nu_v(C))_+$ we have
  $X=0$, $z=-1$, $2391k=14880$, since $z$ is a unit.
  Substitute into the conic after multiplying by $100\cdot2391^2$.
  Hence $a_v\le\nu_v(CM)$ with
  $$
  M=25(2639-124)14880^2-100\cdot3720\cdot14880\cdot2391
      -4\cdot744^2\cdot2391^2.
  $$
  The verifier checks $0<|CM|<2^{150}$. Away from $10t$ use the
  chosen form at every layer. At $p\mid t$ the same gives the
  bound $a_v+B_t u l_p$.

* At $p\mid t$ with $p\ge13$, $p\ne31$, write $e_p=v_p(t)$.
  Each chosen form $h$ has a companion of value $th$ in the
  tail of order at least one. These are $X_1^*$,
  $2639 Z_1^*+2391 K_1^*$ and $Z_2^*$, respectively. They are
  available with shifts $B_t u l_p$ and $(B_t-1)u l_p$ for the
  pair. On this unramified component their values in the
  thickening are in the exact ratio $t$, as all coefficients
  act in the second tensor factor. Subtract the common first
  shift and $a_v$. In units of $\log p$ put $x=u l_p/\log p$.
  For $p\nmid e_p$ the first two isolated pivots of the pair are
  $$
    r=\min(0,e_p-x),\qquad
    \min(0,e_p-1-x,2e_p-2x)-r .
  $$
  Indeed this is Lemma 2.4 of
  [*Absolute spectral height inequalities*](https://raw.githubusercontent.com/openai/math/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf)
  after translation. The discrepancy derivative of $t=p^{e_p}a$
  for a unit $a$ has order $e_p-1$, by expanding
  $(\langle p\rangle+\xi)^{e_p}$ and using the integral discrepancy
  of $a$. In particular the second pivot is at most
  $-1+(e_p-x)_+$. This upper bound applies to **every subsequent
  layer** by multiplying the same kernel input by a power of $\xi$.
  Restricting to the pair gives upper bounds for the full pivots.

Let $D_*(t)$ restrict $D(t)$ to $p\ge13$, $p\ne31$.
In the following bound we can use $D(t)$ itself by absorbing the
omitted primes in the fixed constant. Summing the three estimates,
using $\log t-L<1$, gives a total volume at a frequency with $q>0$
of at most
$$
 q\left(\frac{56}{11}uL-6(u-1)_+L+200\right)
    -(q-1)\big(D(t)-(1-u)_+L\big).                           \tag{4}
$$
Here $150+\log(248\cdot2639)+\log(2\cdot3\cdot5\cdot7\cdot11\cdot31)+1<200$.

## Comparing both sides

Suppose $D(t)>.239L$. Subtract (4) from $5qL$. For $q\ge2$
the result is positive. On $u\le1$ the minimum of this lower
bound occurs at one, as it does on $u\ge1$. At one the saving
per layer is at least $(.239/2-1/11)L-200$.
For $q=1$ a negative contribution is possible only on $[.9,1.2]$,
and its integral in absolute value is less than $L/50$.
The last jump of the flags at 2 and 5 alone costs at least
$L\log\sqrt2$. Indeed its hyperplane has primitive integral
normal with at least two nonzero entries. All remaining flag
heights are nonnegative.

The archimedean form together with the different term is
nonnegative. To check this put $x=1/u$ and rescale its support
to $[1/2,1]$. In the [integral identity](a2-ray24-spectra-pivots.md#the-large-order-estimate)
the square-difference term is nonnegative, and the coefficient of
the square including the different is at least
$-2.416/2+(\log 8)/4+(\log31)/4>0$, before multiplying by
the centered squared norm factor $10/11$. A common class minimizes
the form for these repeated layers. This proves strict positivity
of the deficit for all these orders, even without checking their
stability individually.

## Conditional lower bound for the derivative weight

Take $x^{12}=t$ in $\mathbb Q(\mu_{12},x)$ of degree at most 48.
At 2 and 5 the nearest twelfth root of unity has contact at least
$E\log p-\nu_v(12)$ by the product of the other root differences.
Thus $W>L-10$ with the margin in
[formula (2)](a2-ray24-layers.md#a-comparison-for-twelfth-roots),
and $h(x)\le (L+1)/12$. At $p\ge13$ units are unramified by
Hensel lifting, and at primes dividing $t$ any ramification is
tame of type B. Consequently on that formula's preprint inputs
$$
 (J-\log2)(L-10)\le R(L+1)/12+
 (11R_2/12+R_3)\log\operatorname{rad}(t)+10000.
$$
The [rational bounds](../checks/ray24/spectra_agent_shift.py)
give $\log\operatorname{rad}(t)>L/4$.
Primes below 101 cost less than 700. Among the others those with
$p\mid e_p$ cost at most $(L+1)/101$. Hence $D(t)>.239L$.
This last inference is conditional on the stated global comparison.
The stability certificate and the local mechanism (4) are independent
of it. The argument leaves open other families of flags, metrics
and interactions between several slots.
