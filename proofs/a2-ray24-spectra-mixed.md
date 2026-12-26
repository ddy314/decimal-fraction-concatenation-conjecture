# Exact multiplicities in the quadratic factor

In the notation of the [joint count](a2-ray24.md#joint-count), write
$L=\log z>4600000$. For $e\ge1$ put
$$
 D_e=\sum_{\substack{p^e\parallel J_0,\ p>11\\
                         p\notin\{13,17,29,31\}}}\log p.
$$
The following simultaneous necessary conditions use Theorem 10.2 and
Lemma 10.3 of OpenAI,
[*Absolute spectral height inequalities on the projective line*](https://raw.githubusercontent.com/openai/math/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf),
pp. 194–198. All conclusions using that input are conditional.

$$
 \boxed{D_1+\tfrac12 D_2>L/8},\qquad
 \boxed{\sum_{1\le e<24,\ e\ne12}D_e>.28L}.                    \tag{1}
$$

In particular the first test excludes every $J_0$ supported on primes
of multiplicity at least three apart from a set of log radical at most
$L/8$. This holds even for squarefree $k$. The second test strengthens
the [twelfth-root bound](a2-ray24-spectra-k.md#the-other-factor-in-the-joint-count).
Both tests discard the same exceptional primes.
For the fixed quadratic factor the [odd Padé contacts](a2-ray24-spectra-mixed-pade.md)
give stronger estimates. Here the coefficients can grow with the
decimal parameter.

There are two changes to the comparison. At prime-power orders we
divide the differences of roots of unity by a common cyclotomic
factor. The accompanying change of Hermitian metric lowers the flag
cost at order three to $\frac14\log(4/3)$. This permits a comparison
using just two layers. At a prime of multiplicity $e$, keeping the
full valuation in the tame calculation makes the loss vanish for
$e\ge3$ in this comparison.

## A uniform version

Let $Q=10^m$, $l=\log Q>4600000$, $|P|\le139Q$ and
$\gcd(P,10)=1$. Take integers $A,B,C$ with
$$
 F=A P^2+B P Q+C Q^2,\quad \Delta=B^2-4AC,\quad
 A\Delta\ne0,\qquad T=\max(|A|,|B|,|C|)\le Q^{1/10000}.
$$
In these hypotheses $F\ne0$ since $Q\nmid A$. Define $D_e(F)$
by summing $\log p$ for $p^e\parallel F$, $p>11$, $p\nmid A\Delta$.
With $D_e(F)$ in place of $D_e$, both bounds of (1) hold with
$l$ in place of $L$. In fact for $n=3,4,5,6$ we have
$$
 \sum_{1\le e<n} \frac{n-e}{n-1} D_e(F)>c_n l,\qquad
 (c_3,c_4,c_5,c_6)=(1/8,.17,.18,.20).                        \tag{2}
$$
Taking $(P,Q)=(k,z)$ and $(A,B,C)=(65975,372000,-2214144)$
gives $F=25J_0$ and $\Delta=119040^2\cdot51$, proving the asserted
specialization. The same bounds apply with $(P,Q)=(X,z^2)$, since
$X=31N-30zk$ is prime to 10.

A consequence for linear forms illustrates the uniformity. For
$U\ne0$ define
$$
 d(U)=\sum_{p>11,\ p\parallel U}\log p
             +\tfrac12\sum_{p>11,\ p^2\parallel U}\log p.
$$
Among the rational directions $(a:b)$ with primitive integral
representatives, $a\ne0$ and $\max(|a|,|b|)\le Q^{1/20000}/2$,
at most one can satisfy $d(aP+bQ)\le l/16$. Indeed the product of
two distinct forms satisfies the coefficient and discriminant
hypotheses. Outside the discriminant the forms cannot share a prime
$p>11$, by the determinant and $p\nmid Q$. Their two costs therefore
sum to more than $l/8$. This includes the direction $(1:0)$.

## Field and heights

Put $U=2AP+BQ$, $V=\sqrt\Delta\,Q$ and
$$
      t=(U+V)/(U-V),\qquad x^n=t,\qquad
      E=\mathbb Q(\sqrt\Delta,\mu_n,x).
$$
We have $U^2-V^2=4AF$ and $t\ne0,1$. The field is Galois and
totally imaginary of degree at most $2n\varphi(n)\le96$ for the
five values of $n$ in use. Indeed each conjugate of $t$ is $t$ or
$t^{-1}$. As $U\pm V$ are algebraic integers with all absolute
values at infinity at most $284 T Q$, the ordinary absolute
logarithmic height satisfies
$$
                    h(x)\le(l+\log T+6)/n.                  \tag{3}
$$

Use a primitive $n$-th root $\omega$. For $n=3,4,5$ set
$b=1-\omega$, and for $n=6,12$ set $b=1$. Write $M$ for the
linear change $(y_1,y_2)\mapsto((y_1-y_2)/b,y_2)$. At an embedding
$\iota$ use the norm
$$
 y\longmapsto |\iota(b)|^{-1/2}\,
                        \|\iota(M)^{-1}y\|_2 .
$$
Its determinant is one and the norms are conjugation compatible.
Let $b_*=[E:\mathbb Q]^{-1}\log|N_{E/\mathbb Q} b|$, equal to
$\log p/\varphi(n)$ if $n$ is a power of $p$, and zero in the other
two cases. For every $\zeta\in\mu_n$, $M(\zeta,1)$ is integral
and primitive, since $1-\omega$ divides $1-\zeta$. Thus its
height in these metrics is exactly
$$
                  f_n=\log\sqrt2-b_*/2.                     \tag{4}
$$
For arbitrary $y$ the finite maximum norms of $M(y,1)$ cost at
most $b_*$ more in total than those of $(y,1)$. Hence the metric
height of $M(y,1)$ is at most
$h(y)+\log\sqrt2+b_*/2<h(y)+1$.

Use $\nu_v(p)=\log p$ and the normalized local degrees $n_v$ of
the [rank-two comparison](a2-ray24-kummer.md). At $v\mid10$ choose
$\zeta_v\in\mu_n$ maximizing $\nu_v(x-\zeta_v)$. Take the flag
$M(\zeta_v,1)$ and weight
$$
 w_v=(\nu_v(x-\zeta_v)-\nu_v(b)-3\log p)_+,
 \qquad W=\sum_{v\mid10}n_vw_v.
$$
Use weight zero elsewhere. At both 2 and 5 the term $2AP$ dominates
$BQ\pm V$ locally, since $\log(2T)<m\log2$. Thus
$\nu_v(t-1)\ge\nu_v(Q)-\nu_v(A)$, and the closest root loses
at most $\nu_v(n)$ by the product of its differences with all
other roots. We obtain
$$
                 W\ge l-\log T-15.                           \tag{5}
$$

## Orders and labels

For $g\in\operatorname{Gal}(E/\mathbb Q)$ use the signed representative
$a$ of its action on $\mu_n$ with $|a|=j<n/2$. The stability mark
is $M(g^{-1}(x^a),1)$, so the evaluated mark is $g(M)(x^a,1)$.
At each $v\mid10$ this differs from the evaluated flag in its
first coordinate by $(x^a-\zeta_v^a)/g(b)$. Its valuation is at
least $\nu_v(x-\zeta_v)-\nu_v(b)$, since $x$ is a local unit and
$g(b)/b$ is a unit. The possible $j$ have equal multiplicity.
Write $\langle\cdot\rangle$ for their average.

On every label use a first layer on $I(2j/n)$, where
$I(a)=[a,2-a)$. Only at $j=1$ add further layers on the intervals
with the following left endpoints.

| $n$ | second | third |
| --- | --- | --- |
| 3 | .84 | |
| 4 | .76 | |
| 5 | .70 | |
| 6 | .68 | |
| 12 | .69 | .74 |

Write $S_j$ for the list of all left endpoints at $j$. Set
$$
 R(a)=1/a-1/(2-a),\qquad
 J(a)=1-1/(2-a)-\tfrac12\log(a(2-a)).
$$
These integrate $1$ and $\min(u/2,1-u/2)$ over $I(a)$ against
$du/u^2$, respectively. Total mark mass is at most $3\cdot6=18$.
The weight on any one flag is at most $h(x)+\log 2$ by the product
formula applied to $x-\zeta$. By (3) and (5), even adding the entire
mark mass on that line gives less than $W/2$. Thus (10.1) is stable.
Use the orders as envelopes, as every product of two complex
conjugations fixes $\mu_n$. Use one class per label.

## Finite and archimedean errors

At $p\le11$ work over the full field. The
[isolated pivot argument](a2-ray24-kummer.md#1-a-numerical-consequence-of-the-spectral-inequality)
gives at least $w_v\min(u/2,1-u/2)$ per layer after transferring
the frequency factor to the measure. The margin $3\log p$ suffices
for the three layers since the largest index is two. This also
gives nonnegative isolated pivots at zero weights.

Here are uniform allowances in (10.5). The support is in
$[1/6,11/6)$ and the order is at most three. As in the
[small-prime calculation](a2-ray24-layers.md#a-comparison-for-twelfth-roots),
at one label the sum of same-frequency scalar contacts before
orders and the frequency factor is at most the local log different.
There are at most three lower frequencies in the same orbit.
At each such frequency at most $e_v$ labels share the component,
each contact costing $(\log p)/e_v$ in the higher frequency measure.
The different and all scalar subtractions in (10.2) thus cost at most
$$
 9\cdot6(\log2310+\log96+3\log2310)<2000,
$$
using the local different bound and $e_v\mid [E:\mathbb Q]$.
Every constant piece in the common partition has endpoint ratio
$T'>1.02$, so $H(T')\le1+\log(1+1/(T'-1))<5$ in (2.3).
Same-label pair terms are nonpositive. The upper sign in (2.4)
bounds the reflected contribution. Including the extra unit of
mark height, the archimedean allowance is at most
$$
            5\cdot9\cdot6+(3\log11)^2/(4/6)+18<420 .
$$

At $p>11$ use the coefficient field $\mathbb Q(\mu_n)$ by
Lemma 10.3. The evaluated mark and the orders depend only on the
restriction of $g$ to this field. Zero-weight flags can be taken
rational. The coefficient field is unramified, different embeddings
at equal frequency are on distinct components, and the support
contains no two frequencies of ratio $p$. Thus both subtractions
in (10.7) vanish. The change $g(M)$ is unramified unimodular here.

At $p\nmid A\Delta$ the integers $U+V,U-V$ cannot both vanish
modulo a place over $p$. Therefore $|\nu_v(t)|=e\log p$ with
$e=v_p(F)$. If $n\mid e$, including $e=0$, the local field is
unramified by lifting roots of units. All other cases, even at
$p\mid A\Delta$, are tame since $p\nmid2n\varphi(n)$.

Only $j=1$ can have more than one layer. Interchange coordinates
as needed to obtain $(1,w)$ with $w$ integral of valuation
$r\log p$. At a good prime with $n\nmid e$ we have $r=e/n$.
At bad primes use $r=0$ as a lower bound. The cumulative losses in
units of $\log p$ through orders one, two and three are bounded by
$$
     0,\qquad (1-r)_+,\qquad (1-r)_++\min(1,(2-r)_+).         \tag{6}
$$
To see this, use the [tame local proof](a2-ray24-layers.md#a-local-estimate)
with the full $r$. In its notation $\widetilde w\in\tau^{e_v r}B_N$
still holds beyond $r=1$, since $p=\tau^{e_v}(1-\xi/p)^{-1}$
and the nonzero uniformizer terms have distinct valuations.
For any integer $0\le h\le N$ the same two kernel inclusions bound
$d(R_N+\widetilde w R_N)$ by
$$
      \sum_{i=0}^{N-1}\big((i-h)_++(h-i-r)_+\big).
$$
Indeed the two inputs modulo $p^h B_N$ cost at most
$\sum_i(h-i)_+$ and $\sum_i(h-i-r)_+$, and
$d(p^h B_N)=\sum_i(i-h)$. Use $h=0$ for order one, $h=1$ for
order two and the better of $h=1,2$ for order three. This proves
(6). No separate bound on a difference of two actual pivot sums
is required, since the orders are nested.

## Summation

Let $s_2,s_3$ be the second and third endpoints in the table,
omitting the third term if absent. Put $m_n=\varphi(n)/2$ and
$$
 C_n(e)=\frac{R(s_2)(1-e/n)_+
                 +R(s_3)\min(1,(2-e/n)_+)}{m_n}.
$$
For positive multiples of $n$ replace $C_n(e)$ by zero. Retain
$C_n(0)$ as the cap at bad primes only. Define
$$
 A_n=\left\langle\sum_{a\in S_j}J(a)\right\rangle-f_n,\qquad
 B_n=\left\langle\sum_{a\in S_j}(j/n)R(a)\right\rangle.
$$
All three quantities $A_n,B_n,C_n(0)$ are between zero and one.
The sum of $\log p$ at bad primes is at most $3\log T+\log5$.
By (3)–(6), Theorem 10.2 gives
$$
 \sum_{e\ge1} C_n(e)D_e(F)\ge
 (A_n-B_n)l-(A_n+B_n+3C_n(0))\log T-3000.                     \tag{7}
$$
For $n\le6$ the ratio $C_n(e)/C_n(1)$ equals
$(n-e)_+/(n-1)$ for $e\ge1$. For $n=12$ it is at most one and
vanishes outside $1\le e<24$, $e\ne12$. The
[rational checks](../checks/ray24/spectra_agent_mixed.py) give
(1) and (2) on dividing (7) by $C_n(1)$.

The bounds allow $D_1$ close to $2L$ with all other $D_e$ small.
They do not exclude simultaneous squarefreeness of $k$ and $J_0$.
