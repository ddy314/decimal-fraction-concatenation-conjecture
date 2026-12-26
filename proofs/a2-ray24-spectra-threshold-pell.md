# A third-order comparison with weights on the moving primes

Assume Theorem 10.2 and Lemma 10.3 of OpenAI,
[*Absolute spectral height inequalities on the projective line*](https://raw.githubusercontent.com/openai/math/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf),
December 14, 2026, pp. 194–198, with their local rules. The two estimates
below are conditional on this input. All constants apply at
$z=10^E$, $E\ge2418706$, where $L=\log z>5500000$.

**Angular estimate.** For any $m^2+n^2=816z^2-31$, any positive
$g\mid z$ and any nonzero integer pair $(p,q)$, put
$T=\max(|p|,|q|)$. Then
$$
 \boxed{\quad z/g\mid pm+qn\quad\Longrightarrow\quad T^{16}g^9>z^2.\quad} \tag{1}
$$
The full-modulus minimum thus exceeds $z^{1/8}$. This improves the
[three-interval estimate](a2-ray24-angular.md) for both coefficients
in the exponent. The projection there gives $T^{16}2^9>z^2$ also
for any nonzero $(p,q)$ with $z/2\mid pu+qv$ in the Gaussian descent.

**Joint estimate.** At every [legal point](a2-ray24.md#joint-count),
write $X^2+31k^2=(z/2)^2J_0$. Then
$$
 \boxed{\displaystyle
 \sum_{\substack{p^e\parallel J_0\\p>300}}
   \left(1-\frac{\min(e,57)}{125}\right)\log p
 +\sum_{\substack{p^e\parallel k\\p>300,\ 30\nmid e}}
       (1-e/60)_+\log p > \frac9{10}L .}                         \tag{2}
$$
Only the original equation and its size and primitivity conditions
are used for this application. It permits both integers to be
squarefree and leaves the general ray open.

The change from the [odd Padé test](a2-ray24-spectra-mixed-pade.md)
is to use every finite place of contact with $1$, including primes
where the quadratic field itself ramifies. At order three the two
extra layers at such a prime cost at most $3/2$ units **relative to
the first layer**. Alternatively all three layers together lose
at most two units relative to three undifferentiated evaluations.
We need both comparisons. The [integer and interval checks](../checks/ray24/spectra_agent_threshold_pell.py)
use the Python standard library.

## A shifted local calculation

At an unramified coefficient prime $p$, use the notation of the
[tame calculation](a2-ray24-layers.md#a-local-estimate). Divide
valuations by $\log p$ and omit the common frequency discount.
In a primitive flag basis suppose the mark is $(1,w)$, with $w$
in a tame extension and $\nu_v(w)=d\log p$, $d>0$.
Take weight $\lambda\log p$ with $0\le\lambda\le d$. Put
$$
 h=\min(u\lambda/2,d-u\lambda/2),\qquad
 \rho=|d-u\lambda|,\qquad j(u)=\min(u/2,1-u/2).
$$
On $0<u<2$ the order-one pivot is $h\ge\lambda j(u)$. At order
three the sum of the pivots is at least
$$
                   3h-(2-\rho)_+ .                            \tag{3}
$$
In particular for $d\ge1/2$ the sum is at least
$\lambda j(u)-3/2$. Indeed $2h+\rho=d$, so
$2h-(2-\rho)_+\ge-3/2$.

To see (3), write $R_3=\mathcal A/(\xi^3)$ and
$B_3=R_3[\xi/p]\subset R_3[1/p]$ as in the tame calculation.
The algebraic lift of $w$ is a bracket of evaluated valuation $d$
times a unit of $B_3$. The inclusion follows from the uniformizer
expansion in that calculation, with all of $d$ retained. Applying it
to the inverse gives the unit assertion as well. Explicitly one
may first multiply $w^{-1}$ by $p^{\lceil d\rceil}$ and use that
$p/\langle p\rangle_s$ is a unit in $B_3$.
After the two bracket shifts, divide by the entry of smaller evaluated
valuation. This removes $h$ from each pivot. Multiplication by this
invertible element acts triangularly on the layers, with the same
evaluated diagonal on each layer. The remaining image is
$R_3+bR_3$ with $b$ in a bracket of evaluated valuation $\rho$
times $B_3$. Thus the two kernel inclusions of the tame calculation
bound the loss by
$$
     \min_{a=1,2}\sum_{i=0}^2\big((i-a)_++(a-i-\rho)_+\big)
             =(2-\rho)_+ .
$$
The proof first uses shifts in the value group and then continuity.
In particular if the smaller entry changes at $u\lambda=d$ both
formulas agree. At zero weight the same proof gives a loss at most
$(2-d)_+$ for a primitive pair with entry valuations $0,d$.
For a ramified unit in a quadratic extension one can subtract its
unramified residue lift first, obtaining $d\ge1/2$. Unramified
marks at zero weight have no loss.

## The field and the weights

Let $Q,A,B,Z$ be integers with $A,B,Z>0$ and $Q^2=AZ^2-B$.
Put
$$
 t=\frac{Q+\sqrt A Z}{Q-\sqrt A Z},\quad H=h(t),\quad
 x^{60}=t,\quad \mathcal E=\mathbb Q(\sqrt A,\mu_{60},x).
$$
Use ordinary absolute logarithmic heights here, and assume $H>10^6$.
All conjugates of $t$ are negative and belong to $\{t,t^{-1}\}$.
The field is totally imaginary and Galois, of degree dividing
$2\cdot16\cdot60=1920$. Write $n_v$ for normalized local degrees
and $\nu_v(p)=\log p$. Take
$$
 c_p=\begin{cases}
  9\log p &p\le5,\\
  \log300 &5<p\le300,\\
  0 &p>300,
 \end{cases}
 \qquad w_v=(\nu_v(t-1)-c_p)_+,\qquad W=\sum_v n_v w_v .
$$
The product formula gives
$$
                        H-370<W\le H+\log2 .                 \tag{4}
$$
Indeed the negative finite terms of $\nu_v(t-1)$ equal those of
$\nu_v(t)$, and at infinity $|t-1|=1+|t|$. The total allowance
$\sum c_p$ is below 370. At each positive weight take the flag
$[\zeta_v:1]$ for a closest $\zeta_v\in\mu_{60}$ to $x$.
Every single flag has mass at most $H/60+\log2$ by the product
formula for $x-\zeta_v$ with that root fixed, since
$\nu_v(x-\zeta_v)\ge \nu_v(t-1)-\nu_v(60)\ge w_v$.
At zero weight one may take a rational flag. All metrics at infinity
are Euclidean, so the flag height at positive weight is $\log(2)/2$.

## The finite list of marks

At label $\sigma$ let $\epsilon j$ represent the action on $\mu_{60}$,
where $\epsilon=\pm1$ and $j\in\{1,7,11,13,17,19,23,29\}$. The eight
$j$ occur with equal frequency. Use $r=j/60$. For $0\le s\le150$ put
$m=2s+1$ and take the polynomials
$$
 P_s(T)=\sum_{h=0}^s {s-r\choose h}{2s-h\choose s}T^h,\qquad
 Q_s(T)=\sum_{h=0}^s {s+r\choose h}{2s-h\choose s}T^h .
$$
The integer check verifies
$(1+T)^rP_s(T)-Q_s(T)=O(T^m)$ for the entire list, by clearing
the coefficient of $T^i$ with $60^i i!$.
The evaluated mark is
$$
                  y_{\sigma,s}=\left(x^j P_s(t-1)/Q_s(t-1)\right)^\epsilon .
$$
The mark for height and stability is $\sigma^{-1}[y_{\sigma,s}:1]$.
In particular the evaluated flag at positive weight is
$[\zeta_v^{\epsilon j}:1]$. The metric height of the mark is at most
$$
                    (s+r)H+(16s+2)\log2+1 .                  \tag{5}
$$
Both coordinates as polynomials in $x$ have degree at most $60s+j$.
After multiplication by $60^s s!$ the integer check bounds their
coefficient sums by $2^{16s+2}$. At a positive weight both
polynomials in $t-1$ are nonzero by the following estimates.
Such a place exists by (4).

At $p>5$ and positive weight, $x/\zeta_v$ is the branch of the
sixtieth root near one. All binomial series coefficients in use
are $p$-integral since their exponents are in $\mathbb Z_p$.
The constant $\binom{2s}s$ has valuation at most $\log300$ by
the factorial formula, and zero above 300. Thus the constant
dominates all other terms. The contact of $y_{\sigma,s}$ with
$\zeta_v^{\epsilon j}$ is at least $m w_v$ by the vanishing
through order $m-1$. At $p\le5$ the coefficient of index $i$
in each binomial series and their products has order at least
$-3i$. The constant term has order at most $2s$. The same branch
is unique since the distance in valuation to the nearest root
is at least $\nu_v(t-1)-\nu_v(60)$, larger than every order of a
difference of distinct roots. The contact is therefore at least
$$
              m(\nu_v(t-1)-3\log p)-2s\log p
                    \ge m w_v+3\log p .
$$
Inversion preserves these contacts between units.

## Frequencies and error budget

For $I_m(a)=[a,2m-a)$ write
$$
 R_m(a)=1/a-1/(2m-a),\qquad
 J_m(a)=\int_{I_m(a)}\min(u/2,m-u/2)\frac{du}{u^2}
       =\frac a2 R_m(a)+\frac12\log\frac{m^2}{a(2m-a)} .
$$
On $I_m(2(s+r))$ use order one with the mark just specified.
Only for $j=1,s=0$, raise the order to **three** on $I_1(b)$,
$b=93/100$. Hereafter $R=R_1(b)$ and $J=J_1(b)$.
Use one class per label and $s$, with orders equal to envelopes.
Products of two complex conjugations fix the roots of unity, so
the envelopes are admissible. The average order mass is below six,
which together with (4) and the single-flag bound proves stability.

At $p\le5$ use the full field and the
[isolated pivot calculation](a2-ray24-kummer.md#1-a-numerical-consequence-of-the-spectral-inequality).
The three spare units of order cover rounding and the two derivatives,
giving $w_v\min(u/2,m-u/2)$ per layer. At $p>5$ descend by Lemma
10.3 to $\mathbb Q(\mu_{60})$. The flag lies in this field and
all evaluated marks and orders depend only on the restriction of
the label to it. The coefficient field is unramified and the mark
is tame. Order one gives the same bound without any differentiation.
On the triple interval, $y_{\sigma,0}=x^{\pm1}$ and at positive
weight its distance in valuation to the evaluated flag is exactly
$\nu_v(t-1)$ since $p\nmid60$. Thus (3) applies with
$d=\nu_v(t-1)/\log p,\ \lambda=w_v/\log p$. In every case the
isolated estimates remain lower bounds after the other slots are
imposed.

Here are uniform errors in Theorem 10.2, **averaged** over the labels.

* The support lies in $[1/30,302)$. At a fixed frequency only
  $p\le5$ contribute to the different or scalar contacts. As in the
  [three-order comparison](a2-ray24-layers.md#a-comparison-for-twelfth-roots),
  the sum of contacts per label before orders is at most the
  local log different. Its normalized sum at $p\le5$ is at most
  $\log(30\cdot1920)$. For a pair of frequencies in ratio $p^a>1$,
  sum at a fixed lower label over the higher labels on its component.
  Their number is at most the ramification index, and the contact in
  the higher frequency measure is $\log p$ divided by that index.
  Converting to the lower measure contributes $p^{-a}$. Bound the
  higher order by three and integrate the actual lower order.
  Including the different and same-frequency contacts, the total is
  at most
  $$
       3\cdot6\left(\log(30\cdot1920)+
         \sum_{p^a\le9060,\ a\ge1}\frac{\log p}{p^a}\right)<400 .
  $$
* The common partition has endpoint ratios greater than $1+1/90600$,
  so the diagonal factor in (2.3) of the preprint is less than 13.
  Pairs in the same class at a fixed label give nonpositive terms.
  Distinct $s$ at a fixed label have gap at least $4r\ge1/15$,
  and the reflected kernel also has denominator at least $1/15$.
  The mean square of $\int a_\sigma(u)\,du/u$ for the order profiles
  is below 23. Bounding both pair terms separately as in the
  [odd Padé test](a2-ray24-spectra-mixed-pade.md#frequencies-and-costs)
  gives total archimedean error below
  $13\cdot3\cdot6+2\cdot15\cdot23<1000$.
* The mean integral of the constant errors in (5) is below 30.
  The mean sum of the $J_m$ including both extra layers is below two.
  Replacing $W$ by $H$ in the gains less the flag cost therefore
  costs at most $2\cdot370$. The first-order gain coefficient
  alone exceeds the flag cost, as follows also from the positive
  lower margin below.

These errors sum to less than 2200. Put
$$
 \begin{aligned}
 D&=4\log2-\sum_{j,s}\frac12\log
        \frac{(2s+1)^2}{2(s+r)(2s+2-2r)}+\frac{2R}{60},\\
 M&=2J-D .
 \end{aligned}                                                \tag{6}
$$
Thus $D$ counts the flag cost less the net order-one gains, plus
the height cost of the two extra layers, after multiplication by
eight. The checks give $0<D<1$, $0<M<R$. All further inequalities
include the factor eight.

## The angular minimum

Suppose (1) fails. Set
$\delta=\log T/L,\ \gamma=\log g/L,\ \eta=\delta+\gamma$.
We have $8\delta+9\gamma/2\le1$, hence $\eta\le2/9$. As in the
[angular reduction](a2-ray24-angular.md#a-pell-equation-with-small-coefficients)
write $g(pm+qn)=cz$, and use
$$
 Z=z,\quad P=g^2(p^2+q^2),\quad Q=g(qm-pn),\quad
 A=816P-c^2,\quad B=31P .
$$
Then $Q^2=Az^2-B$, $0<A\le1632 z^{2\eta}$ and
$1\le B\le62z^{2\eta}$. Let $2\beta$ be the log of the part
of $B$ supported at 2 and 5. Thus
$\gamma L\le\beta\le\eta L+5/2$. At each $v\mid10$, the difference
of $Q\pm\sqrt A z$ has valuation strictly greater than $\nu_v(B)/2$,
since $\log2/\log10>1/4$. Each entry has valuation $\nu_v(B)/2$.
In particular, with $W_{10}=\sum_{v\mid10}n_vw_v$,
$$
       W_{10}\ge L-\beta-21,\qquad H\le (1+\eta)L-\beta+5 .
$$
The height bound uses the common valuations just computed and
$|Q\pm\sqrt A z|\le82z^{1+\eta}$. These bounds and (4) give
$H>10^6$ as required.

At $p>5$ where $t$ is a unit and $\nu_v(t-1)>0$, one has
$d\ge1/2$ and $p\mid A$ from $t-1=2\sqrt A z/(Q-\sqrt A z)$.
By (3) the extra loss beyond order one is at most $3/2$ there.
This bound holds at zero weight as well if $p\mid A$ and $t$ is
a unit, since the unit root extension adds no ramification.
At other unit places the mark is unramified and the weight zero.
If $t$ is a nonunit then $Q,\sqrt A z$ have equal valuation,
so $\nu_v(A)/\log p$ is even and the nonzero valuation of $t$
is an integer multiple of $\log p$. Also $p\mid B$. Interchanging
coordinates gives the loss $2-1/60$ as an upper bound by (3) at zero
weight. These two costs thus use prime sums bounded by $\log A$
and $\log B-2\beta$ respectively.

Keep the first layer at all places and count the extra two gains
only over 10. Theorem 10.2 with the above allowances gives
$$
  2J W_{10}\le DH+\tfrac32 R\log A+
             (2-1/60)R(\log B-2\beta)+8\cdot2200 .
$$
Consequently, since $M<(4-2/60)R$,
$$
        \left[M-(D+(7-2/60)R)\delta-(2J+3R)\gamma\right]L
                         \le 8\cdot2200+30 .
$$
The left side divided by eight exceeds 3300 at all three vertices
of the triangle, by the rational check. This proves (1).

## The original quadratic factor

Use $Q=X,\ A=J_0,\ Z=z/2,\ B=31k^2$. Then $H>2L$ since
$|X|>119z^2$ and the common finite valuations of the two entries
have sum at most $(\log31)/2$. Indeed $\gcd(k,X)=1$, $k$ is odd
and prime to 31, and their product is $-31k^2$.
Keep all three gains on the triple interval and charge losses
against that baseline.

At $p>300$ with $p^e\parallel J_0$ the entry $X$ is a unit,
so $d=\lambda=e/2$. Thus (3) charges at most
$$
 \int_{I_1(b)}(2-e|1-u|/2)_+\frac{du}{u^2}
 \le 2R-\frac{\min(e,57)}2(R-2J)
 \le 2R\left(1-\frac{\min(e,57)}{125}\right).
$$
Here $57(1-b)/2<2$ and $\int_{I_1(b)} |1-u|\,du/u^2=R-2J$.
At $p>300$ with $p^e\parallel k$ the entries have valuation orders
zero and $2e$ in some order. Hence the loss is at most
$2R(1-e/60)_+$ by (3) at zero weight. It vanishes if $30\mid e$
because adjoining the root then only requires an unramified extension.
All remaining primes above 300 give zero loss. At $5<p\le300$
charge at most $2R$ per prime in units of $\log p$, by (3) or its
zero-weight version. Their log sum is below 300.

Writing $S_*$ for the left side of (2), Theorem 10.2 now gives
$$
                  M H \le 2R(S_*+300)+8\cdot2200 .
$$
The rational check gives
$(M/R-9/10)5500000>300+8\cdot2200/(2R)$, proving (2).
