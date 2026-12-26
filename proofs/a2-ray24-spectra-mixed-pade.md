# Odd Padé contacts on the quadratic cover

Assume the spectral inputs of the [exact-multiplicity comparison](a2-ray24-spectra-mixed.md).
For a legal solution with $L=\log z>4600000$ let
$$
 D_e=\sum_{\substack{p^e\parallel J_0,\ p>11\\
                     p\notin\{13,17,29,31\}}}\log p .
$$
Then
$$
 \boxed{\displaystyle
       \sum_{1\le e<n}\frac{n-e}{n-1}D_e>c_nL}
 \qquad
 \begin{array}{c|ccccc}
 n&3&4&5&6&12\\ \hline
 c_n&1/5&.28&.30&1/3&.39
 \end{array} .                                                \tag{1}
$$
For instance $D_1+D_2/2>L/5$. The last comparison implies that
the primes with multiplicities from one through eleven have
product greater than $z^{.39}$. No hypothesis on the factorization
of $k$ is used. These conclusions are conditional on Theorem 10.2
and Lemma 10.3 of the December 14 absolute spectral height preprint.

The main change is to use distinct rational maps at frequencies
near $1,3,5,\ldots,33$. The [limit calculation](a2-ray24-spectra-mixed-limit.md#summing-the-odd-contacts)
explains their choice. We only use a second layer near one. All
higher-frequency contributions thus incur no loss from
differentiating marks at large primes.

## The maps

Use $U=2\cdot65975 k+372000 z$, $V=119040\sqrt{51}\,z$,
$t=(U+V)/(U-V)$ and $x^n=t$ in
$E=\mathbb Q(\sqrt{51},\mu_n,x)$. As in the
[first comparison](a2-ray24-spectra-mixed.md#field-and-heights),
$[E:\mathbb Q]\le96$. Here $h(x)<(L+15)/n$ since
$|U\pm V|<3000000z$ at infinity. At 2 and 5 the orders of $t-1$
are $E_{10}+8,E_{10}-1$, respectively, with $z=10^{E_{10}}$.

At label $g$ write $a$ for the signed representative of its
action on $\mu_n$, $j=|a|<n/2$, $r=j/n$ and $\eta=\operatorname{sign}(a)$.
For $0\le s\le16$ set $m=2s+1$ and
$$
 P_s(T)=\sum_{h=0}^s {s-r\choose h}{2s-h\choose s}T^h,\qquad
 Q_s(T)=\sum_{h=0}^s {s+r\choose h}{2s-h\choose s}T^h.
$$
These polynomials satisfy
$$
               (1+T)^rP_s(T)-Q_s(T)=O(T^{2s+1}).             \tag{2}
$$
This is a finite list of identities. The
[exact check](../checks/ray24/spectra_agent_mixed_pade.py)
convolves the rational coefficients through index $2s+1$,
checking vanishing up to $2s$ and a nonzero next coefficient.
Define
$$
             y_{g,s}=\left(x^j P_s(t-1)/Q_s(t-1)\right)^\eta .
$$
Use the same matrix $M$, metric and flag $M(\zeta_v,1)$ as in
the first comparison. The mark before applying $g$ is
$M(g^{-1}y_{g,s},1)$.

The metric height of this mark is at most
$$
                        (s+r)(L+15)+140.                    \tag{3}
$$
Indeed the two defining polynomials in $x$ have degrees at most
$ns+j$. Multiplying by $n^s s!$ clears the denominators. The
coefficient 1-norm of either cleared polynomial is at most
$n^s s!(s+1)2^{4s+1}$, by the binomial expansion of $(x^n-1)^h$
and the displayed sums. This costs less than 139 in logarithmic
height, and the metric change costs less than one.

For $v\mid10$ use $w_v=\nu_v(t-1)-9\log p$. The sum $W$ of
these weights with their local degrees exceeds $L-30$.
The evaluated mark differs from the evaluated flag in its
first coordinate by an element of valuation at least
$m w_v+2\log p$. To verify this, $x^j/\zeta_v^j$ equals the
binomial series $(1+(t-1))^r$. The branch near one is unique
since $\nu_v(x-\zeta_v)\ge\nu_v(t-1)-\nu_v(n)$, much larger
than all valuations of differences of distinct $n$-th roots.
The series converges since the order of its coefficient of
index $h$ is at least $-3h$ at either prime by the factorial
bound. This estimate also holds in $P_s,Q_s$ and in the
convolution in (2). At $T=t-1$ both polynomials have the
valuation of $\binom{2s}{s}$, at most $2s\log p$, by dominance
of the constant term. Thus the contact before the metric
coordinate change is at least
$$
          m(\nu_v(t-1)-3\log p)-2s\log p.
$$
Inversion preserves the contact and division by $g(b)$ in the
matrix $g(M)$ loses at most $\log p$. This proves the claim.

## Frequencies and costs

For $m=2s+1$ put $a_s=2(s+r)$. Use one layer on
$I_m(a_s)=[a_s,2m-a_s)$ with the corresponding mark.
For $j=1$ only add a second layer on $I_1(\lambda)$ with
$$
                  \lambda=2(1/n+c_n(1-1/n)).
$$
This has the same mark $y_{g,0}=x^a$ as the underlying layer.
The intervals for distinct $s$ have gap $4r$. Use one class
per label and $s$, with orders equal to envelopes. The order
mass per label is below seven by the arithmetic check. As in
the first comparison, $h(x)+\log 2+7<W/2$ gives stability.

Write
$$
 R_m(a)=1/a-1/(2m-a),\qquad
 J_m(a)=\int_{I_m(a)}\min(u/2,m-u/2)\,du/u^2 .
$$
The calculation of isolated pivots over the full field at
$p\le11$ gives at least $J_m(a)W$ for each layer after summing
and integrating, with the indicated endpoint for that layer.
Indeed the order index is at most one and the contact just proved
leaves $2\log p$ for the integral divisibility argument.
The other small-prime isolated pivots are nonnegative.

Above 11 descend to $\mathbb Q(\mu_n)$ exactly as in the first
comparison. At order one all isolated pivots at zero weight
are nonnegative even for a ramified mark, since its primitive
row is evaluated without differentiation. At order two the
loss bound at a good prime is $(1-e/n)_+\log p$ for
$p^e\parallel J_0$, and zero away from $J_0$. This is (6) of
the first comparison. At $13,17,29,31$ the cap $\log p$ suffices.
Imposing other slots can only raise the individual isolated minima.

We record the extra costs from the larger frequency range.

* The support is in $[1/6,34)$ and the order at most two.
  At a single frequency the scalar contacts and different
  cost at most $4\cdot6\log(2310\cdot96)$ as before.
  For a pair of frequencies in ratio $p^h>1$, integrate in
  the larger frequency, necessarily at least $p^h/6$. Before
  order products the sum per label over the lower slots on its
  component is at most $\log p$ in this measure, since there
  are at most $e_v$ such labels and each contact costs
  $(\log p)/e_v$. This works over the full field and in the
  unramified coefficient field. All these costs together are below
  $$
       4\cdot6\left(13+\sum_{p^h\le204,\ h\ge1}
                          \frac{\log p}{p^h}\right)<500 .
  $$
* The common partition has piece endpoint ratios greater
  than $1.008$, so $H(T)<6$ in (2.3) of the manuscript.
  Same-class pairs have nonpositive contribution. All other
  same-label pairs have distance at least $1/3$, and the reflected
  kernel has denominator at least $1/3$. Since the integral of
  the orders against $du/u$ is at most $2\log204<11$, the
  archimedean form after normalization costs less than
  $6\cdot4\cdot6+2\cdot11^2\cdot3<900$.
* Per label the sum of $(s+r)R_m(a)$ is below five, including
  the second layer. Each $J_m(a)$ is at most $\tfrac12\log((2m-a)/a)$,
  so their sum is below six. The errors from (3), from replacing
  $W$ by $L$ in the gain less the flag cost, and from the four
  exceptional primes together cost at most
  $140\cdot7+15\cdot5+30\cdot6+13$ in total. Here
  $R_1(\lambda)<1$, and the net coefficient of $W$ is positive
  by the final inequality below.

## Conclusion

Suppose the sum in (1) were at most $c_nL$. For the second
layer the prime loss would be at most
$c_n(1-1/n)R_1(\lambda)L$ per active label, apart from the
exceptional primes already charged. Thus the total height
and loss coefficient of that layer is $(\lambda/2)R_1(\lambda)$.
For the other layers the corresponding coefficient is
$(a_s/2)R_m(a_s)$. Put
$$
 B_m(a)=J_m(a)-(a/2)R_m(a)
       =\tfrac12\log\frac{m^2}{a(2m-a)}.
$$
Averaging over the $\varphi(n)/2$ values of $j$, Theorem 10.2
and the preceding allowances imply
$$
 L\left(\left\langle\sum_{s=0}^{16}B_{2s+1}(a_s)
          +\mathbf1_{j=1}B_1(\lambda)\right\rangle-f_n\right)
        \le 3000 ,
$$
where $f_n$ is the exact flag height (4) of the first comparison.
For all five $n$ the expression on the left exceeds 3500 already
at $L=4600000$, as verified by rational bounds on the logarithms.
This contradiction proves (1). Prime divisors with $e=1$ can
still supply the full cost, so this argument leaves the general
case of the ray open.
