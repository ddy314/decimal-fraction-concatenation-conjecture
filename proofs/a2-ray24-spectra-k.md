# A seven-dimensional spectral bound on the prime powers of k

Let $z=10^E$, $L=\log z>4600000$. Assume Theorem 2.1 and the
local rules of Wenxuan Chen,
[*Spectral height inequalities in arbitrary rank*, v1, §§2–3](https://hexagonmath.org/pdf/2612.02852v1#page=3).
The [posting](https://hexagonmath.org/2612.02852v1) records no
human verification. The following result is conditional on that
input.

**Theorem.** For every [legal solution](a2-ray24.md#joint-count)
on every branch, writing $p^e\parallel k$ for exact divisibility,
$$
 \boxed{\displaystyle
  \sum_{p^e\parallel k}\min(1,e/31)\log p > L/1000.}         \tag{1}
$$
In particular $\prod_{p^e\parallel k}p^{\min(e,31)}>z^{31/1000}$.
A refinement using the local length rules of the absolute spectral
height preprint gives
$$
 \boxed{\displaystyle
  \sum_{p^e\parallel k}\min(1,e/23)\log p > L/750,
  \qquad \operatorname{rad}(k)>z^{1/750}.}                    \tag{1a}
$$
These are restrictions on a single solution. We also show that
the same comparison cannot exclude squarefree $k$, even with
exact local volumes. The [companion estimate](#the-other-factor-in-the-joint-count)
concerns primes of the quadratic factor $J_0$ and uses the
projective-line preprint alone. The [quadratic comparison](a2-ray24-spectra-mixed.md)
keeps exact multiplicities. With [odd Padé contacts](a2-ray24-spectra-mixed-pade.md)
it gives a lower bound $z^{.39}$ for the product of the good primes
of multiplicity one through eleven. A [limit for fixed covers](a2-ray24-spectra-mixed-limit.md)
explains why weighting only the decimal primes still allows squarefree
$J_0$ in this family.

The construction uses two pairs of finite flags and no auxiliary
frequency interval. At the primes of $z$ we use $X$ close to
$\pm\sqrt{-31}\,k$. At primes of $k$ the conic gives a second
expansion through the term linear in $k$. The scaling below makes
every flag matrix integral with entries $0,\pm1$. The exact
stability and height calculations and the final numerical
inequalities are in the [verifier](../checks/ray24/spectra_agent_k.py).

## The four flags

Let $K=\mathbb Q(i,s)$ with $i^2=-1$, $s^2=-31$. Put
$$
 c=744/5,\qquad d=-25/2,\qquad a=d/c,\qquad D=14880 .
$$
Use the integral row
$$
 Y=D\big(s k z,\ a s k^2,\ i c z^3,\ i d k z^2,\ i a d k^2 z,
                 \ Xz,\ a X k\big).
$$
For each sign $\sigma$ let $F$ be the identity with the last
two rows replaced as follows, using one-based indices.
$$
\begin{array}{c|cc|c}
 &F_6& F_7& b\\ \hline
 z & e_6-\sigma e_1 & e_7-\sigma e_2 &(1,0,3,2,1,3,2)\\
 k & e_6-\sigma(e_3+e_4) & e_7-\sigma(e_4+e_5)&(1,2,0,1,2,2,3)
\end{array}
$$
At $p\mid z$ choose the sign of $s$ so that $X-\sigma s k$
has orders at least $2E-3,2E$ at 2 and 5, respectively. This follows
from $X^2+31k^2$ divisible by $(z/2)^2$ and $k$ a unit there.
At $p^e\parallel k$ the sign of $i$ can be chosen so that
$$
           X\equiv\sigma i(cz^2+d k z)\pmod{p^{2e}}.
$$
Indeed $2cd=-3720$ and the conic gives
$$
       X^2+(cz^2+d k z)^2=k^2((2639/4+d^2)z^2-31).
$$
All primes of $k$ are $1\bmod4$, away from 5 and 31, so $2X$
and $c z$ are units there. In both families the signs occur with
equal total local weights over each prime, by the involution
changing the corresponding square root. Since $ac=d$, the
coordinates of $F Y^t$ have valuation at least
$b_j E\log p$ for $p\mid z$ and $b_j e\log p$ for
$p^e\parallel k$, allowing a loss of $3\log2$ at 2.

Use the row flags of $F^{-t}$, ordering the rows by increasing
$b_j$. Set the weights to $(B-b_j)l_p$ with
$$
 (B,l_p)=\begin{cases}
 (12/7,E\log p)&p\mid z,\\
 (11/7,e\log p\cdot L/\log k)&p^e\parallel k.
 \end{cases}
$$
They vanish at other primes. Thus each family has total scale $L$,
and the prescribed contacts reach the indicated orders since $k>z$.

## Strict stability and the two height costs

For each of the four flags write $V_j(F)$ for the span of the
forms with $b\ge j$. For every subspace $U$ of the form space
of dimension $1\le m\le6$,
$$
       \tfrac12\sum_F\sum_{j=1}^3\dim(U\cap V_j(F))
          \le 23m/7-1/14 .                                   \tag{2}
$$
Here is the full certificate criterion. Use the integer matrix $A$
in the verifier, with $\det A\ne0$. For each $F,j$ write $N$ for
the submatrix of $FA$ of rows of order at least $j$. Compute
$$
       S=\tfrac12\sum_{F,j} N^t(NN^t)^{-1}N-\tfrac{23}7 I .
$$
The largest absolute row sum of $S$ is less than $1/100$.
After embedding in $\mathbb C$ the trace of the orthogonal projection
onto $UA$ times each summand projection dominates the intersection
dimension. This follows by taking an orthonormal basis starting
in the intersection. Therefore the left side of (2) is smaller
than $23m/7+6/100$. It is half integral and $23m/7$ has distance
at least $1/14$ from every half integer. This proves (2).

For any row subspace $W$ with annihilator $U$ the finite mass of
$W$ is $L$ times the difference of the left side of (2) and $23m/7$.
Indeed the codimension in $W$ of the intersection with the flag
prefix of orders below $j$ equals
$\dim V_j(F)-\dim(U\cap V_j(F))$. Summing this identity gives the
formula. Adding line layers of normalized total mass below $L/14$
preserves stability, even if all of them lie in $W$.

At every embedding take the row norm $\|xH^{-1}\|_2$ with
$$
              H=\operatorname{diag}(2,4,1,1,2,2,3)/2.
$$
The archimedean log norm of $Y$ less one seventh of the full
log volume is at most $3L+20$, by $k<6z$, $|X|<139z^2$ and
$\det H=3/4$. We use this archimedean cost together with the
local volumes before saturation. Indeed in Chen (2.3)–(2.4) the
finite height correction of each slot line then cancels with $U_v$.

For each flag take the three tail submatrices $M$ of $F$ at
$j=1,2,3$ and let $P_F$ be the product of
$\det((MH)(MH)^t)$ over these tails. All tail wedges are
primitive since $F$ is unimodular. The prefix of the dual basis
below $j$ has height
$\tfrac12\log\det((MH)(MH)^t)-\log\det H$
by complementary minors. Summing with the weight jumps, the
finite flag cost divided by $L$ is
$$
        \tfrac12\log(P_z P_k)-\tfrac{23}7\log\det H < 5/2,    \tag{3}
$$
where the two signs give identical products. Both the integer
matrix for (2) and the diagonal metric for (3) are fixed.

## Marks and local estimates

Use all four labels $g$, with mark $K g^{-1}Y$ before evaluation.
At a frequency $u$ put $x=1/u$. For $0\le j<8$ the two rows
of the table below give the layer counts $q$ to the left and right
of $x=1$. Each piece has length $1/84$ in $x$. More precisely,
$j/84<|x-1|<(j+1)/84$. Use zero orders elsewhere.
$$
\begin{array}{c|rrrrrrrr}
 j&0&1&2&3&4&5&6&7\\ \hline
 x<1&270&237&203&168&133&96&59&20\\
 x>1&267&229&191&155&119&84&50&17
\end{array}
$$
Write
$$
 Q=\int q\,dx=383/14,\qquad
 P=\int\binom q2 dx=7772/3,\qquad
 J=\int q\big((23/7)u-6(u-1)_+-3\big)\,dx > 5.192.            \tag{4}
$$
The integral for $J$ uses $3-19/(7x)$ to the left and
$23/(7x)-3$ to the right. The verifier bounds the logarithms by
rational series. The normalized line mass is $Q<L/14$.

At every place the evaluated row is $Y$, since the flag matrices
are rational. At layer $h=0,\ldots,q-1$ a lower bound for the
isolated pivot at a weighted prime, before frequency discount, is
$$
    (Bu-3(u-1)_+)l_p-3\log2\,\mathbf1_{p=2}
       -\begin{cases}
               h\log p & p\mid z,\\
               \min(h,3e)\log p &p^e\parallel k .
         \end{cases}                                         \tag{5}
$$
For completeness, on the coefficient component of the slot,
an entry at order $b$ has an integral factor $p^m$ with
$m=b e$ at primes of $k$, or $m=\max(0,bE-3\mathbf1_{p=2})$
at primes of $z$. Expand $p^m$ as a power of the sum of the
bracket for $p$ and its difference from $p$. This difference is
in the slot kernel. Modulo the $(h+1)$st kernel power every
surviving term retains at least $(m-h)_+$ bracket factors.
Thus after shifting the retained valuation is at least
$u(B-b)l_p+(m-h)_+\log p$. Take out a common bracket at the
minimum over all coordinates, using the divisibility of brackets.
Its evaluation is nonzero, so successive reduction modulo the
kernel shows that the integral remainder on the preceding kernel
is divisible by the $h$th kernel power. This gives (5) by
$0\le b\le3$, first for shifts in the value group and then by
continuity. Other requests can only raise the pivot. At unweighted
places the integral row gives nonnegative pivots.

After discount the measure in (5) is $du/u^2=|dx|$.
At $p^e\parallel k$ the total loss from the last term of (5)
is at most
$$
        \min(P,3eQ)\log p \le P\min(1,e/31)\log p,
$$
since $93Q<P$. This charges each prime once, allowing each
layer to lose at most its index or the entire contact, whichever
is smaller. The analogous total for $z$ is at most $P\log10$.

## Remaining costs and conclusion

Distinct frequencies cannot have ratio a nontrivial prime power.
At one frequency the sum of contacts of one label with the others
on its component equals the discounted local log different
$\delta_v$ by the different formula (6.3) of
[*Absolute spectral height inequalities*](https://raw.githubusercontent.com/openai/math/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf).
In Chen (2.4) the mean order is $q/7$ and the squared centered
norm is $6q^2/7$. Thus the unordered contact subtraction and
different together cost at most
$\tfrac12\sum_v n_v\delta_v\int q^2 dx$ after division by four.
The product basis of $\mathbb Z[i]$ and
$\mathbb Z[(1+s)/2]$ has discriminant $124^2$, so this cost
is below $5\cdot270 Q$.

Use one class per label for the marked pieces and the envelope
$q$ at every label. Equal-label pairs in the archimedean form
have nonpositive contribution. The diagonal coefficient divided
by the length of each reciprocal piece is at most
$1+\log92<6$ by the formula for $t\log t$ in (2.5).
Each label has only its conjugate as a reflected partner.
There $x+y\ge 2\cdot19/21$ and the full reciprocal support
has length $4/21$, so the reflected contribution divided by
four is at most $270 Q$. In total the normalized archimedean
cost is at most $7\cdot270 Q$.

Apply Chen (2.6), divide by four and use (3)–(5).
Writing $T$ for the sum in (1) gives
$$
      (J-5/2)L\le PT+
       3P+(3+5\cdot270+7\cdot270+20)Q .
$$
The terms following $PT$ sum to less than $L/40$. Since
$5.192-5/2-1/40>P/1000$, this proves (1).

## Counting four input groups at a prime of k

We sharpen the loss $P$ at each prime of $k$. Use the unramified
component and the additive length conventions of the
[tame layer calculation](a2-ray24-layers.md#a-local-estimate),
from §§6 and 10 of the absolute spectral height manuscript.
The other labels are on separate components at these primes.
Transport the slot to $\theta$ by Frobenius, use units of $\log p$
for valuations and put
$$
 R_q=\mathcal A/(\xi^q),\qquad B_q=R_q[\xi/p]\subset R_q[1/p],
 \qquad \xi=p-\langle p\rangle .
$$
Here $\mathcal A$ is the Witt ring used there. Subtract the common
shift $(Bu-3(u-1)_+)l_p$ from (5). Each shifted entry now belongs
to $B_q$. Indeed the factor $p^{be}$ is a bracket of valuation
$be$ times $(1-\xi/p)^{-be}$, and after translation its net
bracket valuation is nonnegative by (5) at layer zero. This works
first for shifts in the value group.

The entries with a fixed order $b$ have identical shifts.
Among their unshifted coefficients take one of least valuation.
Every other coefficient in the group is an integral unramified
multiple of it, so that ratio belongs to the unramified Witt
constants. Thus the image module is
$M=\sum_{b=0}^3 v_b R_q$ with $v_b\in B_q$. A zero group, if
present, may be omitted. This reduction costs no length.

For clarity let $d$ denote length relative to $R_q$, so the
translated pivot sum is $-d(M)$. One may take a common lower
cutoff $p^N R_q$ for all the full lattices here. Indeed any
nonzero generator of $M$ is invertible after inverting $p$.
The layers of $B_q$ have exponents $-j$ at $j=0,\ldots,q-1$.
For $h=\lfloor q/4\rfloor$ the contribution of each generator
modulo $p^h B_q$ is at most $\sum_j(h-j)_+$ in length, since
$p^{(h-j)_+}\xi^j R_q$ maps into $p^h B_q$. Consequently
$$
 d(M)\le d(M+p^h B_q)
 \le \sum_{j=0}^{q-1}\big((j-h)_++3(h-j)_+\big).
$$
This uses the same layer filtration and additivity as in the
two-input calculation. Continuity gives the real shifts.
Integrating the last expression for the orders in (4) gives
$P_4=164069/84$. Taking the better of this bound and the cap
$3eQ$ replaces $PT$ in the last global inequality by
$$
 P_4\sum_{p^e\parallel k}\min(1,e/23)\log p
$$
since $69Q<P_4$. Now $5.192-5/2-1/40>P_4/750$, proving (1a).

## A converse for the same comparison

Put $D_k=\sum_{p^e\parallel k,\ p\nmid e}\log p$.
If $D_k\ge .29 L$, the right side of Chen (2.6) exceeds its
left side for these data. More generally keep the same flags,
metric and marks $K g^{-1}Y$, but take arbitrary orders
$0\le q_g(u)\le L/300$ on any common interval of endpoint ratio
at most two. The same conclusion holds, for every choice of
classes and envelopes. This explains the gap for squarefree $k$.
This direction needs only the local rules.

At a prime of $k$, use entries 3 and 4 for $u\le1$, and
entries 4 and 5 for $u>1$. The ratio of the latter entry to
the former is always $a k/z$ of order $e$. Both are unmodified
rows in the $k$-frame. Put $x'=u l_p/\log p$. In units of
$\log p$, relative to the shifted first entry of the pair, every
layer has pivot at most zero. For $p\nmid e$ every layer after
the first has pivot at most $-1+(e-x')_+$, by the
[two-column calculation](a2-ray24-spectra-shift.md#the-missing-volume).
The first entry of the pair costs $Bu l_p$ for $u\le1$ and
$Bu l_p+(e-x')\log p$ for $u>1$.
Summing over the primes of $k$ uses
$\sum (e-x')\log p=\log k-u L$ and $\log k-L<2$.
At 2 and 5 take entry 2 for $u\le1$ and entry 3 otherwise.
At all other primes take entry 2. The extra cost from fixed
coefficients is at most $\log|Das|+\log(Dc)$ per layer.

At the ramified primes process the labels in any order and
multiply each test column by all preceding parameters from
other labels with their multiplicities. This increases the
upper bound by at most the sum of unordered scalar contacts
of the orders. The scalar subtraction in (2.4) pays one seventh
of this sum. For the rest use $2q_gq_{g'}\le q_g^2+q_{g'}^2$
and the same different formula as above. The different subtraction
covers the result exactly when all orders agree, and suffices
in general. Thus, before the common finite correction, the total
local gain is bounded above by the integral, with normalized
label weights, of the following expression for $q=q_g(u)>0$
$$
 q\big((23u/7-4(u-1)_+)L+100\big)
          -(q-1)\big(D_k-(1-u)_+L\big).
$$
The expression is largest at $u=1$. The centered archimedean
log norm is at least $3L$ from entry 3. The flag cost is greater
than $2L$ by the exact products in (3). Reflected terms between
different labels are nonnegative. Indeed different labels have
distinct marks, by the independent signs of $s$ and $i$ and the
nonzero rational entries of $Y$. Thus they cannot share a class.
At one label use a single class to bound the form below, and
apply the
[square-difference formula](a2-ray24-spectra-pivots.md#the-large-order-estimate)
on a reciprocal interval of endpoint ratio two containing the
support. Its diagonal potential is at least
$-2.416/2+(\log8)/4>-.7$. Hence one may charge at most
$.7q^2$ per frequency to the negative archimedean term.

On $u\le4/5$ even discarding the saving from $D_k$ leaves
a strictly positive deficit per layer, since
$(23/7)(4/5)+1/5+.7/300+100/L<3$. At $u>4/5$ bound the
local gain by its value at one. After the archimedean charge
the deficit at each active slot is at least
$$
 q\left(D_k-2L/7-100-.7 L/300\right)-D_k\ge -D_k .
$$
The normalized mass of this frequency set counted without orders
is at most $5/4$, and $D_k\le\log k<L+2$. Thus the flag cost
alone absorbs the loss, proving strict positivity.

The remaining challenge is to exploit contacts at these primes
without paying this repeated loss, or to find a different set of
flags. Neither (1) nor (1a) gives an upper bound on $E$.

## The other factor in the joint count

There is a complementary bound for the primes of
$25J_0=65975 k^2+372000 k z-2214144 z^2$ in the
[joint count](a2-ray24.md#joint-count). This uses only the inputs of
the [twelfth-root comparison](a2-ray24-layers.md#a-comparison-for-twelfth-roots).
On those inputs one has
$$
 \sum_{\substack{p^e\parallel J_0,\ 12\nmid e\\
                    p\ge13,\ p\notin\{13,17,29,31\}}}
            \log p>L/4 .                                     \tag{6}
$$
In particular the primes counted here and those in (1a) are disjoint
since $\gcd(k,J_0)=1$.

Put $A=2\cdot65975k+372000z$, $B=119040\sqrt{51}\,z$.
Then $A^2-B^2=100\cdot65975 J_0$. Take
$x^{12}=t=(A+B)/(A-B)$ in $\mathbb Q(\sqrt{51},\mu_{12},x)$.
This is Galois of degree at most 96 since the conjugate ratio is
$t^{-1}$. The two algebraic integers $A\pm B$ have modulus
less than $3000000z$ at both embeddings, so $h(x)<(L+15)/12$.
At 2 and 5 the orders of $A$ are 1 and 2, respectively. Those
of $t-1$ are $E+8$ and $E-1$. The closest twelfth root loses
at most $\nu_v(12)$ from that contact. With the prescribed
$3\log p$ margin the resulting $W$ exceeds $L-10$.

At a prime $p\ge13$ outside the four exceptions, the quadratic
field is unramified and $A+B,A-B$ cannot both vanish modulo
a place over $p$. Consequently the local order of $t$ is either
zero or $\pm v_p(J_0)$. When this is divisible by 12 the radical
extension is unramified locally, by lifting roots of units.
Otherwise the ramification is tame of type B. At 13, 29 and 31
the quadratic field is also unramified, so any ramification is
of type B. At 17 the ratio is a unit by conjugation at the single
quadratic place, and the ramification index is at most two,
of type A. Hence if $S$ denotes the sum in (6), formula (2)
of the twelfth-root comparison implies
$$
 (J-\log2)(L-10)\le R(L+15)/12+
      (11R_2/12+R_3)(S+13)+10000 ,
$$
using its own $J,R$ and $\log(13\cdot17\cdot29\cdot31)<13$.
The rational check in the verifier gives (6).
