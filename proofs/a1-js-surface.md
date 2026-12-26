# A1. The sphere image on the two high JS shells

<a id="result"></a>

## 1. The third denominator at 5

Assume [the truncated height inequality (V)](window-torus.md#scope).
On either [first JS shell with pure second denominator](a1-js-high.md#result),
**there are only finitely many lifts with**
$$
       n_3>2g,\qquad v_5(b_3)\le\nu+g,\qquad b_2=10^\nu .
$$
Thus the restriction on $k$ in the
[small-depth calculation](a1-js-high.md#independent)
can be removed. The bound is ineffective.

We use the notation and equations (1)–(6) of the
[affine conic argument](a1-js-high.md#depth). Work along
a hypothetical infinite sequence at scale $k$, with
$K=F(\mathbb T)$ the decimal torus field. By the preceding
reductions we may take
$$
 \begin{gathered}
     d_2>g,\quad 0\le d_5<m,\quad a_2=m-d_2\ge2,\quad
     \max(i,f)\ge\nu,\qquad n>2g,\\
     b=b_1=H-w,\quad E=10^\nu,\quad
     v=b_3/10^{m+\nu}=j/X,\quad P=10b+1,\\
     B=b/(2^i5^f),\quad D=\gcd(B,j),\quad J=j/D .
 \end{gathered}
$$
Here $x,y,z$ denote the three numerators. The four functions
$$
          b,\quad v,\quad bP/v,\quad v(1+v)/b \tag{1}
$$
are integral outside $S=\lbrace\infty,2,5\rbrace$. Recall
$$
 \begin{gathered}
 a=Ex/b,\quad W=z/(GTv),\quad R=E\mathcal R,\qquad
 Q=a^2+y^2,\qquad C=(Lx+y)/G,\\
 a^2+y^2+W^2=R^2,\qquad
 10b(Za-R)=v(R-W)+R-y/G,\qquad (P+v)R=C+vW,\\
 y=\lambda x+c,\qquad \lambda=EZ/H,\qquad
 c=10^s(w/10^r-C_*),\\
 C_*=\tfrac12+10^{-r-1}(1-G^{-1})+\mathcal K10^{-N}.
 \end{gathered} \tag{2}
$$
The [dependent case](a1-js-high.md#circle) already gives
$d_5>g$. We work with **$b,v$ independent over $K$**.
Without assuming $d_5\le g$, we will prove
$$
 \boxed{\operatorname{trdeg}_K K([a:y:W:R])=2,\qquad
        4k-\nu+\beta e\le h+\log_{10}J+o(k),}
 \tag{3}
$$
where $`\beta=\log_{10}5`$ and
$$
       e=\begin{cases}v_5(Q)& f=\nu,\\0& f\ne\nu.\end{cases}
$$
The height estimate in (3) comes from a differential on the
sphere. For this we must first show that the projective map
does not collapse the surface to a curve.

<a id="image"></a>

## 2. Three missing points over a proposed direction curve

Take the affine locus with (1), $x,y,z$ and the torus powers
and inverses. Its function field is algebraic over $K(b,v)$
by [projective algebraicity](a1-js-high.md#affine).
Its logarithmic Kodaira dimension is at most zero by
[the dimension bound](window-torus.md#dimension).
The same upper bound holds for a component of the geometric
generic fibre over the torus by
[Fujino, Corollary 1.6](https://arxiv.org/pdf/1406.2759)
and the [corrigendum](https://arxiv.org/pdf/1904.11639),
as in [the affine surface argument](dd-moving-surface.md#fibre).
Use the relative algebraic closure $K'$ of $K$ in the full
field as constants before passing to the geometric component.

Put
$$
       p=a/y,\qquad q=W/y,\qquad l=R/y .
$$
The function $p$ is nonconstant over $K'$. Otherwise
$y(1-b Z p/H)=c\ne0$ would make $x,y$ algebraic over
$K(b)$, contrary to [the unit test](a1-js-shells.md#unit).

Suppose the three functions generate a curve and let
$\mathcal C$ be its smooth projective model. On this curve set
$$
  B_0=\frac{H}{Zp},\qquad B_1=\frac{l-G^{-1}}{10(Zp-l)},\qquad
  \mu=\frac{10(Zp-l)}{l-q}.
$$
The denominators are nonzero by (2) and positivity at the
sequence. The surface field over $K'$ is $K'(\mathcal C)(b)$.
Indeed $b$ is transcendental over the curve field, and
$$
       y(1-b/B_0)=c,\qquad v=\mu(b-B_1) . \tag{4}
$$
These identities recover the remaining coordinates.
Generically on $\mathcal C$ the affine model therefore
misses $b=\infty$ and $b=B_0$. It will also miss $b=B_1$.

### The intercept is nonconstant

On a smooth resolution over the affine locus, off $b=x=0$,
some divisor with $b=v=0$ must dominate the torus.
Otherwise
$$
                \eta_0\wedge d\log b\wedge d\log v
$$
would be regular there, with $\eta_0$ the torus log volume.
In fact the only possible poles lie over $b=v=0$
by [the common-prime calculation](a1-js-torus.md#differential),
and the base wedge kills vertical residues. Removing the
common zero locus costs $o(k)$ by reducedness
[as in the conic argument](a1-js-high.md#affine).
Using $d\log w$ instead of $d\log b$ at infinity would give
a gain of $2k$ in decimal logarithms with no other cost,
contrary to (V).

Along this divisor $a$ has a pole and $R$ is regular by (2).
If $B_1$ were constant, every nonzero element of $K'$ would
have order zero on the divisor, since its valuation is trivial
on $K$. But
$$
             (10B_1+1)R=10B_1 Z a+y/G
$$
is impossible there for $B_1\ne0$, and $B_1=0$ is excluded
by $R>y/G$ at the sequence. This proves nonconstancy.
Thus over the generic direction the last relation in (4)
excludes $b=B_1$ by regularity of $bP/v$.

### The two finite points differ

The identity $B_0=B_1$ would give
$$
             (Z a+10H y)R=(10H+G^{-1}) Z a y.
$$
At 2, $y$ is a unit and $R$ has depth $-d_2<-g$.
Hence $Z a$ must have depth $h+1$, requiring
$$
              v_2(x)=k+r+1+i-\nu. \tag{5}
$$
If $i\ge\nu$ this contradicts oddness of $x$.
Otherwise $f\ge\nu$, so by
[the prefix bounds](a1-js-high.md#result)
$$
             k+r-\nu\ge k-\alpha\nu-o(k)\gg k,\qquad
             \alpha=\log_{10}2.
$$
Here we used $\beta\nu\le2k-g+o(k)$ and $2\alpha<\beta$.
Thus $s<r+g+1=N$. By [JS5](a1.md#a1-04),
$x\equiv\mathcal K-1\bmod 10^{\min(g,k+r-\nu)}$.
Since $5\mid b$, this excludes $\mathcal K=1$.
The other slots have $\mathcal K\le5$, hence $v_2(x)\le2$
for large $k$, again contradicting (5).

<a id="forms"></a>

## 3. Logarithmic forms from the missing points

Extend the constants to an algebraic closure and resolve
the surface over the affine model with a morphism to
$\mathcal C$. For $j=0,1$ consider forms
$$
             d\log(b-B_j)\wedge\omega_j, \tag{6}
$$
where $\omega_j$ is a differential on the curve. With at
most simple poles on the curve these are logarithmic on a
compactification resolving the boundary. Indeed a pullback
of a logarithmic differential on a curve is logarithmic,
and in a wedge at most one factor can contribute a
logarithmic differential of a local uniformizer.

Whenever $\omega_j$ is regular at a point of the curve,
(6) is regular on the open model above that point. In fact
zeros or poles of $b-B_j$ are confined to fibres over
points of $\mathcal C$ by the three missing points of
Section 2. The pullback of a regular differential on the
curve kills the corresponding residue.
This already rules out positive genus. A nonzero holomorphic
differential in both forms would give two independent
logarithmic canonical sections, contrary to the dimension
bound. Independence follows from $B_0\ne B_1$ and the
transcendence of $b$ over the curve field, since on the
generic fibre the coefficients of $db$ are
$1/(b-B_0)$ and $1/(b-B_1)$.

Now the curve has genus zero. At a pole of $B_j$ we can
allow a simple pole of $\omega_j$. Indeed in the wedge
we may replace $d\log(b-B_j)$ by $d\log(1-b/B_j)$,
whose argument restricts to 1 on every open divisor above
that point. Thus two distinct poles of $B_j$ give a
nonzero form by choosing a differential on the projective
line with simple poles at those two points.

The function $B_1$ has at least two distinct poles.
At any pole the projective point satisfies $Za=R$ in
homogeneous notation. A single pole would be rational
over $K'$. Since $K'$ is ordered, this would give
$Z^2-1$ as a sum of two squares over $K'$.
Specializing in the rational sequence field is impossible
since $Z^2-1\equiv3\bmod4$. Indeed the sum of two integral
squares cannot be $3\bmod4$, and an even common denominator
would make both numerators even in lowest terms.
This also shows that $B_1$ has no $K'$-rational pole.

If $B_0$ has two distinct poles we are done. Otherwise
its single pole is rational over $K'$ and hence is not a
pole of $B_1$. The functions have no common poles.

### A collision of the two finite points

There must now be a point $t_*$ with $B_0=B_1$ finite,
at which either this common value is nonzero or
$$
         \operatorname{ord}_{t_*}(B_0-B_1)>
         \min(\operatorname{ord}_{t_*}B_0,
              \operatorname{ord}_{t_*}B_1)>0. \tag{7}
$$
Indeed the total degree of the zeros of $B_0-B_1$ is
$\deg B_0+\deg B_1$ since the poles are disjoint.
Without such a point, the total would be at most
$\min(\deg B_0,\deg B_1)$.

We claim that on every open divisor above $t_*$ the function
$$
                        \frac{b-B_0}{b-B_1}
$$
is a unit with value 1 in the residue field.
If the common value is nonzero, it suffices to show that
$b$ cannot specialize to it. Otherwise $c=0$ by (4), so
the common value would have to be
$b_c=H-10^r C_*>0$. At $t_*$ we would then have
$p=H/(Z b_c)>1/Z$. If $l$ had a pole, $B_1$ would
specialize to $-1/10$, impossible. Thus $l,q$ are finite
and $l-q\ne0$ by $l^2-q^2=1+p^2$. Hence $\mu$ is finite.
By (4), $v=0$ on the divisor, contradicting regularity
of $bP/v$ at $b=b_c$.

If the common value is zero, condition (7) makes the
two orders of vanishing equal. At any divisor above $t_*$
with $b=0$, $c$ is a unit. By regularity of $y$ and (4),
the order of $b-B_0$ is at most that of $B_0$ there.
The pullback of $B_0-B_1$ has strictly larger order,
proving the claim also in this case. When $b\ne0$ it is
immediate.

Choose a pole of each $B_j$. Take $\omega_0,\omega_1$
with simple poles at the respective chosen pole and $t_*$,
and opposite nonzero residues to each other at $t_*$.
The **sum** of the two forms (6) is regular on the open
model. At $t_*$ the polar part uses the logarithmic
differential of the ratio just considered, with constant
specialization. Thus the residue vanishes. This sum is
independent of the earlier form using just the two poles
of $B_1$, again by the distinct $db$ coefficients.
We have obtained two logarithmic canonical sections in
every case. This contradiction proves the dimension
assertion in (3).

<a id="area"></a>

## 4. The area form

On the original affine locus over the torus take a
resolution, resolving the projective map as well. We use
the nonzero top differential
$$
 \Omega=\eta_0\wedge
        \frac{a\,dy\wedge dW+y\,dW\wedge da+W\,da\wedge dy}{R}.
 \tag{8}
$$
It is nonzero by Sections 2–3. In fact the second factor is
$`(y^3/R)\,d(W/y)\wedge d(a/y)`$, and $R/y$ is algebraic
over the two ratios by the sphere.

On the sphere we may use any one of $a,y,W,R$ in the
denominator and the other three in the alternating
numerator, with the appropriate signs. This follows
by differentiating the quadratic equation. The form
has weight two under common scaling, since derivatives
of the scaling factor cancel in the alternating numerator.

### Poles outside the three places

Remove $b=x=0$ and $v=z=0$ as in the
[affine conic proof](a1-js-high.md#affine). This costs $o(k)$.
Where $b,v$ are units the four sphere coordinates are
regular. Even when all four vanish at a divisor we may
divide first by the coordinate of least order, use that
chart, then restore the square of the scaling factor.
Thus (8) is regular there.

At all remaining open divisors at most a simple pole is
possible.

* At $b=v=0$ the functions $R,y$ are regular while $a,W$
  have poles of equal order, since $b/v,v/b$ are units
  by (1) and $x,z$ do not vanish. Use the chart with $W$
  in the denominator. Its numerator uses $a,y,R$, so
  factoring out $a$ and using $d\log a$ gives the claim.
* At $b=0$ with $v$ a unit, $a,R$ have poles of equal
  order and $y,W$ are regular. Use the displayed chart
  and $d\log a$.
* At $v=0$ with $b$ a unit, $W,R$ have poles of equal
  order and $a,y$ are regular. Use the displayed chart
  and $d\log W$.

The reasoning works on any further resolution. Hence
the [truncated outside cost](a1-js-torus.md#differential)
is at most
$$
            \log_{10}\operatorname{rad}(BJ)+o(k), \tag{9}
$$
because away from $S$ one counts the union of the prime
divisors of $b$ and $v$.

### A fourth-order cancellation at infinity

The first-order contribution of $w/H$ cancels in $a/y$.
Indeed $y=L(1+O(Z^{-2}))$ and $c/L=w/H-C_*/Z^2$, so
$$
 \frac{a}{y}
   =\frac{H}{Zb}\left(1-\frac c y\right)
   =\frac{1+C_*/Z^2}{Z}+O(Z^{-5}).
$$
The main term is in $K$. In the wedge with $\eta_0$ we
can therefore differentiate the remainder instead, then
write its differential in logarithmic form. This gains
$5k-O(1)$ in decimal logarithms. Also
$$
         W/y\asymp 10^{-k-2g},\qquad y^3/R\asymp L^2.
$$
The total gain in (8) is at least $4k-2\nu-O(1)$.

### The two finite places

At either $p=2,5$ the ratio $W/R$ is a unit and $y$ is
a unit by the depth data. Writing the differential factors
logarithmically in (8) gives a gain of at least
$v_p(a)\ge\nu-v_p(b)$ in valuation units.
At 5 when $f=\nu$ we can gain $e$ instead of zero.
Use the identities
$$
          da\wedge dy=\frac{1}{2a}\,dQ\wedge dy,\qquad
          a\,dy-y\,da=\frac Qa\,dy-\frac{y}{2a}\,dQ .
$$
Here $a$ is a unit and $`dQ=Q\,d\log Q`$.
Thus the [top differential inequality](window-torus.md#volume)
and (9) require
$$
 \begin{aligned}
       4k-2\nu+\nu-\alpha i-\beta f+\beta e
         &\le\log_{10}\operatorname{rad}(BJ)+o(k)\\
         &\le h-\alpha i-\beta f+\log_{10}J+o(k).
 \end{aligned}
$$
This proves (3).

<a id="finish"></a>

## 5. Excluding $d_5\le g$

Now suppose $d_5\le g$. Then $f=\nu$ and
$e\ge n-2d_5$ by the [5-adic identity](a1-js-high.md#depth).
Use $\gamma=1-\alpha/3$. The
[plane and common-prime bounds](a1-js-high.md#independent)
give
$$
         \beta e\le k+\alpha\nu+o(k),\qquad
         \log_{10}D\ge2k-o(k).
$$
Since $a_2\le2m/3$,
$$
       \log_{10}j\le \gamma(g+n)-\beta d_5-\nu .
$$
Substituting these bounds in (3) with $J=j/D$,
$$
 \begin{aligned}
      4k-r+\beta e
        &\le \gamma(g+n)-\beta d_5+o(k)\\
        &\le 2g+\gamma e+o(k),
 \end{aligned}
$$
where $n\le e+2d_5$, $d_5\le g$ and $3\gamma-\beta=2$.
This implies
$$
          2k-g\le(\gamma-\beta)e+o(k)
          \le \frac{2\alpha}{3\beta}(k+\alpha\nu)+o(k).
$$
But $\beta g\le\beta\nu\le r+o(k)\le2k-g+o(k)$.
Consequently the right side is at most
$$
        \frac{2\alpha}{3\beta}
        \left(\frac{1+\beta}{2\beta}+\frac{\alpha}{\beta}\right)
        (2k-g)+o(k)<0.48(2k-g)+o(k).
$$
This is impossible since $2k-g\gg k$. It proves the
finiteness assertion.
