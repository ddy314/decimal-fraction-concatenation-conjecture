# A1. The zero displacement at the next pure depth

<a id="result"></a>

## 1. The parity of the first depth

In the [one-step pure family](a1-pure-next.md#result) with
$\delta=g+1$, assume [the height inequality (V)](window-torus.md#scope).
Then **only finitely many lifts have even $e$**.
On [fixed arithmetic rays with a prescribed divisor polynomial](a1-pure-rays.md#result)
the conclusion holds unconditionally. The argument is ineffective.

More precisely, suppose the polynomial identities from those
reductions hold. We already have
$$
  1<\ell<2,\qquad \gamma=\ell/2,\qquad
  L=\ell(e+1),\qquad g=\gamma(e+1)-1,\qquad
  Z_0=k-\kappa(e+1)\le0 .
$$
Here $L=e+\mathrm{digits}(j)$, $\ell,\gamma,\kappa$ are the
limiting ratios of $L,g,k$ to $e$, respectively. We will
show that $q=\gcd(a,d)$ in the
[one-variable notation](a1-pure-next.md#odd) cannot be odd.
Since $q\mid e+1$, this suffices.

<a id="positive"></a>

## 2. The real comparison and the crossing

Suppose $q$ is odd and put $Q=1+M$, $M=10^a s^d$,
$D=d/q$, $A=a/q$, $T=10^A s^D$. By the
[odd factorization](a1-pure-inert.md#factor),
$$
  M=T^q,\qquad Q=J(T)H(T),\qquad j=j_0 J(T)
$$
with monic integral factors of constant term one. Here
$j_0\ge1-o(1)$ at the original argument by $L=\ell(e+1)$
and the [leading coefficient comparison](a1-pure-norm.md#norm).
Set $l_0=\ell q$. This integer is even since
$L=l_0(e+1)/q$ is even when $e$ is even. More generally,
if $q$ is odd and $(e+1)/q$ even, $D$ must be odd by
$\gcd(a/q,D)=1$ and $a=e+1-bd$. Then $l_0D$ is even
as the degree of $W=100G^2$ where $W=10^L$, $G=10^g$.
Thus in either case
$$
   W=T^{l_0},\qquad \deg J=l_0-q\text{ odd},\qquad
   \deg H=2q-l_0\text{ positive and even}.
$$

The polynomial $J$ contains the only real linear factor $T+1$
of $1+T^q$ since its degree is odd. Thus $J(1)=2$, using
$J(1)H(1)=2$ and positivity. At every real $T\ge1$ we have
$$
                J(T)\ge 2 T^{(l_0-q)/2}.
$$
In fact $T+1\ge2\sqrt T$ and a conjugate pair of roots
$\zeta,\bar\zeta$ contributes
$|T-\zeta|^2\ge T|1-\zeta|^2$.

Write $B=MGZ$ and $Z=10^k$. At the real point $B=1$ put
$M=10^{\lambda_b}$, so that
$\lambda_b=(1-Z_0)/(1+\gamma+\kappa)>0$. We claim
$$
                       \lambda_b<1/\ell . \tag{1}
$$
Otherwise $G^2\ge1/10$ and $M\ge M_*=10^{1/\ell}\ge\sqrt{10}$.
Since $W=100G^2$, nonnegativity of
$\Delta=1+B^2-G^2Q^2-2G^2 Qj/W$ gives
$$
 2\ge (1+M_*)^2/10+
      \frac{0.99}{25}\sqrt{10}
        \big(\sqrt{M_*}+1/\sqrt{M_*}\big)>2 .
$$
The last lower bound is increasing for $M_*\ge\sqrt{10}$
and exceeds 2 already at that endpoint. This proves (1).

Now use dyadic weight $1/\ell$ on $M$. In the Gaussian norm
$$
               2\Delta=2+2B^2-(W/50)Q^2-j_0QJ/25 \tag{2}
$$
the first two terms have valuation at least one by (1).
The remaining two have weight zero.

<a id="residue"></a>

## 3. The odd coefficient in the crossing ring

Write the weight on $s$ as $a'/d'$ in lowest terms.
The monomial $W/50$ has even degree and coefficient of
odd valuation, since $W=100G^2$. Consequently $d'$ is
even and $b'=(\deg W)/d'$ odd. As in the
[crossing argument](a1-pure-binomial.md#negative), choose
$u',v'$ with $a'u'+d'v'=1$. In the ring
$\mathbb F_2(t)[\pi]/(\pi^{d'})$ for
$\pi=2^{v'}s^{u'}$ and $t$ the reduction of $2^{-a'}s^{d'}$,
$$
        W/50=t^{b'},\qquad T=\pi^E t^j,\qquad
        E=d'/l_0,\quad j=(D-u'E)/d'.
$$
Here $j$ in an exponent of $t$ is a new integer, local to
this section. Both $E$ and $j$ are integers by comparing
the weight and degree of $T$. Equation (2) gives
$$
      X^2+t^{u'}Y^2+\pi^{d'/2}XY=QJ+t^{b'}Q^2 . \tag{3}
$$
As in (7) of [the first displacement calculation](a1-pure-binomial.md#negative),
$X,Y$ have Laurent polynomial coefficients in $t$.

Since $Q=JH$, the right side vanishes at $t=\tau(\pi^E)$,
where $\tau\in\mathbb F_2[[z]]$ has constant term one and
$$
                  \tau^{b'}H(z\tau^j)=1 .
$$
Existence and uniqueness follow by oddness of $b'$.
The first odd index $r$ of $H$ modulo 2 exists by
squarefreeness, and satisfies $r\le(2q-l_0)/2<l_0/2$ by
reciprocity. It is also the first odd index in $\tau^{u'}$.
Indeed below $r$ the even powers in $H$ give only even
indices after substitution. The first odd coefficient is
preserved under inversion and odd powers.

At $\pi=0$ differentiate (3) with respect to $t$ and set
$t=1$. This gives $Y(1,0)^2=1$. Thus after the substitution
we can divide by $Y^2$ and obtain
$$
       \pi^{-d'}\tau(\pi^E)^{u'}
          =\zeta^2+\zeta\pmod{\mathbb F_2[[\pi]]},\qquad
       \zeta=\pi^{-d'/2}X/Y . \tag{4}
$$
The coefficient at distance $d'-rE=(l_0-r)E$ below zero
is one. This distance exceeds $d'/2$, and its half is
not a multiple of $E$ since $l_0-r$ is odd. It is thus
the only distance on the left with its odd part.
On the right, the sum of coefficients at distances of
any fixed odd part is zero, since each term of negative
degree contributes twice. This contradiction completes
the proof.
