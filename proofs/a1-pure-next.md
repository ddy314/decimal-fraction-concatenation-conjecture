# A1. The first depth above equal word depth

<a id="result"></a>

## 1. Separation from a short divisor

Use the [pure equal prefixes](a1-pure-norm.md#result),
$b_1=b_2=10^e$, $b_3=10^{e+\delta}j$, $e\ge1$,
$\gcd(j,10)=1$, $L=e+\mathrm{digits}(j)$. Assume
[the height inequality (V)](window-torus.md#scope). For some
absolute $\epsilon>0$, outside a finite set of lifts,
$$
 \boxed{\delta=g+1\quad\Longrightarrow\quad
        (1+\epsilon)e\le L\le(2-\epsilon)e .} \tag{1}
$$
In particular each bounded $j$ gives finiteness in this family.
On any [fixed arithmetic ray](a1-pure-rays.md#result) with a
prescribed polynomial divisor and $\delta=g+1$, the exclusion
of $\ell=\lim L/e=1$ holds **unconditionally**. The bounds
are ineffective.

We also prove that the reduced denominator of $\ell$ is odd
for **all** the pure polynomial identities, with no parity
condition on $e$ or on the degrees. In this section and below
we work on the subsequence or set in the ultrafilter giving
the identities. For $\delta=g+1$ we show
$$
 \boxed{\begin{gathered}
     R=L-\ell(e+1)=0,\qquad k\le\kappa(e+1),\\
     e\ \text{odd or the reduced numerator of }\ell
                   \text{ even}.
 \end{gathered}} \tag{2}
$$
Here $\kappa=\lim k/e$. The [binomial cofactor and crossing
argument](a1-pure-binomial.md#result) excludes the alternative $R=1$.
The [zero-displacement test](a1-pure-zero.md#result)
then gives finiteness for even $e$. The [ordinary](a1-pure-ordinary.md#result) and
[split](a1-pure-split.md#finish) divisor arguments complete
the proof of finiteness for odd $e$ as well.

<a id="odd"></a>

## 2. The denominator of the slope

Use the [one-variable data](a1-pure-inert.md#factor) before
the oddness assumption. In particular
$$
 \begin{gathered}
 M=10^a s^d,\quad Q=1+M,\quad G=10^g,\quad Z=10^k,\quad
 W=10^L,\quad B=MGZ,\qquad j=j_0 J,\quad J(0)=1,\quad J\mid Q,\\
 q=\gcd(a,d)=2^r q_0,\quad q_0\text{ odd},\quad
 A=a/q,\quad D=d/q,\quad T=10^A s^D,\quad M=T^q .
 \end{gathered}
$$
Here the powers denote monomials evaluated at $s=10^b$,
$a=e+1-bd$ and $q\mid e+1$. The degrees of $W$ and $J$
are $l=\ell d$ and $l-d$, respectively.

**Each rational irreducible factor of $Q$ has degree divisible
by $2^r D$.** Indeed, for any root $z$ of $Q$, the number
$(10^A z^D)^{q_0}$ is a primitive $2^{r+1}$-st root of unity.
It generates a subfield of degree $2^r$ inside $\mathbb Q(z)$.
This degree follows from the Eisenstein criterion after
translation by one. This subfield is unramified at 5, since
roots of unity of order prime to 5 lift from finite residue
fields to unramified extensions. In every completion above 5
the valuation of $z$ is $-A/D$ in lowest terms. Thus every
local degree over the subfield is divisible by $D$, by the
ramification index. Summing the local degrees over any one
prime of the subfield gives the assertion.

It follows that the denominator of $\ell$ divides the odd
integer $q_0$. For $\delta=g+1$ we have $L=2\delta$.
Since $\ell(e+1)$ is integral, an odd $R$ requires even
$e$ and odd reduced numerator of $\ell$. For even $R$ the
opposite parity condition in (2) follows.

<a id="boundary"></a>

## 3. Testing the first displacement

Suppose $\delta=g+1$. Here $2g=L-2$ and
$j\equiv1,9\bmod20$ once $g\ge1$ by
[the word comparison](a1.md#a1-k05). We have $g\to\infty$
since $L\ge e+1$. Thus $R\in\{0,1,2\}$ by
[the corrected parity test](a1-pure-norm.md#result).
The constant term of
$$
              \Delta=1+B^2-G^2Q^2-2G^2Qj/W
$$
is $1-j_0/50$ since $W=100G^2$ identically.
The [leading coefficient of the divisor](a1-pure-norm.md#norm)
gives $j_0\ge(1-o(1))10^R$ from the original digit interval.
This excludes $R=2$ by $\Delta(0)\ge0$.

Take $R=1$. By Section 2, $e$ is even, so $q$ is odd and
we have [the factorization](a1-pure-inert.md#factor)
$$
             J=J_*(T),\quad J_*H_*=1+T^q,\qquad
             J_*,H_*\in\mathbb Z[T].
$$
Put $l_0=\ell q$, an odd integer. We have $W=10T^{l_0}$,
$G^2=T^{l_0}/10$ and $H_*$ is nonconstant by $\ell<2$.
Use the dyadic weight $-A/D$ on $s$ so that $v(T)=0$,
$v(G^2)=-1$ and $v(Z)=Z_0=k-\kappa(e+1)$. Then the norm
$$
   \Delta/G^2=1/G^2+(MZ)^2-Q^2-(j_0/5)T^{-l_0}QJ_*
   \tag{3}
$$
satisfies the [full gap test](window-dyadic-norm.md#residue)
if $Z_0\ge1/2$. Indeed the first two terms have valuation
at least one and the last two belong to $\mathbb Q_2(T)$.
The change from $2^A s^D$ to $T=10^A s^D$ is by an odd unit.
The reduction of the last two terms is
$$
                 (1+T^q)^2+T^{-l_0}(1+T^q)J_* .
$$
It has lowest exponent $-l_0$ odd and highest exponent $2q$
even, contradicting (5) of that test.

If $Z_0=0$, then $\kappa q$ is an integer since the reduced
denominator of $\kappa$ divides both $d$ and $e+1$.
Thus $(MZ)^2=T^{2(1+\kappa)q}$, increasing the even highest
exponent and leaving the lowest unchanged. The same test
applies with this monomial included. The [crossing argument](a1-pure-binomial.md#negative)
and [final sign and order tests](a1-pure-binomial.md#finish)
then exclude $R=1$. They use the endpoint exclusion below,
which only needs $Z_0<1/2$ for $R=1$.

For $R=0$ one has $g-\gamma(e+1)=-1$. If $Z_0>0$,
at zero weight on $M$ the weights of $GQ$ and $B$ would
be $-1$ and $Z_0-1$. The [strict sphere inequality
(6)](a1-pure-norm.md#comparison) would give $R>0$.
This proves the remaining bound of (2).

<a id="short"></a>

## 4. The endpoint $\ell=1$

If $\ell=1$, the polynomial $j$ is constant in $s$ since its
degree is zero. Hence $j=j_0$ at each specialization and
$j\le50$ by Section 3. The congruence modulo 20 leaves only
$$
                         1,\ 9,\ 21,\ 29,\ 41,\ 49 .
$$
The first value violates [C05](common.md#c05), since
$1+2j=3\bmod9$. Neither 9 nor 21 divides $Q$, since
$Q\equiv2\bmod3$. For the two-digit values $R=1$ and
$e+1$ is odd. But $10^{14}\equiv-1\bmod29$, so the order
of 10 modulo 29 is divisible by 4, and $10^5\equiv1\bmod41$.
Neither prime can divide $Q$ for this parity.

Finally take $j=49$. In the [real balanced comparison](a1-pure-norm.md#comparison)
we have $\gamma=\ell/2=1/2$ and $Y=g-\gamma(e+1)=-1/2$.
The monomial $B$ is one at a positive real point with
$$
             M=10^{-(Y+Z_0)/(1+\gamma+\kappa)}>1
$$
by (2). There $G^2=M/10$. Consequently
$$
       2\ge G^2 Q^2+2G^2 Qj/W
        =M(1+M)^2/10+49(1+M)/50>2,
$$
a contradiction. This proves the endpoint exclusion.

If the lower bound in (1) failed, a sequence with $e\to\infty$
and $L/e\to1$ would give these identities under (V), using
[the pure reduction](a1-pure-torus.md#rank). Bounded $e$
gives only finitely many lifts by the
[explicit length bounds](a1-balanced-windows.md#pure).
The upper bound was proved in the
[cofactor argument](a1-pure-norm.md#cofactor).
On a prescribed ray with $\delta=g+1$ use
[the homogeneous reduction](a1-pure-rays.md#conclusion)
instead. Its strict inequality holds since $\mu=\gamma>0$
and $\iota\le2\mu$.
