# A1. A fixed plane curve on the ordinary JS boundaries

<a id="result"></a>

## 1. A common reduction

Assume [the height inequality (V)](window-torus.md#scope).
Consider the following two ranges with $b_2=10^\nu$.

* The [first contact wall](a1-wall-curve.md#result) with $n_3\le2g$.
* The [first curvature shell](a1-curvature.md#result) with
  $v_2(b_1),v_5(b_1)<\nu$.

We use $h=2k+r$, $H=10^h$, $b=b_1=H-w$, $P=10b+1$,
$G=10^g$, $Z=10^k$, $E=10^\nu$, $m=m_3$, $n=n_3$,
$d_p=v_p(b_3)-\nu$, $a_p=m-d_p$, $X=2^{a_2}5^{a_5}$,
$j=b_3/(E2^{d_2}5^{d_5})$. Set
$$
             U=w/H,\qquad V=j/X=u/E . \tag{1}
$$
Here $U$ denotes the normalized shortfall of the first
denominator, and $V$ denotes the variable called $v$ in
the two linked proofs.

**Only the one-variable Laurent case survives** in either
range. In particular the alternative with two nonreal conjugate
ends in the real component argument is excluded.
There is also a **finite list of pairs of fixed rational
polynomials** $F_1,F_2\in\mathbb Q[t]$ such that, outside
a finite set of lifts,
$$
 \begin{gathered}
   U=F_1(t),\qquad V=F_2(t),\qquad
   t\in\mathbb Q,\qquad
   1-F_1\mid F_2(1+F_2),\\
   F_1(0)=F_2(0)=0,\qquad
   \deg F_1>\operatorname{ord}_0F_1>
   \operatorname{ord}_0F_2\ge2 .
 \end{gathered} \tag{2}
$$
Both polynomials are positive just to the right of zero,
and $1-F_1,F_2$ are nonnegative on the entire positive axis.
The list and the finite exceptional set are ineffective.
The [square obstruction and pole signs](a1-js-rays.md#result)
extend this to fixed polynomial parametrizations of all six blocks.

In more detail, given any unbounded sequence, pass to
a subsequence with convergent normalized lengths and depths
and use the [sequence fields](window-torus.md#scale).
On a set in the ultrafilter, $t$ in (2) is a small
coefficient times a **single** divided decimal power. Thus
with $D_i=\deg F_i$, $l_i=\operatorname{ord}_0 F_i$,
$i_p=v_p(b)$, we have
$$
 \boxed{
  \frac{n}{\nu}\longrightarrow\frac{D_2}{l_2},\qquad
  \frac{h-i_p}{\nu}\longrightarrow\frac{D_1}{l_2},\qquad
  \frac{\log_{10}(H/w)}{\nu}\longrightarrow\frac{l_1}{l_2}.
 } \tag{3}
$$
In particular $v_2(b)-v_5(b)=o(g)$ and the difference
between the two tail depths is $o(g)$.

<a id="plane"></a>

## 2. A differential over the rationals

By the previous results for the two ranges, we may discard
a finite set and work with the [ordinary depth data](a1-contact-windows.md#regular).
Then $\min(a_2,a_5)=n$, $\max(a_2,a_5)\le2g$,
$0<w\le10^r/2$, $1/10\le u<1$, $\nu\ge g+1$ and
$$
  \log_{10} j\le2g-\nu,\qquad
  2k\ge4g/3,\qquad k<g,\qquad
  \nu<2k,\qquad  h<3g . \tag{4}
$$
The gap $2k-\nu$ is bounded below by a positive
multiple of $g$. On the wall use $\nu\le2g-3r-1$,
$k=g-r$ and $g\ll r$. On curvature use
$g-k\ge\nu-g+(2g-n)+\epsilon k$ from
[the shallow curvature argument](a1-curvature.md#result),
and $3k\ge2g+1$. The lengths and the heights of the
coordinates below are $O(g)$.

For this step work directly over $\mathbb Q$, with affine
coordinates
$$
      a=1-U,\qquad V,\qquad V(1+V)/a . \tag{5}
$$
These are integral outside $S=\{\infty,2,5\}$ by
[the complement](a1-contact-windows.md#complement).
We claim that all the points are contained in finitely many
fixed curves and points. Otherwise take a sequence with
$g\to\infty$ generic over $\mathbb Q$ on this surface,
for example by avoiding successively all proper rational
closed subsets. On a smooth resolution projective over
(5), use the nonzero form
$$
                 d\log a\wedge d\log V .
$$
Every pole on the open model is logarithmic and lies over
$V=0$. Indeed if $a$ vanishes with $V$ a unit then
$V=-1$ on the divisor and its residue vanishes.
Thus the total outside cost in
[the differential test](window-torus.md#volume)
is at most $\log\operatorname{rad}j+O(1)$ by the
[same truncated comparison](a1-js-torus.md#differential).
Here the coefficient base is a point, so the proof of
that test applies directly over $\mathbb Q$ with
genericity over $\mathbb Q$. There is no need for
genericity over the small field in this step.

At infinity replace $d\log a$ by $d\log U$ with multiplier
$-U/a$. Keep the original form at both finite places.
We obtain
$$
         2k\le\log_{10}\operatorname{rad}j+o(g)
              \le 2g-\nu+o(g)\le g+o(g),
$$
contrary to (4). This proves the claim. Projecting to
$U,V$ gives finitely many fixed plane curves, since the
third coordinate in (5) is determined when $a\ne0$.
On an unbounded sequence both $U,V$ are nonconstant since
they are positive and tend to zero.

<a id="fibre"></a>

## 3. The fibre over the decimal torus

On such a sequence fix one irreducible plane curve.
Both its coordinates are transcendental over the small
field by exponential decay and the height bound for
nonzero small elements. In particular there is a
nonzero relation over the small field between $b/H,V$.

Recall the outcome of
[the real component argument](a1-wall-curve.md#fibre),
used also [on curvature](a1-curvature.md#ordinary).
The denominator field has relative dimension at most one
over the decimal torus. The numerators are algebraic over
this field. We have either Laurent polynomials in divided
decimal powers or a generic genus-zero curve with two
nonreal conjugate ends, with $b$ nonconstant on it.
The functions
$$
        b,\quad V,\quad bP/V,\quad V(1+V)/b \tag{6}
$$
are regular on the open curve.

In the latter case the map to the projective completion of
the fixed plane curve is nonconstant and hence surjective
over the algebraic closure of the torus field. The plane
curve is geometrically irreducible, since a rational
irreducible curve containing infinitely many rational points
cannot split into conjugate components over the algebraic
closure. The point $(U,V)=(0,0)$ lies on it by taking
ordinary real limits. At **both** missing points $b$ has
a pole by conjugacy. Therefore neither can map to this
finite point. At a preimage on the open curve we have
$b=H$ and $V=0$. By (6) this requires $H(10H+1)=0$,
which is impossible. Thus only the Laurent case occurs.

In both ranges [the positive orthant argument](a1-wall-curve.md#sign)
now gives $b,V\ge0$ on the whole positive orthant,
$i_2-i_5=o(g)$, $a_2-a_5=o(g)$, and
$Z=c_0 G^\kappa$ with $\kappa=\lim k/g>0$ rational
and $c_0>1$ in the ordered real closure. In particular
$k>\kappa g$. The same argument with $Z<1$ and $G$
fixed shows that the monomials of $b,V$ lie on the
character line of $G$. The largest exponent of $b$
is that of $H$ by $b/H\to1$ and separation of distinct
torus exponents. Hence $H$ and $10^r$ are on that line
as well. The extreme exponents of $V$ give the lengths
$\nu,n$ up to $o(g)$ as in the linked proof. This accounts
for all length powers, since $s=\nu-k+g+1$, $m=g+n$.
It proves the rank-one assertion also for curvature.

<a id="parameter"></a>

## 4. A monomial parameter on the plane curve

Choose the divided rank-one parameter $s_0$ with
$s_0\to0$ at the given real place, so $s_0$ is the reciprocal
of a growing decimal power. Both $U,V$ are **ordinary**
polynomials in $s_0$ over the small field, with zero constant
terms. This follows from their strictly negative real
logarithms on scale $g$ and dominance of the extreme term.
We write $H=c_H s_0^{-h'}$ with $h'>0$ and $c_H>0$.
At either prime, the valuation of a polynomial in $s_0$
divided by $`-\log_{10}(1/s_0)`$ tends to its degree.
The real logarithm with the same denominator gives its
order at zero. In particular, writing
$`\sigma=\lim\log_{10}(1/s_0)/g>0`$, we have
$$
 \begin{gathered}
 \sigma\deg_{s_0} U=\lim(h-i_p)/g,\quad
 \sigma\deg_{s_0} V=\lim n/g,\quad
 \sigma\operatorname{ord}_{s_0=0} V=\lim\nu/g,\\
 \operatorname{ord}_{s_0=0} U>\operatorname{ord}_{s_0=0} V,\qquad
 \deg_{s_0} U<3\operatorname{ord}_{s_0=0} V .
 \end{gathered} \tag{7}
$$
For the last strict inequality use $h=2g-r$ on the wall
and $h\le4k-g$, $g-k\gg k$ on curvature. For the degree
of $U$, $i_p<h$ with a uniform proportional gap follows
from [the first-depth separation](a1-wall-curve.md#circle)
and its curvature version.

Take the smooth completion of the normalization of the
fixed plane curve over $\mathbb Q$. Over the small field
there is a nonconstant morphism to it from the projective
$s_0$-line by the preceding polynomials. Hence the completion
has genus zero by Riemann–Hurwitz. There is exactly one
geometric point above the line at infinity. In fact any
such point must have a preimage, and only $s_0=\infty$
can map there. That point is therefore rational over
$\mathbb Q$. The open normalization is an affine line
over $\mathbb Q$. Choose a rational coordinate $t$ on it.
The image of $s_0=0$ on this line lies over $(0,0)$ and
is rational as well. Indeed it is algebraic over $\mathbb Q$
by finiteness of normalization, and belongs to the small
field. A rational sequence algebraic over $\mathbb Q$ takes
a fixed rational value along the ultrafilter. Translate
$t$ to make the image zero. There are only finitely many
points over $(0,0)$ and we may fix one such coordinate
for each rational choice.

Consequently $U=F_1(t)$, $V=F_2(t)$ for fixed rational
polynomials, and $t=T_*(s_0)$ for a nonconstant polynomial
over the small field with zero constant term. Change the
sign of $t$ if necessary so $T_*$ is positive just to the
right of zero. There are still only finitely many choices.
The divisibility in (2) follows because $V(1+V)/(1-U)$
is Laurent in $s_0$ by (6). Any pole at a finite $t$
would have a finite preimage, necessarily away from zero
since $F_1(0)=0$.

By (7), $l_1>l_2$. If $l_2=1$, then
$`\operatorname{ord}_{s_0=0} T_*=\operatorname{ord}_{s_0=0} V`$
and (7) forces $D_1<3$. Thus $F_1$ is a positive constant
times $t^2$ since $l_1\ge2$ and $U$ starts positively.
Then $U$ tends to positive infinity along the positive
$s_0$-axis, contradicting $1-U=b/H\ge0$ there. This proves
$l_2\ge2$.

Finally suppose $T_*$ has a nonzero root of multiplicity $m_*$
over the algebraic closure. At that root $V$ vanishes to
order $l_2 m_*\ge2$, while $b=H(1-U)$ agrees with $H$
to order at least $l_1m_*$. Thus $b$ is a unit and $P$
must vanish to order at least two by (6). But
$P=1+10H-10HU$, and every nonzero root of $1+10H$ is
simple. This is impossible. Therefore $T_*$ is a monomial
with positive coefficient. Its positive values cover the
positive axis over the real closure. This proves the signs
in (2), and $F_1$ cannot itself be a monomial since it
starts positively and cannot exceed one there. Equations
(7) give (3).

The argument applies to every unbounded sequence on each
of finitely many plane curves. If infinitely many lifts
missed all the parametrizations so obtained, the same
construction applied to those lifts would supply one of
them. The asserted uniform finite-list conclusion follows.
