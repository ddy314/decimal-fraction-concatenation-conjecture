# A1. The divisor over the odd part of the degree

<a id="result"></a>

## 1. An obstruction for the zero displacement

Consider [the one-step family](a1-pure-next.md#result)
$\delta=g+1$. Work on the polynomial identities, which require
$$
   R=0,\quad 1<\ell<2,\quad \gamma=\ell/2,\quad
   0<\kappa\le2\ell,\quad e\text{ odd}
$$
by the [binomial test](a1-pure-binomial.md#finish) and the
[even-depth exclusion](a1-pure-zero.md#result). The upper bound
on $\kappa$ follows from the same second-coordinate gap (8)
used in the binomial test.

With $M=10^a s^d$, let $q$ in **this note** be the odd part
of $\gcd(a,d)$. Put $A=a/q$, $D=d/q$, $T=10^A s^D$,
$Q=1+M=1+T^q$ and $l=\ell q$. By
[the cyclotomic degree bound](a1-pure-next.md#odd), $l$
is integral. We show that the following is impossible:
$$
      \boxed{\quad j=j_0 J(T),\qquad J\in\mathbb Q[T],\qquad
                         J(0)=1 .\quad} \tag{1}
$$
All arguments below are unconditional once the identities
hold. In (1) both $J$ and $H=Q/J$ have integer coefficients,
are reciprocal and monic, and have constant term one. Indeed
they are products of monic cyclotomic factors since $J\mid Q$.
They are coprime and squarefree modulo 2 by oddness of $q$.
Their degrees are $l-q$ and $2q-l$, respectively.

If $l$ is even the proof in
[Sections 2–3 of the zero-displacement test](a1-pure-zero.md#positive)
works as written. After establishing $l$ even, that proof
only needs (1), $q$ odd and $W=10^L=T^l=100G^2$ with $G=10^g$.
In particular the integers denoted by $E,j$ in its crossing
calculation do not require $\gcd(A,D)=1$.
We take $l$ **odd** for the rest of this note.

<a id="crossing"></a>

## 2. The second term at the crossing

As before put $B=MGZ$ with $Z=10^k$. For dyadic weight
$\lambda$ on $M$, write
$$
  \lambda_b=\frac{1-Z_0}{1+\gamma+\kappa},\qquad
  v(B)=(1+\gamma+\kappa)(\lambda-\lambda_b),
                   \qquad Z_0=k-\kappa(e+1).
$$
Use the weight $\lambda=1/\ell$. Then
$$
  \beta=v(2B^2)=1+2(1+\gamma+\kappa)(1/\ell-\lambda_b)>1/2 .
  \tag{2}
$$
In fact if $\lambda_b\ge1/\ell$ the
[real bound](a1-pure-norm.md#comparison) gives
$$
       (1+10^{\lambda_b})^2<20,\qquad
       1/\ell\le\lambda_b<13/24 .
$$
Here $G^2=10^{\ell\lambda_b-2}\ge1/10$ at the real point.
Now $1/\ell>1/2$ and $1+\gamma+\kappa<6$ prove (2).

Use [the crossing ring](a1-pure-zero.md#residue) for the
weight $a'/d'$ in lowest terms on $s$. Write
$$
 \begin{gathered}
  b=(\deg_s W)/d',\qquad E=d'/l,\qquad
  a'u+d'v'=1,\quad j'=(D-uE)/d',\\
  \pi=2^{v'}s^u,\qquad t=\text{reduction of }2^{-a'}s^{d'} .
 \end{gathered}
$$
As in that calculation $d'$ is even and $b,u$ are odd.
We have $T=\pi^E t^{j'}$, $W/50=t^b$ in the ring
$\overline{\mathbb F}_2(t)[\pi]/(\pi^{d'})$. In particular
$E,j'$ are integers. Also $b=D/E$, so
$j'=(b-u)/l$ is even because $l$ is odd. The norm equation is
$$
          X^2+t^u Y^2+\pi^{d'/2}XY
          = QJ+t^b Q^2+\pi^I t^c,\qquad I=d'\beta .
          \tag{3}
$$
Here $c=(2(d+f+p)-uI)/d'$ with $f,p$ the degrees of $G,Z$.
The last term represents $2B^2$ and vanishes when $I\ge d'$.

For any $\theta$ with $\theta^b=1$ put $z=\pi^E$ and take
the series $\tau=\tau(z)$ with constant term $\theta$ satisfying
$$
                         \tau^b H(z\tau^{j'})=1 .
$$
It exists uniquely by oddness of $b$. Set $T_0=z\tau^{j'}$,
$Q_0=1+T_0^q$. Then the right side of (3) vanishes at
$$
              t=\tau\big(1+\pi^I\tau^{c-b}/Q_0^2\big).
$$
Indeed $j'$ is even and $2I>d'$, so $T$ is unchanged from
$T_0$ in the truncated ring. The change in $t^b Q^2$ is
exactly $\pi^I\tau^c$ by oddness of $b$, cancelling the last
term. The initial value vanishes by $\tau^b H(T_0)=1$.

As in the [preceding crossing](a1-pure-zero.md#residue),
differentiation at $\pi=0$ gives $Y(\theta,0)\ne0$ since
$u,b$ are odd. The coefficients in $t$ may be taken Laurent
polynomials. Division by $Y^2$ and by $\pi^{d'}$ shows that
the following expression agrees with $\zeta^2+\zeta$ up to
a series of nonnegative order:
$$
           \pi^{-d'}\tau^u+
              \pi^{I-d'}\tau^{u+c-b}/Q_0^2 . \tag{4}
$$

### The two leading distances

For a Laurent series in characteristic two call $j>0$ the
distance of its term of degree $-j$. If the negative part
comes from $\zeta^2+\zeta$, the coefficients at distances
$2^i j$ for any fixed odd $j$ sum to zero **after** taking
their $2^i$-th roots. This follows by cancellation of the
two contributions from each term of $\zeta$.

The first summand of (4) has distances that are multiples
of $E$, of which $d'=l E$ is the largest. It is the only
such distance with its odd part since $l$ is odd. Hence
$I<d'$ and some distance from the second summand must
equal $d'/2^h$ with $h\ge1$. In particular $v_2(d'-I)<v_2(E)$.
All distances of the second summand now have this same
valuation. Its largest distance $d'-I$ needs a matching
one from the first summand. Thus $2^h(d'-I)\le d'$ with
$h=v_2(E)-v_2(d'-I)$, proving
$$
              d'-I=d'/2^h,\qquad
              \theta^{2^h(u+c-b)}=\theta^u . \tag{5}
$$
Here $h\ge2$ by (2). The equality of coefficients holds
for all $b$-th roots $\theta$. Consequently
$$
      P=\frac{2^h(u+c-b)-u}{b}
$$
is an odd integer. In particular $\lambda_b>1/\ell$ by
(2), so the degree $r=2q-l$ of $H$ satisfies
$$
                         0<r<q/5 . \tag{6}
$$

<a id="series"></a>

## 3. The principal part in one variable

Take $\theta=1$, so all the series of (4) are over
$\mathbb F_2$. Replacing the second summand by its
$2^h$-th power changes (4) by an expression of the form
$\xi^2+\xi$, by telescoping. Using (5) we obtain
$$
             z^{-l}\tau^u\big(1+\tau^{bP}/Q_0^{2^{h+1}}\big).
$$
This still has negative part of the form $\zeta^2+\zeta$
over $\mathbb F_2((z))$. Indeed substitution $z=\pi^E$
preserves and reflects the zero-sum condition on each
odd part. Over $\mathbb F_2$ this condition suffices by
successively reducing any even distance to its half.
We can also change parameter from $z$ to $T_0=z\tau^{j'}$
since its linear coefficient is one. Using $lj'=b-u$ and
$\tau^b H(T_0)=1$, and writing $t$ now for $T_0$, we find
that
$$
            t^{-l}\left(\frac1H+\frac1{H^{P+1}}\right)
                          \tag{7}
$$
must have this same property. The factor $Q_0^{2^{h+1}}$
can be omitted since $2^{h+1}q>l$.

### The first half of the coefficients

Write
$$
       H=A_0^2+t B_0^2,\qquad w=(l-1)/2,\qquad K=(P-1)/2 .
$$
Here $A_0(0)=1$ and by reciprocity
$B_0=t^{(r-1)/2} A_0(1/t)$. The two are coprime by
squarefreeness of $H$. Replace the square
$(t^{-w} B_0/H)^2$ in (7) by its square root. We obtain
$$
      \frac{t^{-w} B_0}{H}+
      \frac{t^{-l}}{H^2}\big(A_0^2+H^{-2K}\big) . \tag{8}
$$
The second summand has only odd distances. Above distance
$w$ these have no possible partner. Thus
$$
          \operatorname{ord}_0(A_0+H^{-K})\ge(l-w)/2 .
$$
It follows that $K$ is even and $A_0$ is a square. To see
this, differentiate $A_0 H^K$. The polynomial
$H A_0'+K A_0 H'$ must vanish, since its degree is at most
$3r/2-1$ and its order is at least $(l-w)/2-1$, larger by
(6). If $K$ were odd this would imply $H\mid A_0$ since
$H$ is squarefree. Thus $K$ is even and $A_0'=0$.

### A second comparison

The odd-distance part of the first summand of (8) is
$t^{1-w}B_0^3/H^2$. Indeed $t^{-w}B_0$ has only even
exponents by the formula for $B_0$, since $q$ is odd,
$w=q-(r+1)/2$ and $A_0$ is a square. The even-distance
part of (8) can contribute only at distances at most $w/2$
after taking its square root. Thus
$$
        H^{-2K}=A_0^2+t^{l-w+1}B_0^3
                  \pmod{\text{order at least } l-w/2}. \tag{9}
$$
The right side has degree at most $q+r<l-w/2$ by (6).
The supports of its two summands are disjoint.

If $K=0$ this is already impossible. Otherwise put
$s_0=v_2(2K)\ge2$. The left side has only exponents
divisible by $2^{s_0}$. Hence the exponents of $B_0^3$
are in a single class modulo $2^{s_0}$, and so are those
of $B_0$. Indeed remove the lowest monomial of $B_0$
and compare the first exponent outside the multiples of
$2^{s_0}$ in its cube. Reciprocity now shows that every
exponent of $A_0$ is divisible by $2^{s_0}$.

Suppose $A_0$ is nonconstant and let $a_0$ be its first
positive exponent. Then the first nonconstant exponent
on the right of (9) is $2a_0$. On the left it is
$2^{s_0}$ times the first positive exponent of $H$.
That exponent of $H$ is either $2a_0$, which is too large,
or an odd number, which gives a different dyadic valuation
since $2^{s_0}\mid a_0$. This contradiction gives $A_0=1$.

### The binomial case

Now $H=1+t^r$, so $r\mid q$. The first positive exponent in
(9) gives $2^{s_0}r=q+r$. Thus $n=q/r=2^{s_0}-1>5$ by (6).
Use $X=t^r$ in (7), again preserving the odd-part test.
The expression becomes
$$
       X^{-(2n-1)}\big((1+X)^{-1}+(1+X)^{-2-2K}\big).
$$
Up to degree $2n-2$ one has $(1+X)^{-2K}=1+X^{n+1}$,
since $v_2(2K)=s_0$. Consequently the negative part
has coefficient one at all even distances from 2 through
$2n-2$, and at the odd distances from 1 through $n-2$.
Choose an odd $j$ with $(n-1)/4<j\le(n-1)/2$. Such a
choice exists for $n=7$ by taking 3, and for $n\ge15$
by the interval length. The coefficients at $j,2j,4j$
are all one and there is none at $8j$ or beyond.
This contradicts the zero sum for this odd part and
proves the exclusion (1).
