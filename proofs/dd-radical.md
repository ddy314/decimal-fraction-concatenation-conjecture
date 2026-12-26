# DD. The radical outside the decimal primes

<a id="result"></a>

## 1. A uniform lower bound

Use the [odd one-digit data](dd-moving-divisor.md#result)
and write
$$
          D=\gcd(B,b),\qquad
          \operatorname{rad}_{10}D=\prod_{\substack{p\mid D\\p\ne2,5}}p .
$$
Assuming [the truncated inequality (V)](window-torus.md#scope),
$$
                 \boxed{t\ll\log(2\operatorname{rad}_{10}D).} \tag{1}
$$
There is no algebraicity or dimension assumption. In
particular, restricting the prime divisors of $D$ to a
fixed finite set gives finiteness, even if their exponents
are arbitrary. Also every unbounded sequence must have a
fixed positive proportion of the logarithmic size of $D$
in primes of bounded multiplicity outside $2,5$. Indeed
the primes occurring with multiplicity greater than $m$
contribute at most $(\log D)/m$ to the logarithmic radical,
and $D\le b<10^t$.

In the remaining case of
[independent denominators](#independent) the radical
must also pay for the full dyadic depth and any deep
extra factor of 5 in the first denominator.

### A coordinate with small truncated denominator

Suppose instead that $t\to\infty$ and
$`\log\operatorname{rad}_{10}D=o(t)`$. Use
[the small field and torus](window-torus.md#scale)
of $T,L,Z$ at scale $t$, as in
[the moving denominator argument](dd-common-moving.md#result).
Take the affine coordinates
$$
       u=TB/c,\qquad v=10b/c,\qquad
       r=\frac{u+v+1}{uv}=\frac{cR}{10T D^2}
$$
and the torus coordinates with their inverses. Include
the projective point by normalizing the affine locus
in the extension it generates, finite by
[projective algebraicity](dd-moving-divisor.md#result).
Write $W$ for this affine normalization.

We still have $\bar\kappa(W)\le0$ by the proof of
[the logarithmic dimension bound](window-torus.md#dimension).
Indeed in that proof one only needs the primes meeting
an affine denominator outside $2,5$ to have total log
weight $o(t)$, with **no multiplicity**. The new coordinate
$r$ satisfies exactly this condition. At every remaining
good prime use properness of the resolution over the
original affine locus. All heights are still $O(t)$.

### Independent $u,v$

If $u,v$ are algebraically independent over $K$, the
surface argument starting with
[the finite cover](dd-moving-surface.md#fibre) now applies.
In detail, affine subadditivity bounds the logarithmic
Kodaira dimension of a geometric generic component by
zero. It is finite over $ruv=u+v+1$, and the ordering at
the sequence gives a real lift over the positive quadrant.
[The branch and real argument](dd-moving-surface.md#branch)
rules out this cover. Here $D$ need not even be algebraic
over $K(u,v)$, since $r$ is already rational in $u,v$.

<a id="curve"></a>

### Relative dimension one

On the geometric generic curve of a resolution of $W$,
all of $u,v,r$ are regular. There are at most two missing
points on the smooth completion by affine subadditivity,
as in [the surface argument](dd-moving-surface.md#fibre).

Compare with the curve of
[the original denominators](dd-moving-ratio.md#result),
using $u,v,p=v(v+1)/u,q=u(u+1)/v$ and the same projective
point. These curves have the very same function field over
the torus, since $p,q,r$ are rational in $u,v$, so their
smooth geometric generic completions agree. The curve with
$p,q$ has two conjugate ends. Both $u,v$ are nonconstant
on it. Indeed if one were constant the relations
$up=v(v+1)$ and $vq=u(u+1)$ would make the other a unit,
impossible with conjugate ends.

Consequently $u,v$ both have poles at both ends on that
completion. These are already two missing points on the
curve for $W$, so $r$ is regular elsewhere. But
$r=1/u+1/v+1/(uv)$ vanishes at both of them. It would
then be zero on the complete curve, a contradiction.
The comparison uses the
[leading ratio argument](dd-moving-ratio.md#primitive)
only on the model with $p,q$, where affine denominators
have small logarithmic size with multiplicities.

### Relative dimension zero

Here [the Laurent conclusion](dd-moving-divisor.md#laurent)
makes $D$ a Laurent polynomial on a divided torus. It has
nonzero constant term and a term of positive limiting
exponent by [the common-divisor bound](dd-dyadic-gap.md#result).
Remove $D=0$ from this torus. Its logarithmic Kodaira
dimension is at most zero by the same truncated-denominator
argument, adjoining $1/D$.

This is impossible. With torus coordinates $s_i$ write
$\theta=\bigwedge_i d\log s_i$. Both $\theta$ and the
wedge replacing one factor by $d\log D$ are logarithmic
top forms on a smooth completion resolving the boundary.
For some $i$ their ratio $s_i(\partial D/\partial s_i)/D$
is nonconstant, since the exponents of $s_i$ are not all
equal in the support. Thus there are two independent log
canonical sections. This completes the proof of (1).

<a id="independent"></a>

## 2. A local inequality for independent denominators

Suppose $B,b$ are algebraically independent over $K$.
Still assuming (V), write $X=B/D$, $Y=b/D$ and
$w=v_2(5(10^tB+b)+c)$. Then
$$
 \boxed{
       w\log_{10}2+v_5(X)\log_{10}5
        \le\log_{10}\operatorname{rad}_{10}D+o(t).
 } \tag{2}
$$
In particular
$$
            w\log_{10}2+v_5(B)\log_{10}5
                    \le\log_{10}D+o(t).
$$
At either high depth one can use $2n$ in place of $w$
in this last inequality.

Take now just the affine locus of $D,X,Y,R$ and the
torus with inverses. With $\theta$ the wedge of the torus
logarithmic differentials use the top form
$$
                \eta=\theta\wedge d\log B\wedge d\log b ,
$$
appending $d\log D$ if $D$ is transcendental over
$K(B,b)$. On a smooth resolution the form is regular
over the open part $D\ne0$. In fact there $B,b$ cannot
vanish together, and at $B=0$ we have $b=-c/10$,
while at $b=0$ we have $B=-c/T$. Thus the residues of
the logarithmic wedges vanish, since $d\log T$ is in
the span of the base logarithmic differentials.

The [top differential test](window-torus.md#volume)
applies with the cost $`\log_{10}\operatorname{rad}_{10}D`$
on its right side, using base ten throughout. To check
truncation here, on the absolute model include $D=0$ in
the enlarged reduced boundary. The form is logarithmic
everywhere, so at the primes dividing $D$ the corresponding
log canonical divisor has nonnegative local height up to
model errors. Thus a prime there costs at most its single
truncated contribution. At every other good prime the
ordinary regularity on $D\ne0$ pays the truncated count
as before. The base and spreading errors have total cost
$o(t)$.

At infinity use the displayed wedge. At 2 replace
$d\log b$ by $d\log(5(10^tB+b)+c)$. The resulting
coefficient expressing $\eta$ is
$$
                     \frac{5(10^tB+b)+c}{5b} ,
$$
of dyadic valuation $w$. At 5 retain the original wedge
unless $5\mid X$. The divisibility $X\mid10b+c$ then
forces $c=5$, and by [the three patterns](dd-odd-windows.md#five)
we have $5\nmid b$ and $v_5(TB+10b+c)=v_5(X)$. Replacing
$d\log b$ by $d\log(TB+10b+c)$ gives coefficient
$(TB+10b+c)/(10b)$ of valuation $v_5(X)-1$. This proves
(2). The last inequality uses
$`\operatorname{rad}_{10}D\le D/5^{v_5(D)}`$.
