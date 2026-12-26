# DD. Projecting along the two gaps on the sphere

<a id="result"></a>

## 1. Neither gap can be algebraic

Assume [(V)](window-torus.md#scope) and use
[the odd one-digit data](dd-moving-divisor.md#result).
Suppose $B,b$ are algebraically independent over the
decimal torus field $K$. Then **both** quantities
$$
                \boxed{m_\pm=\frac{cB}{z}
                           \left(\mathcal R\pm\frac yb\right)}
                \tag{1}
$$
are transcendental over $K$. No numerator is assumed
small, and there is no restriction on the dyadic depth
or the size of $D$.

For instance, suppose $n+\log Y=o(t)$. In this case
independence of $B,b$ requires
$$
                  \liminf\frac{\log_{10} B-k}t>0 . \tag{2}
$$
In fact $zY m_-=cDXY(\mathcal R-y/b)$ is a positive
integer by the [norm denominator](dd-odd-windows.md#growth).
For $`k\ge\log_{10} B-o(t)`$, the
[small-divisor bound](dd-dyadic-gap.md#result) makes $k$
linear in $t$. Then $\mathcal R$ and $y/b$ have base-ten
logarithm $k+o(t)$ and $x/B\le10^{o(t)}$ by the word.
Consequently
$$
       \mathcal R-y/b=\frac{(x/B)^2+(z/c)^2}{\mathcal R+y/b}
                     \le 10^{-k+o(t)} .
$$
This would put $m_-$ in the small field, contradicting (1)
on a suitable subsequence.

<a id="plane"></a>

## 2. A form in two affine coordinates

For either sign write
$$
  f=\frac{cx}{Bz},\quad q=\frac{\epsilon cy}{bz},\quad
  h=\frac{c\mathcal R}{z},\quad W=\epsilon Z,\qquad
  m=B(h-q),\qquad \epsilon\in\{1,-1\}.
$$
Then
$$
  f^2+q^2+1=h^2,\qquad
  TBL f+Wbq+c=(TB+10b+c)h .
$$
Suppose $m$ is algebraic over $K$. We may take $m\in K$
after a fixed division of torus powers. Indeed multiplying
by the leading coefficient of an equation over the Laurent
ring gives an integral element over that ring, with small
denominator outside the decimal primes at evaluation.
Apply [the finite-cover argument](window-torus.md#covers)
to the product and divide back in the function field.

An important consequence is
$$
                         v_2(m)=0,\qquad v_5(m)=o(t). \tag{3}
$$
For the first use the
[primitive sphere](dd-odd-windows.md#depth), which makes
$h$ a dyadic unit and $q$ even after division by the
common dyadic content. For the second use dominance of the
lowest limiting exponent at both primes in the numerator
and denominator of the torus rational function $m$.

Put
$$
       a=B/m=1/(h-q),\qquad j=af,\qquad
       P=Tm,\qquad l=W-10,\qquad d=W+10 .
$$
The sphere gives $2ah=a^2+j^2+1$ and $2aq=a^2+j^2-1$.
Thus the word is
$$
 \begin{aligned}
   \mathcal F&=A(a^2+j^2)-2PLa j+Pa+c+db-2ca=0,\\
   A&=Pa+c-l b,\qquad
   J=\mathcal F_b=d-l(a^2+j^2).
 \end{aligned} \tag{4}
$$
In particular this equation is linear in $b$. The functions
$a,j$ are independent over $K$, also seen directly from
[the sphere image theorem](dd-sphere-image.md#result) by
the displayed inverse formulas.

Write $\theta$ for the torus log volume form. On a smooth
resolution of the locus of the torus and $B,b$ with $j$
in a projective line, projective over the affine coordinates,
use
$$
          \Omega=l\,\theta\wedge\frac{da\wedge dj}{J}.
          \tag{5}
$$
It is a nonzero top form, since $b$ is rational in $a,j$.

### Regularity

Over a constant extension containing $i=\sqrt{-1}$ we have
$$
        \Omega=\frac{1}{2i}\,
                \theta\wedge d\log(a+i j)\wedge d\log J .
$$
The identity follows by wedging modulo base differentials.
Thus (5) is regular at every open vertical divisor over the
torus. Its possible logarithmic residue vanishes since
$\theta$ restricts to zero on that divisor. This observation
allows zeros and poles of $m$ above the torus.

On the geometric generic fibre $a$ is regular. At $j=\infty$
use $j'=1/j$. The two factors $j^2$ from $dj$ and $J$
cancel, leaving denominator $(d-la^2)(j')^2-l$, a unit
there. For finite $j$ we need only consider $J=0$.
This smooth conic in $a,j$ meets $`\mathcal F|_{b=0}=0`$
in finitely many points. Indeed $d/l\ne0$ and the term
$-2PLa j$ odd in $j$ prevents divisibility by $J$.
Thus $a,j$ are algebraic over the torus on any horizontal
divisor in $J=0$. There $a+i j$ is a unit because
$a^2+j^2=d/l\ne0$, and its logarithmic differential
wedged with $\theta$ restricts to zero. The displayed
formula again has no residue. This proves regularity,
including on the resolution.

<a id="finite"></a>

## 3. No loss at the finite places

At either prime $p=2,5$, we can write (5) as a wedge
of log differentials with coefficient of valuation at least
$-o(t)$. In the estimates below we can pass to subsequences
with convergent normalized valuations of the finite list
of nonzero functions in use.

Indeed $v_p(a)\ge-o(t)$ by (3), $b$ is integral and both
$l,d$ have valuation one. If $v_p(j)/t$ has negative limit,
then $-l j^2$ dominates in $J$ and the coefficient
$l a j/J$ from (5) suffices. Otherwise $a,j,b$ are all
integral at $p$ up to losses $o(t)$.

In this case at least one of the three partial derivatives
of $\mathcal F$ has valuation $o(t)$. Suppose all three
have positive limiting depth, where depth is valuation
divided by $t$. All terms containing $P$ have positive
limiting depth by (3). The formula
$$
       \mathcal F_a=P(a^2+j^2+1)+2Aa-2PLj-2c
$$
makes $Aa-c$ have positive limiting depth. Thus $A$ has
depth zero. Then $\mathcal F_j=2Aj-2PLa$ forces $j$ to
have positive depth. Now
$$
     \mathcal F-b\mathcal F_b
          =c((a-1)^2+j^2)+P\big(a(a^2+j^2+1)-2La j\big)
$$
forces $a-1$ to have positive depth. But $\mathcal F_b$
then differs from $d-l=20$ by a quantity of positive
depth, a contradiction.

For the resulting choice of partial derivative use the
other two coordinates in the residue expression (5). This
is legitimate by differentiating (4) modulo the base
differentials. The three possible coefficients, up to
sign, are
$$
          \frac{l a j}{J},\qquad
          \frac{l j b}{\mathcal F_a},\qquad
          \frac{l a b}{\mathcal F_j}.
$$
This proves the claimed local estimates.

<a id="real"></a>

## 4. A strict gain at infinity

Write $e$ for the limiting base-ten exponent at scale $t$,
using upper exponents for estimates, and put
$$
       \beta=e(B)>0,\qquad \lambda=\lim k/t,\qquad
       \nu=\lim n/t,\qquad \sigma=\lambda-2\nu .
$$
By the word and the digit lengths,
$$
   e(|q|)=\sigma,\qquad e(h)=\max(0,\sigma),\qquad
   0<f/h\le(1+o(1))/L,\qquad
   e(f)\le-\min(\lambda,2\nu).
$$
In particular $f$ is bounded, by $h\asymp1+|q|$ and
$|q|\ll L/Z^2$. We have $a=(h+q)/(1+f^2)$ and
$e(a)=\epsilon\max(0,\sigma)$.

The useful expressions for the two partial derivatives are
$$
 \begin{aligned}
       \mathcal F_a/2
          &= aTB + Wb(q-a)-(10b+c)(h-a),\\
       \mathcal F_j/2
          &= (TB+c-l b)j-TB L .
 \end{aligned} \tag{6}
$$
The first follows from $2ah=a^2+j^2+1$ and
$TB(h-L f)=Wbq-(10b+c)h+c$, using $1/a=h-q$.

### The case $\lambda\ge\nu$

Suppose first $\epsilon=1$ and $\nu<\beta$. Then
$a\asymp h$ and the first term in $\mathcal F_a/2$
dominates the other two exponentially. Hence $l j b/\mathcal F_a$
has upper exponent $\nu-\beta+e(f)<0$.

For $\epsilon=1,\ \nu\ge\beta$ use $\mathcal F_j$.
Since $l>0$ and $j/L$ has strictly negative upper exponent
when $\lambda\ge\nu\ge\beta>0$, the positive part of
$(TB+c-l b)j$ is negligible in comparison with $TB L$.
The coefficient $l a b/\mathcal F_j$ has upper exponent
$$
          \nu+\max(0,\lambda-2\nu)-\beta-\lambda<0 .
$$

For $\epsilon=-1$ we have $q<0$, $a\le1/h$ and
$W(q-a)=Z(|q|+a)$. In (6) the last two terms of
$\mathcal F_a/2$ together are nonnegative for large $t$.
Indeed $h-a\le h$ and if $|q|\ge1$ then
$h\le 2|q|$ by the carrier bound, while $Z\ge100$.
If $|q|<1$ then $h<2$ and $a=1/(h+|q|)>1/3$, which
also suffices. Thus $|\mathcal F_a|\ge 2aTB$ and
$l j b/\mathcal F_a$ has upper exponent
$\nu-\beta-\min(\lambda,2\nu)<0$.

### The case $\lambda<\nu$

Here $q$ tends to zero exponentially and $h,a\asymp1$.
The word gives
$$
             Lf=h+O(10^{-\beta t+o(t)}),
$$
since $Z|q|$ has exponent $\lambda-\nu<0$. Consequently
$$
 \begin{aligned}
        e\big(|j-1/L|\big)
            &\le -\lambda+\max(-\beta,\lambda-2\nu),\\
        e\big(|a^2-1+L^{-2}|\big)
            &\le \max(-\beta-2\lambda,\lambda-2\nu).
 \end{aligned} \tag{7}
$$
For the first use $j=f/(h-q)$. For the second use
$a^2=1/h^2+O(|q|)$ and $1/h^2=1-(f/h)^2-(q/h)^2$.

If $\nu>\beta$, the term $Wb(q-a)$ dominates in
$\mathcal F_a/2$ for either sign, with exponent $1+\nu$.
In the residue using $dj\wedge db$ replace $j$ by
$j-1/L$ before using logarithmic differentials. This
leaves the wedge unchanged against $\theta$ and gives
strictly negative upper exponent by (7).

If $\nu\le\beta$, use $\mathcal F_j$ for $\epsilon=1$.
Its absolute value is $\gg TB L$, since $j=(1+o(1))/L$
and $L\ge10$. In the residue using $da\wedge db$ replace
$da$ by
$$
            \frac{a^2-1+L^{-2}}{2a}
                         \,d\log(a^2-1+L^{-2})
$$
modulo base differentials. This gives upper exponent at most
$$
         \nu-\beta-\lambda+\max(-\beta-2\lambda,\lambda-2\nu)<0 .
$$
For $\epsilon=-1$ use the previous lower bound
$|\mathcal F_a|\ge2aTB$ and replace $j$ by $j-1/L$
in the logarithmic wedge. By (7) the coefficient again
has strictly negative upper exponent.

We have a strict gain at infinity and no limiting loss
at either finite prime, contrary to the
[top differential test](window-torus.md#volume) for the
regular form (5). This proves (1).
