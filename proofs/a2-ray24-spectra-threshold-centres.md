# Two conjugate centres and one further approximation

In the [contact estimate](a2-ray24-spectra-shape-contact.md) the two
targets at 2 and 5 can be unrelated. Here we match their first
coefficients to the two branches of the surface. This reduces the
required precision from $1.086$ at both primes to $1+\varepsilon$
at **one** prime and $1$ at the other, for every fixed
$\varepsilon>0$. Even some loss of the first block at the other
prime is allowed. The next coefficients can be unrelated algebraic
numbers. The same construction gives a gcd test and a real
approximation test at first-block precision exactly one.

All power bounds below are conditional on Chen's Theorem 2.1 and
the local rules of §3, as in the
[power estimate](a2-ray24-spectra-shape-power.md). We distinguish
the elementary interpolation steps from that input. The implied
constants are effective and are not estimated numerically.

## The data

Take $z=10^E$, $L=\log z$, $5z<k<6z$, $(k,z)=1$, and integers
$k,X$ with $|X|<139z^2$ and
$$
 X^2=F(k,z),\qquad
 F(K,Z)=(s^2+2639Z^2/4)K^2+3720Z^3K-(744/5)^2 Z^4,
 \qquad s^2=-31 .
$$
Write $b\ge1$. A small number has bounded algebraic degree and
absolute logarithmic height $O(b)$. All bounds on degrees, list
sizes and height constants are fixed in advance. Let $a,c$ be small
rational numbers, with $\alpha_\sigma=a+c\sigma\ne0$ for
$\sigma=\pm s$. At each $p=2,5$ use the root $\sigma_p$ of $-31$
in $\mathbb Q_p$ selected by $X/k\equiv\sigma_p$ to order at least
$2E-O(1)$. Such a root exists for large $E$ by the equation and
Hensel lifting. Valuations satisfy $\nu_p(p)=\log p$.

**Theorem 1.** Write $\theta_p=\log p/\log10$. At each of $2,5$
choose one of these hypotheses, with exponents fixed and rational.

* A first approximation with loss $0\le d_p\le1$,
  $$
       \nu_p(k-\alpha_{\sigma_p})\ge (1-d_p)E\log p-O(b).
  $$
  Set $\epsilon_p=0$. The choice $d_p=1$ can simply mean no condition.
* A further approximation with $\epsilon_p>0$ and $d_p=0$.
  With a fixed integer $\ell\ge1$, $E=\ell n+j$, $0\le j<\ell$,
  $T=10^n$, there is a polynomial $f_p$ of bounded degree with
  small algebraic coefficients in a chosen embedding such that
  $$
     \nu_p\left(\frac{k-\alpha_{\sigma_p}}{z}-f_p(T)\right)
                  \ge\epsilon_p E\log p-O(b).                 \tag{1}
  $$

Then $L=O(b)$ whenever
$$
 \boxed{\displaystyle
   \left(1-\sum_{p=2,5}\theta_p d_p\right)^2+
        \frac89\left(\sum_{p=2,5}\theta_p\sqrt{\epsilon_p}\right)^2>1 .}
                                                                  \tag{2}
$$
For instance (1) at 5 with $\epsilon_5=\epsilon$ permits
$d_2\le .72\epsilon$. In the reverse direction (1) at 2 permits
$d_5\le .057\epsilon_2$. These constants follow by retaining
only the linear term in the loss in (2).

**Theorem 2.** Suppose both first approximations hold with zero
loss. Each of the following further conditions, for fixed $\eta>0$,
implies $L=O(b)$.

1. $|k/z-\beta|\le e^{-\eta L+O(b)}$ for a small algebraic $\beta$.
2. Some two coprime polynomials $P,Q\in\mathbb Z[K,Z]$ of bounded
   degrees and coefficient log heights $O(b)$ have
   $$
      \log\gcd(P(k,z),Q(k,z))_{\rm out}\ge\eta L-O(b).
   $$
   The subscript removes all factors of 2 and 5. If both values
   vanish, the power estimate applies directly.

In Theorem 2 and the zero-loss case of Theorem 1, an elementary
argument already gives either $L=O(b)$ or another equation of bounded
degree and log height $O(b)$ on the surface. No prior equation besides
$X^2=F(k,z)$ is required. The two first approximations themselves
remain extra conditions on the point.

## A space with two prescribed multiplicities

Use the normal forms $P_0(K,Z)+X P_1(K,Z)$ with weights $1,1,2$
on $K,Z,X$ and weighted degree at most $N$. Their dimension is
$N^2+N+1$. Write $X_\sigma(K,Z)$ for the formal branch through
$\sigma K$ at $Z=0$. It has Laurent polynomial coefficients in
$K$ and gives a regular power series about $K=\alpha_\sigma\ne0$.
For an integer $0\le m<N$, require each member $P$ of the space
to have order at least $m$ at both centres, using the expansion
$$
             P(\alpha_\sigma+U,Z,X_\sigma(\alpha_\sigma+U,Z))
                      =\sum_{i+h\ge m} c_{\sigma,i,h} Z^i U^h .
                                                                  \tag{3}
$$
These two conditions use at most $m(m+1)$ linear equations.
Consequently the remaining space $V$ has
$$
                  D=\dim V\ \ge N^2+N+1-m(m+1).              \tag{4}
$$
It admits a rational basis of log height $O_N(b)$. Indeed the
equations come in conjugate pairs over $\mathbb Q(s)$. For each
pair take the two rational coordinates of one equation and use
Gaussian elimination. The coefficient bound follows since all
truncations and matrices have bounded size for fixed $N$.

At a place of first approximation, (3) gives order at least
$m(1-d_p)E\log p-O_N(b)$ on every basis member. For $d_p=1$
this is just the denominator bound. In all other cases we may
assume $L/b$ is sufficiently large, so the chosen centre is a
unit there. The evaluations of (3) to any prescribed fixed order
are justified by finite Taylor expansion. For example the difference
between the square root and a truncation is estimated from the
difference of the squares by dividing by a factor of valuation
$\nu_p(2\sigma_p k)$, up to bounded loss. Laurent powers are handled
by finite geometric division.

The point of (3) is the substitution $U=ZR$. It gives
$$
    Z^{-m}P(\alpha_\sigma+ZR,Z,X_\sigma(\alpha_\sigma+ZR,Z))
           =\sum_{i\ge0} Z^i C_{\sigma,i}(R),
                  \qquad \deg C_{\sigma,i}\le m+i.            \tag{5}
$$
If $R=f_p(T)+w$ satisfies (1), the number of rows of order below
$q n\log p$ in (5), up to the coefficient heights, is bounded by
a triangle in the two indices of $T,w$. Its size does not include
any initial cost for $m$.

## Elementary interpolation at zero loss

Take $m=N-1$. By (4) at least $2N+1$ dimensions remain, and
$P(k,z,X)/z^m$ has size at most $\exp(L+O_N(b))$ at infinity.
The first approximations control both decimal denominators.

Suppose (1) holds at a single prime $p$. Choose an integer $q$
with $q\theta_p>2\ell$. In (5) substitute
$Z=10^j t^\ell,\ R=f_p(t)+w$, at this chosen embedding.
Require the coefficients of $t^i w^h$ to vanish for
$i+\ell\epsilon_p h<q$. There are boundedly many such pairs
independently of $N$, and the field generated by all coefficients
has degree bounded independently of $N$. Thus these conditions
cost only boundedly many rational equations. For $N$ large enough
there is a nonzero rational $P$ in the kernel with log height
$O_N(b)$, by the same bounded linear algebra. Clear denominators.
At $p$ its additional valuation is at least $q n\log p-O_N(b)$
beyond the $m$ blocks, contradicting the product formula unless
$P(k,z,X)=0$ or $L=O_N(b)$.

For Theorem 2(1) use $u=1/Z,\ v=K/Z,\ Y=X/Z^2$.
Require both coefficients of $1,Y$ in
$u^N P(v/u,1/u,Y/u^2)$ to vanish through total order $h-1$
at $(0,\beta)$, for fixed $h$ with $h\min(1,\eta)>1$.
Again only boundedly many rational equations are needed.
The resulting archimedean saving exceeds one block since
$|Y|\le139$. This gives the same conclusion.

For Theorem 2(2) denote the two given polynomials by $P',Q'$.
Require the two coefficients of the normal form to belong to
the ideal $(P',Q')^h$ over $\mathbb Q$, with fixed $h\eta>1$.
Here are details ensuring bounded height and cost. Elimination
in each variable gives nonzero univariate polynomials
$A(K),B(Z)$ in the ideal, of bounded degree and log height $O(b)$,
with representations of the same bounds. Use the two resultants
and the adjugates of their Sylvester matrices. If both polynomials
are independent of an eliminated variable, either polynomial itself
works for that elimination. It suffices to impose membership in
$(A(K)^h,B(Z)^h)$. Remainders have at most
$h^2\deg A\deg B$ coefficients, with no
conditions if a generator is constant. Ordinary division for fixed
$N$ keeps the coefficients and the representations small. After
clearing denominators the value is divisible outside 10 by the
$h$-th power of the specified gcd, up to a log loss $O_N(b)$.
This again gives the conclusion by the product formula.

In each case the normal form is nonzero. The
[power estimate](a2-ray24-spectra-shape-power.md) now proves
$L=O(b)$ on the stated input.

## Recovering a positive loss allowance

We prove (2) for the full range by using the
[fixed-list lemma](a2-ray24-spectra-shape-power.md#a-fixed-system-of-local-subspaces).
Fix $0\le t_0<1$, take $m=\lfloor t_0N\rfloor$ and let $N$ be a
sufficiently large constant. Use $\ell$ copies of the rational basis
of $V$, multiplied by $t^h$, $0\le h<\ell$, and set $Z=10^j t^\ell$.
The evaluated row has archimedean log size at most
$(\ell N+\ell-1)\log T+O_N(b)$ and denominator cost $O_N(b)$.

At a place of first approximation we may use zero row spaces up
through precision $\lfloor\ell m(1-d_p)\rfloor$ in units of
$n\log p$, and the full space thereafter. At a place of further
approximation we may use the zero space through $\ell m$.
To pass this threshold use (5). After subtracting the $\ell m$
initial orders, the prefix at precision $q$ needs at most
$$
           \#\{(i,h)\ge0:i+\ell\epsilon_p h<q\}                \tag{6}
$$
coefficient rows. There is a single Taylor expansion for each
entry, including its factor $t^h$ from the choice of copies.
This is why there is no multiplier $\ell$ in (6).

For clarity, these rows can involve the moving rational basis of
$V$. Use the [linear quotients and restart argument](a2-ray24-spectra-shape-power.md#moving-taylor-coefficients)
with the basis entries, centres, their inverses and the coefficients
of all the local targets and their conjugates as variables. At each
place use the appropriate conjugate of the further target. The
centres automatically match the sign because $a,c$ are rational.
All coefficients lie in a field of bounded degree and log root
discriminant $O_N(b)$ by the
[bounded constructions](a2-ray24-ramified.md#bounded-constructions).
Compute (5) starting at index zero, discarding the lower terms of
(3) which vanish **after specialization**. Each retained coefficient
has bounded formal degree $\delta$ for the finite cutoffs in use.

In the linear quotient choose a basis of monomials of size $h_i$
with $h_{i+\delta}\le (1+1/N)h_i$, possible by polynomial growth.
Multiply the evaluated row by the basis monomials and reduce each
Taylor coefficient after multiplication, taking one row for each
output monomial. The new ranks in (6) are multiplied by at most
$h_{i+\delta}$, and the ambient dimension is $\ell D h_i$.
The zero prefixes are unchanged. This gives fixed nested flags
satisfying the approximation condition of the lemma. If a resulting
fixed relation has all its coefficients zero after specialization
in the formal basis of copies of $V$, append a nonzero coefficient
relation to the linear quotient and restart. As in the cited proof,
the new relation is independent, and the possible restarts form
a finite tree. Independence of the chosen rational basis over the
coefficient field follows from its nonzero pivot minor, so a surviving
coefficient yields a nonzero relation in the copies of $V$.

To see the slope, put $x=q/(\ell N)$. At a further approximation
the relative rank in (6) is at most
$$
                 \frac{x^2}{2\epsilon_p(1-t_0^2)}+O(1/N)
$$
by (4). Sum one minus this bound up to
$x=\sqrt{2\epsilon_p(1-t_0^2)}$, rounding down at the endpoint.
Thus the mean order of the full list divided by $\ell N$ is at least
$$
 t_0\left(1-\sum_p\theta_p d_p\right)
       +\frac{2\sqrt2}{3}\sqrt{1-t_0^2}
                                \sum_p\theta_p\sqrt{\epsilon_p}
       -O(1/N).                                               \tag{7}
$$
The maximum of the main term is the square root of the left side
of (2). Under strict inequality choose a fixed rational $t_0$
and then $N$ so that the mean order exceeds $\ell N+\ell$ before
division. All choices are effective by using the finite counts.

The fixed-list lemma gives $L=O(b)$ or a nonzero equation as above.
In the latter case normalize a surviving coefficient in the basis
of copies and average over conjugates to get rational coefficients.
The basis of $V$ is rational. The different residues of the powers
of $t$ modulo $\ell$ keep the copies independent on substitution.
As in the [contact proof](a2-ray24-spectra-shape-contact.md#adding-the-approximation),
take the product over $t\mapsto\zeta t$ with $\zeta^\ell=1$ and
reduce by $X^2=F$. The product is nonzero since $F(K,10^jt^\ell)$
has simple roots in $K$. It gives an integral normal form of bounded
degree and log height $O(b)$ after clearing denominators.
The power estimate completes the proof.
