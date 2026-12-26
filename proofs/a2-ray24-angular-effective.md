# An unconditional effective lower bound for the angular congruence

Write $z=10^E$, $E\ge3$, $\ell=\log z$. All logarithms are natural.
The [spectral estimate](a2-ray24-angular.md) gives a power of $z$
under an extra hypothesis. The following weaker estimate uses only
classical results on quadratic fields and two $5$-adic logarithms.

**Theorem.** For any $M^2+N^2=816z^2-31$, any positive divisor $g$
of $z$ and any nonzero integer pair $(p,q)$,
$$
 \frac zg\mid Mp+Nq
 \quad\Longrightarrow\quad
 g\sqrt{p^2+q^2}>
       \frac{\ell}{10^8\log^2(200\ell)}.                      \tag{1}
$$
In particular, at an original solution every nonzero vector of the
[fourth-precision lattice](a2-ray24-fourth-root.md) satisfies
$$
 V>4z^2\max\left(128,\frac{\ell}{10^8\log^2(200\ell)}\right). \tag{2}
$$
The first term is the [finite sieve](a2-ray24-fourth-sieve.md).
It is much stronger at currently computed exponents. The second
term tends effectively to infinity. The natural scale for the shortest
vector is still larger by almost $\sqrt z$.
For vectors with a [reducible angular quartic](a2-ray24-angular-thue.md)
one gets a power of $z$ instead, without the spectral input.

## A regulator bound with a reduced pair of logarithms

Suppose $A,B$ are positive integers and
$$
                  W^2=A(z/2)^2-B,\qquad W\in\mathbb Z.        \tag{3}
$$
For square $A$ we have $z\le2B$ by taking the difference of squares.
For nonsquare $A$ let $R$ be the regulator of $K=\mathbb Q(\sqrt A)$,
and put
$$
 U=\log\max(31,A,B),\qquad
 L=\log\max\left(31,\frac B{\gcd(B,Az^2)}\right).
$$
Then
$$
           \boxed{\ell<\max(100U,3\cdot10^5 R L).}            \tag{4}
$$
The linear dependence on $R$, with no factor involving $\log\ell$,
will follow by reducing a basis before applying the logarithm estimate.

**Proof.** Assume the reverse inequality. Let $\varepsilon>1$ be a
fundamental unit, so $R=\log\varepsilon>0.48$ by its integral trace
and norm $\pm1$. Write
$$
 \alpha=|W|+z\sqrt A/2,\qquad
 \beta=\alpha/\bar\alpha=-\alpha^2/B,\qquad
 w=\log|\beta|.
$$
Since $z/2\le\alpha<z\sqrt A$, we have $\ell<w<3\ell$.
At any place over 5, normalize $v(5)=1$. The difference
$\alpha-\bar\alpha=z\sqrt A$ has valuation greater than $v(B)/2$.
Thus both summands have valuation $v(B)/2$ and
$$
 v(\beta-1)\ge E-\frac{\log B}{2\log 5}>0.42\ell.             \tag{5}
$$

If $\beta$ is a unit, write $\beta=-\varepsilon^m$ with
$1\le m<7\ell$. The residue degree is one or two, so
$v(\varepsilon^{24}-1)\ge1/2$. The binomial expansion gives
$$
 v(\beta-1)\le v(\varepsilon^{24m}-1)
    =v(\varepsilon^{24}-1)+v(m)
    \le\frac{24R+\log(7\ell)}{\log5}.
$$
For the equality, taking a fifth power raises the valuation by one
above the threshold $1/4$, and powers prime to 5 preserve it.
The last inequality uses the absolute norm of $\varepsilon^{24}-1$,
which is below $e^{24R}$. This contradicts (5) since
$\ell>340$ and $\ell\ge3\cdot10^5 R L$.

Otherwise $\beta,\varepsilon$ are multiplicatively independent, as
seen at a finite place where $\beta$ is a nonunit. Let
$M_0=B/\gcd(B,Az^2)$. The finite part of $2h(\beta)$ for the
absolute logarithmic height is $\log M_0$. Indeed
$\beta+\beta^{-1}=2-Az^2/B$, and the primitive quadratic polynomial
of $\beta$ has leading coefficient $M_0$ and the same constant term.
At the finite places multiplying by a unit makes no change, and
inversion exchanges the two places in each pair of poles and zeros.
The archimedean absolute values are reciprocal. Thus for integers $r,s$
$$
           2h(\beta^r\varepsilon^s)
                  = |r|\log M_0+|rw+sR|.                     \tag{6}
$$

Take a Gauss-reduced basis of the planar lattice
$$
           (rL,rw+sR),\qquad (r,s)\in\mathbb Z^2.
$$
Let its lengths be $H_1\le H_2$ and let
$\gamma_i=\beta^{r_i}\varepsilon^{s_i}$ for the basis rows.
Then
$$
 H_1>0.48,\quad H_2\ge L,\quad H_1H_2\le 2RL/\sqrt3,\qquad
 h(\gamma_i)\le H_i/\sqrt2 .
$$
The pair generates $K$ since its multiplicative group contains
$\varepsilon$. Write $\beta=\gamma_1^{b_1}\gamma_2^{b_2}$.
By taking determinants with the other basis vector,
$$
                |b_i|\le 4\ell H_{3-i}/(RL).
$$
If one exponent vanishes, the other is $\pm1$ by primitivity of
$(1,0)$. Then one length exceeds $\ell$, contradicting the product
bound. Both exponents are therefore nonzero.

We use [Bugeaud–Laurent in the form of Bugeaud, Proposition 1](https://bibliotekanauki.pl/articles/1390902.pdf#page=4).
Let $f$ be the residue degree at 5, $d_0=2/f$ and
$$
 a_i=\max(H_i/\sqrt2,\log(5)/d_0),\quad
 x=\ell/(RL),\quad
 b'=\frac{|b_1|}{d_0a_2}+\frac{|b_2|}{d_0a_1}<12x .
$$
The numbers $\gamma_i$ are $5$-adic units by (5). Invert either as
needed so the difference of two positive powers has valuation
$v(\beta-1)$. The cited inequality gives
$$
 v(\beta-1)\le
 \frac{30(5^f-1)d_0^4}{(\log 5)^4}a_1a_2
 \max\left(\log b'+\log\log5+0.4,\frac{10\log5}{d_0},5\right)^2 .
$$
Here $a_2=H_2/\sqrt2$ and
$a_1\le1.61H_1/(0.48d_0)$. The fraction is below $290$ for
$f=1$ and $110$ for $f=2$. In either case its product with $a_1a_2$
is below $400 RL$. Therefore
$$
              0.42x<400\max(\log(12x)+1,17)^2.
$$
This fails at $x=3\cdot10^5$ and the right side divided by $x$
decreases thereafter. This proves (4).

## Uniform estimate and applications

Take $P\ge1$ integral, $B=31P$ and $1\le A\le3264P$.
Write $T=\sqrt P$, $L_1=\log(200T)$. We claim
$$
            \ell<10^8 T L_1^2.                              \tag{7}
$$
The square case is immediate. Otherwise the field discriminant is
$D_K\le4A$. By the [real quadratic class number formula, Corollary 5.2.8](https://homepage.univie.ac.at/dietrich.burde/papers/burde_71_ant.pdf#page=57),
$$
 R\le\tfrac12\sqrt{D_K}(\log D_K+2)<140 T L_1 .
$$
Indeed the first $D_K$ terms in $L(1,\chi)$ contribute at most
$1+\log D_K$ in absolute value, and the tail at most one by
partial summation since the character has mean zero and period $D_K$.
Now $L\le U<2L_1$, proving (7) from (4). Hence
$$
                T>\frac{\ell}{10^8\log^2(200\ell)}
$$
by considering $T\le\ell$ and $T>\ell$ separately.

* For (1), put $P=g^2(p^2+q^2)$, $c=g(Mp+Nq)/z$ and
  $W=g(Mq-Np)$. Equation (3) holds with $A=4(816P-c^2)$, necessarily
  positive. This argument is independent of the representation of
  $816z^2-31$ as a sum of squares.
* For (2) apply (7) directly to (12) of the
  [Gaussian image](a2-ray24-fourth-root.md#gaussian-image) with
  $P=|\zeta|^2$ and $A=3264P-625\mu^2$, then use its norm comparison.
* For two distinct points of the [ternary lattice](a2-ray24-compact.md)
  with $j=-1$, $q=-3264$ and both $t<0$, let
  $n=9q(v_1-v_2)/2639>0$. Put $Y_i=dk_i+3G$ and $S=d+h^2$.
  Then $Y_i^2-dX_i^2=18HS$ and
  $Y_1Y_2-dX_1X_2=18HS+dHn$. Taking the determinant gives
  $$
      \left(\frac{Y_1X_2-Y_2X_1}{H}\right)^2
        =n(36S+dn)
        =n(36\cdot3264+2639n)(z/2)^2-31n(n+36).
  $$
  The rational square root is integral. Thus (7) applies with
  $P=n(n+36)$, and the separation $n+18$ exceeds the right side
  of (1). For fixed offset the spacing grows effectively with
  the exponent.

The [arithmetic check](../checks/ray24/angular_effective.py) verifies
the numerical margins with rational bounds and the determinant identity.
