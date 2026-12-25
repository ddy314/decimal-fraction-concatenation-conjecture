# A1. The low tails on both first shells

<a id="result"></a>

## 1. Removing the first-block hypotheses

Use the [first curvature and radius shells](a1-contact-windows.md#shells)
with $b_2=10^\nu$, $\nu=k-g+s-1$, $m=m_3$, $n=n_3=m-g$,
$d_p=v_p(b_3)-\nu$ and $i=v_2(b_1)$, $f=v_5(b_1)$.
Assume [the height inequality (V)](window-torus.md#scope).
In the range
$$
                n\le2g,\qquad d_5\ge0 \tag{1}
$$
**all but finitely many lifts have $i,f<\nu$.**
In particular the radius shell and the part $k\ge g$
of the curvature shell are finite in (1).
The other curvature lifts in (1) have the
[fixed polynomial description](a1-js-polynomial.md#result)
up to a finite set. There is no effective cutoff.
The condition $d_5\ge0$ holds automatically unless $f=\nu$.
We retain the possibility $d_5=0$ in the proof.

Write
$$
 \begin{gathered}
 h=2k+r,\quad H=10^h,\quad b=b_1=H-w,\quad P=10b+1,\\
 E=10^\nu,\quad G=10^g,\quad Z=10^k,\quad T=10^n,\quad
 A=10bZ,\quad B=b/(2^i5^f),\\
 a_p=m-d_p,\quad X=2^{a_2}5^{a_5},\quad V=j/X=u/E,\quad
 b_3=E2^{d_2}5^{d_5}j,\quad (j,10)=1,\\
 U=w/H,\quad D=\gcd(B,j),\quad J=j/D,\qquad
 \alpha=\log_{10}2,\quad\beta=1-\alpha .
 \end{gathered}
$$
On a hypothetical infinite sequence with $\max(i,f)\ge\nu$,
the [prefix bound](a1-shell-depth.md#result) gives
$$
 \begin{gathered}
 \alpha i+\beta f\le r+o(k),\quad
 \log_{10} B\ge 2k-o(k),\qquad
 0<w\le10^r/2,\qquad \nu\ge g+1,\\
 2g+1\le3k,\qquad r\le\min(2k-g,3g),\qquad g\asymp k .
 \end{gathered} \tag{2}
$$

### Depths

The [dyadic alternatives](a1-shell-depth.md#low) are
independent of $f$. One has $0<d_2\le m$, with equality
at the upper end only when $i>\nu+m$.
At 5 a third-block depth below $\nu$ requires $f=\nu$,
since otherwise a unique prefix maximum would exceed the
valuation of the denominator word. For $f<\nu$ equality
$d_5=0$ is [impossible](a1-contact-windows.md#complement).

For now $X$ could have a negative exponent of 5. In all
cases $X=Ej/u>E$. Thus $n\ge2$ under (1). With $d_2=m$
we have $a_2=0$. With $d_2=m-1$ we have $a_2=1$.
For $d_2\le m-2$ use the dyadic part of
[the depth comparison](a1-contact-windows.md#complement).
When $d_2\le g$ it gives $2d_2\ge n$, and for $d_2>g$
this is immediate by (1). Hence in all cases $a_2\le2g$.
Consequently $d_5\ge m$ is impossible, since then
$X\le2^{2g}<E$.

The denominator word has 5-adic depth $\nu+d_5$ and
the numerator word is a unit there. If $f>\nu+d_5$ the
unique first maximum is impossible. If $f=\nu+d_5>\nu$,
the cleared sphere would make the sum of two nonzero
squares a nonzero square modulo 5, impossible. Thus apart
from $f=\nu$, $d_5=0$, the third maximum at 5 is unique.
In particular (5) of [the exceptional depth proof](a1-shell-depth.md#low)
holds now, including
$$
    j\mid BP,\qquad B\mid j(X+j),\qquad X^2>B E/(1+1/E). \tag{3}
$$
Since $X\le10^{g+n}$, (2) and (3) give $n\gg k$.

When $f\ne\nu$ and $d_5\le g$, the right side of the
[depth identity](a1-contact-windows.md#complement)
has 5-adic depth $2(d_5-\max(f-\nu,0))$ by the unequal
prefix depths. Its left side has depth at least $n$.
Thus $2d_5\ge n$, also true if $d_5>g$.
For $f=\nu$ we keep only $a_5\le m\le3g$. We have proved
$$
 \begin{array}{ll}
 f\ne\nu: & a_5\le2g,\quad \log_{10} j\le2g-\nu,\\
 f=\nu:   & a_5\le3g,\quad \log_{10} j\le(2+\beta)g-\nu .
 \end{array} \tag{4}
$$

<a id="plane"></a>

## 2. The plane and the equality of costs

Use the [sequence fields](window-torus.md#scale) at scale $k$.
If $U,V$ are independent over the small field, the
[normalized plane differential](a1-js-polynomial.md#plane)
on $1-U,V,V(1+V)/(1-U)$ gives
$$
                   2k\le\log_{10}j+o(k). \tag{5}
$$
Thus $f=\nu$ by (4). Now
$$
 (1+\beta)g\le g+\beta\nu
   \le g+r+o(k)\le2k+o(k)
   \le(2+\beta)g-\nu+o(k)\le(1+\beta)g+o(k).
$$
All inequalities are equalities up to $o(k)$.
In particular
$$
 \nu=g+o(k),\quad r=\beta g+o(k),\quad i=o(k),\quad
 \log_{10}B=\log_{10}j+o(k)=2k+o(k).
$$
We handle this equality case without presuming a lower
bound on $D$. Write $\eta_0$ for the wedge of logarithmic
differentials of a torus basis.

Since $h>\nu$ in this equality case, $5^\nu$ divides $w$.
It follows that $w/5^\nu$ has small height. Enlarge the
decimal torus to include $5^\nu$.
The latter contributes an independent direction, since
its valuations at 2 and 5 differ by a positive multiple
of $k$ and the decimals have equal valuations.

Here and below we may form a torus from positive units
$2^c5^d$ with $|c|+|d|=O(k)$ by taking a basis modulo
small units. A list of monomials with distinct limiting
valuation pairs is linearly independent over the small
field. Indeed in a minimal relation divide by one term
and use the [small-coefficient Subspace Theorem](a1-two-denominators.md#subspace)
on all the remaining terms, using the monomials without
their coefficients as coordinates. If a ratio has
positive limiting height, some monomial after division
is exponentially large at one of the three places.
Replace that coordinate there by the linear combination
equal to 1. The product for coordinate forms alone is one,
and this would give an exponential saving, a contradiction.
A relation with just two terms is impossible by the
positive height of the ratio. Distinct monomials of the
chosen basis have distinct valuation pairs in the limit,
since an integral relation between those pairs would
give a small unit. Divided powers are obtained by fixing
residue classes of the two exponents independently.
This proves all that is needed to apply the
[finite-cover argument](window-torus.md#covers) to this torus.

Over the enlarged torus $b=H-w$ is a Laurent polynomial.
Keep $V$ and the other coordinates in
$$
                 b,\quad V,\quad bP/V,\quad V(1+V)/b \tag{6}
$$
as affine functions, integral outside $S$ by (3).
If $V$ is free, it is a unit on the generic fibre by (6).
In Section 4 we show that the projective point of the
scaled conic is algebraic over these denominators.
Then [the real consequence for a unit](window-torus.md#covers)
would give arbitrarily large positive $V$ at fixed
positive $b$ and fixed enlarged torus parameters.
This contradicts the necessary sign
$$
              \Delta=A^2+G^{-2}-P^2-2PV\ge0 . \tag{7}
$$

If $V$ is algebraic, include the enlarged torus and (6)
together with the projective point in the locus.
Now the coordinate $w$ is a unit on the generic fibre
**over the decimal torus**, and is nonconstant there.
The same real consequence gives a parametrization
$w=c t^d$ on the open geometric generic curve over a real
closure, on a half-line with $w>0$ and a point with
$b,V>0$. The two missing points are zero and infinity
in the $t$-coordinate. In particular (6) is regular
everywhere along this half-line. Let $w$ increase to
$H$ there, starting from that point. While $b>0$, $V$
cannot first vanish since $bP/V$ is regular. At $w=H$
we must then have $V=0$ by the last coordinate of (6).
But (7) gives $G^{-2}\ge1$, impossible. Here (7) holds
along the half-line by continuity from the real conic
points on its dense open set, and $G>1$ at the fixed
base. Thus the equality case is impossible.

<a id="endpoint"></a>

## 3. The 5-adic endpoint on a dependent plane curve

Suppose now $U,V$ are dependent over the small field.
We explain the base for the conic argument and show that
when $f<\nu$, $n=2g$ the cancellation depth satisfies
$$
     M_5=v_5(\Phi)=o(k),\qquad
     \Phi=1+G^2(A^2-P^2)-2P G^2 V . \tag{8}
$$
The number $\Phi$ is positive at the original points
by $A>P+V$ and $V>0$. Here $G^2V$ is integral since
$a_2,a_5\le2g$.

Work over the decimal torus containing all length powers.
If $U,V$ are algebraic over it, $\Phi$ is Laurent after
a fixed division by [the cover and divisibility arguments](window-torus.md#covers).
Its valuations at 2 and 5 agree up to $o(k)$.
Since $\Phi$ is odd, this proves (8).
Use the torus form alone on a smooth model of the base
with (6) in this case.

Otherwise the generic fibre of (6) over the decimal torus
is a curve. The fixed plane curve over the small field
passes through $(0,0)$, since evaluating any relation at
$U,V$ which are exponentially small at infinity forces its
constant term to vanish. Both $U,V$ are nonconstant on
the generic fibre. Indeed the field they generate over
the small field has transcendence degree one, and each
alone has positive limiting height. The plane curve is
geometrically integral since the small field is relatively
algebraically closed in the sequence field.

On the smooth geometric generic curve, every preimage
of $(0,0)$ must be missing by (6), since it would give
$H(10H+1)=0$. There is also a pole of $U$, necessarily
another missing point. Here one uses the surjective
morphism on projective completions, as in
[the fixed plane curve argument](a1-js-polynomial.md#fibre).
Thus the [logarithmic curve bound](window-torus.md#covers)
gives genus zero and exactly two missing points.
These are distinguished by the pole of $U$ and hence are
individually rational over the relative constant field.
Write $t$ for a coordinate taking value zero above $(0,0)$
and with pole at the other end. Then $U,V$ are polynomials
in $t$ over the relative constant field. As base form
we may take $\eta_0\wedge d\log t$, with $\eta_0$ the
decimal torus form. It is regular on a smooth model
projective over the affine base. A horizontal pole is
impossible because $t$ is a unit on the open generic
curve, and vertical logarithmic residues are killed by
the torus form.

The constant term of $\Phi$ in $t$ is
$$
          1+G^2\big(100H^2 Z^2-(10H+1)^2\big),
$$
a 5-adic unit. The [constant-term estimate](window-curve.md#statement)
applied to $\Phi$ therefore proves (8) also in this case.

<a id="conic"></a>

## 4. The conic with no loss from the first denominator

We verify the algebraicity assertion used in Section 2,
and the same assertion in Section 3. In Section 2 use
the enlarged torus form, wedged also with $d\log V$
when $V$ is free. This is regular by (6) and vanishing
of vertical residues as above. In Section 3 use the
indicated base forms. In each case the base is a smooth
resolution projective over affine data integral outside
$S$, and the form is a wedge of logarithmic differentials.

Use the [scaled projective point and conic form](a1-js-torus.md#conic)
with numerator blocks $x,y,z$ and
$$
 \begin{gathered}
 X_1=EGx/b,\qquad X_2=Gy,\qquad X_3=z/(TV),\qquad
 \rho=EG\mathcal R,\quad C=P+V,\\
 X_1^2+X_2^2+X_3^2=\rho^2,\qquad
 AX_1+X_2/G+VX_3=C\rho,\qquad
 \Delta_1=C X_1-A\rho,\quad\Delta_2=C X_2-\rho/G .
 \end{gathered}
$$
A free projective point would allow the conic form with
pole $X_1=0$. The real gain in decimal logarithms is
$h+k+2g-O(1)$ with **no** $r$ loss. The outside cost is
at most $`\log_{10}(xJ)`$ by clearing with $BJ$, with
$x\ll10^{h+g}$. At 2 and 5 we may choose either valuation
in [the local formulas](a1-wall-depth.md#conic),
up to bounded errors:
$$
              v_p(X_3/\Delta_2),\qquad
              v_p\big(X_2 X_3/(X_1\Delta_1)\big). \tag{9}
$$

At 2 we gain at least $g-O(1)$. For $d_2\ge m-1$
this follows from [the two exceptional formulas](a1-shell-depth.md#high)
which only use the dyadic depths and $n\gg k$ here.
For $d_2\le m-2$ use the low dyadic calculation in
[the wall proof](a1-wall-depth.md#conic). The depth
of $X_2$ is $g$ and that of $X_3,\rho$ is $g-d_2$.
If $2d_2>n$ use the first choice. Equality forces $i=\nu$,
so $X_1$ has depth $g$ and the second choice works.

At 5, if $f\ge\nu$ we gain at least $g$.
In fact write $t_5=f-\nu$.
The depths of $X_1,X_2,X_3,\rho,C$ are respectively
$g-t_5,g,g-d_5,g-d_5,-a_5$, including the triple tie
$d_5=t_5=0$ by the word and reducedness.
For $2d_5>n$ use the first choice in (9).
Otherwise $C X_1$ strictly leads in $\Delta_1$,
since $v_5(A\rho)-v_5(C X_1)=1+f+k+t_5+m-2d_5>0$.
The second choice gives $m-2d_5+2t_5\ge g$.

For $f<\nu$ we are in Section 3. If $n<2g$ use the
[5-adic comparison on the wall](a1-wall-depth.md#conic),
which uses only these depths and the unit numerator
of the second block. It gives $g$ even when $2d_5=n$.
For $n=2g$ the endpoint calculation there gives a gain of
at least $g-\nu+f-M_5/2$ after restoring any $v_5(x)$
from the outside cost. This is at least $g-\nu-o(k)$ by (8).

Consequently [the differential inequality](window-torus.md#volume)
would imply
$$
 \begin{array}{ll}
  k+2g\le\log_{10}j+o(k) & (f\ge\nu),\\
  k+2g-\beta\nu\le\log_{10}j+o(k)&(f<\nu).
 \end{array}
$$
Both contradict (4), since $\nu>g$ and $k\asymp g$.
This proves algebraicity in both sections and completes
the exclusion in Section 2.

<a id="last"></a>

## 5. Excluding a large first depth

We are left with Section 3. As in the
[affine relation on the two shells](a1-shell-depth.md#high),
the scale of the algebraic projective point is determined by
$$
 \begin{gathered}
 y=\lambda(x-10Gb)+10^s(Z^2-C_*),\qquad
 \lambda=EZ/H,\qquad
 C_*=\tfrac12+10^{-r-1}(1-G^{-1})+\mathcal K10^{-N},\\
 y-\lambda x=10^s(w/10^r-C_*)<0,\qquad
 y>10EGZ(1-1/(2Z^2)).
 \end{gathered}
$$
We have fixed $\mathcal K$ on a subsequence. Apply
[the real component argument](a1-wall-curve.md#fibre)
to (6), the conic and this relation. It excludes the
split case and distinct real conjugate ends, using
reducedness of $x/b$. The nonreal case is excluded
as in [Section 3](#endpoint) since a preimage of
$(0,0)$ must be missing and is distinguished from a
pole of $U$. Thus all affine coordinates are Laurent
polynomials in divided decimal powers. We have $b,V\ge0$
on the positive orthant and by
[the strict displacement bound](a1-wall-curve.md#circle)
$$
    i_p=v_p(b)\le r-\epsilon k\qquad (p=2,5)
$$
for some $\epsilon>0$ on this sequence. This also follows
directly since $w/10^r$ would be a positive small coefficient
if $i_p=r+o(k)$, making $b$ negative at small positive $Z$.

Now $\max(i,f)\ge\nu$ gives $r\ge\nu+\epsilon k$,
so $k\ge g+\epsilon k/2$ by (2), and $\nu<2k$.
Since the valuations of $V$ agree to $o(k)$ at 2 and 5
we have $a_p\le2g+o(k)$ by the dyadic bound. Use the
Laurent polynomial
$$
 I=E^2\left(\frac{HV(1+V)}b-V\right)
   =E^2\frac{V(V+U)}{1-U}.
$$
It is positive at the given points and bounded at
infinity since $U\ll10^{-2k}$ and $V=u/E$. But
$$
 v_p(I+E^2V)=2\nu+h-2a_p-i_p
          \ge 2(k-g)+\epsilon k-o(k),
 \qquad v_p(E^2V)\ge-o(k).
$$
Thus the largest limiting exponent of $I$ is nonpositive
and its least is nonnegative, so $I$ is a positive small
coefficient. Every exponent of $I+E^2V$ is strictly
positive in the direction of the lengths. Taking a nearby
integral direction and tending to zero in the positive
orthant gives $E^2V\to-I<0$, a contradiction.

This proves the first assertion. The remaining conclusions
follow from [the shallow radius result](a1-js-torus.md#result)
and [the two sides of curvature](a1-curvature.md#result).
