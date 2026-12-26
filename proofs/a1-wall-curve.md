# A1. The regular contact wall and its real components

<a id="result"></a>

## 1. A simultaneous bound at the two primes

Assume [the height inequality (V)](window-torus.md#scope).
Consider the [first contact wall](a1-contact-windows.md#wall)
in the regular range $d_2\le m-2$, $d_5<m$, with
$n=n_3\le2g$. Retain the [notation for the depths](a1-wall-depth.md#result)
and write
$$
 i_2=i,\quad i_5=f,\quad c_p=2g-a_p,\qquad
 c=2g-n,\quad \tau=\nu-g,\quad a=g-3r-\tau-1 .
$$
In particular $a_p=m-d_p$ denotes a deficit and $x,y,z$
are the actual numerators. Outside a finite set we have
$i<\nu$, $c\ge1$ and $\max(c_2,c_5)=c$ by
[the high-depth result](a1-wall-depth.md#result)
and the [regular table](a1-contact-windows.md#regular).

Along every infinite sequence, the following bounds hold
as $g$ grows, with $p=2,5$ **separately**:
$$
 \boxed{2c_p+2\tau+a\le r+i_p+o(g),\qquad
          g+2c+\tau\le5r+o(g).} \tag{1}
$$
There is also an absolute $\epsilon>0$ such that outside
a finite set
$$
 \boxed{g+2c+\tau\le (5-\epsilon)r.} \tag{1a}
$$
In particular the upper slope five is separated even
when both $c$ and $\tau$ are small. No effective threshold
is obtained.

There is also a restriction on the underlying algebraic family.
Over the [decimal torus at scale $g$](window-torus.md#scale)
of the length parameters, every sequence after taking limits
and a generic point as there first gives one of two descriptions.

* All three numerators and both $b=b_1$, $v=u/10^\nu$
  are Laurent polynomials in divided decimal powers.
  In this case the torus of the decimal length parameters
  has **rank one**, $i-f=o(g)$ and $d_2-d_5=o(g)$.
  Moreover for some rational $0<\kappa<1$ along the
  chosen sequence,
  $$
       \lim k/g=\kappa,\qquad k>\kappa g . \tag{2}
  $$
* There is one more parameter on a genus-zero curve.
  Its two missing points are **nonreal conjugates** in
  the ordering of the sequence, and after division of
  powers they split over a quadratic extension of the
  small constant field.

The proof rules out a split multiplicative group as generic
fibre. On such a fibre it matters that $b,x$ come from
a reduced fraction. The [fixed plane curve argument](a1-js-polynomial.md#fibre)
then rules out the second alternative, using just the results
of this note and a two-dimensional differential over $\mathbb Q$.

<a id="fibre"></a>

## 2. Dimension of the numerator and denominator locus

Work along the sequence with convergent normalized lengths
and depths. Use
$$
 \begin{gathered}
 H=10^h,\quad h=2g-r,\quad G=10^g,\quad Z=10^k,\quad
 E=10^\nu,\quad T=10^n,\\
 b=H-w,\quad P=10b+1,\quad v=j/X,\quad
 X=2^{a_2}5^{a_5},\quad u=Ev,\quad A=10bZ,\quad
 L=10EGZ .
 \end{gathered}
$$
All powers of 10 used here are included in the torus,
with their inverses. The following four regular functions
are integral outside 2 and 5:
$$
 b,\qquad v,\qquad bP/v,\qquad v(1+v)/b . \tag{3}
$$
The transcendence degree of $b,v$ over the torus is at most one. Indeed
if independent, the [common-prime differential](a1-wall-depth.md#last)
would give $`2k+a\le\log_{10}\operatorname{rad}D+o(g)`$.
But $D\le j\le10^{2g-\nu}$ and $2k>4g/3$.

We use the [scaled word and sphere](a1-wall-depth.md#conic)
$$
 \begin{gathered}
 X_1=EGx/b,\qquad X_2=Gy,\qquad X_3=z/(Tv),\qquad
 \rho=EG\mathcal R,\\
 X_1^2+X_2^2+X_3^2=\rho^2,\qquad
 A X_1+X_2/G+vX_3=(P+v)\rho .
 \end{gathered} \tag{4}
$$
Their projective solution is algebraic over the denominator
field. For $b$ transcendental over the torus this is the
calculation [(7)–(8) of the depth proof](a1-wall-depth.md#conic)
with the form $\eta_0\wedge db$. It uses $n<2g$ and
the regular depth data. The earlier hypothesis
$\max(i,f)\ge r+\epsilon g$ there served to force
transcendence, which is already assumed in this case.

If $b$ is algebraic, use the torus form $\eta_0$ alone
when $v$ is algebraic and $\eta_0\wedge d\log v$ otherwise.
The latter form is regular on the denominator model,
as in [the near-beta argument](a1-js-torus.md#conic),
since $v$ is a unit on the generic fibre by (3).
In both cases the same proof applies with no factor from
$db$. Explicitly the real gain is now $h+k+2g$ in decimal
exponents, as the loss $r$ from $dw$ is absent.
At each finite prime in $S$ the fibre contributes $g$
and the base contributes zero. The outside cost is at most
$`\log_{10}(xJ)`$ with $J=j/D$. A free projective point would
therefore require $`k+2g\le\log_{10}J+o(g)`$ since
$x\ll10^{h+g}$, contradicting the same bound on $j$.

The scale is determined by the
[affine relation](a1-wall-depth.md#last)
$$
 y=\lambda(x-10G b)+10^s(Z^2-C_*),\quad
 \lambda=EZ/H,\quad
 C_*=\tfrac12+10^{-r-1}(1-G^{-1})+10^{-s} .
 \tag{5}
$$
In fact $y-\lambda x=10^s(w/10^r-C_*)<0$ by
[the half-step bound](a1-contact-windows.md#shells).
Thus $x,y,z$ are algebraic too. Use the affine locus of
(3), $x,y,z$ and the torus, with a smooth resolution.
If only $v$ is transcendental among $b,v$, its inverse
is regular on the generic fibre. The
[real consequence of the unit lemma](window-torus.md#covers)
would allow unbounded positive $v$ with all other denominator
parameters fixed. This contradicts the necessary sign
$$
 \Delta=100b^2 Z^2+G^{-2}-P^2-2Pv\ge0 \tag{6}
$$
from (4). If both are algebraic, the
[finite-cover argument](window-torus.md#covers) and
[Laurent divisibility](window-torus.md#division)
give Laurent polynomials for all affine coordinates.

Finally suppose $b$ transcendental. The
[generic curve argument](a1-js-torus.md#last) gives one
or two missing points on a projective line over the algebraic
closure. It also rules out the one-point case using (3)–(5)
and $y>L(1-1/(2Z^2))$. Its proof uses no depth condition
in that step. Apply the [relative coordinate lemma](window-units.md#lemma)
to the two-point case.

<a id="sign"></a>

## 3. Positivity on the whole orthant

First consider either the Laurent polynomial case or a split
two-point curve. In the second case take the coordinate of
[part 2 of the relative lemma](window-units.md#split),
choosing its sign so that it is positive at the original
point. In both cases all affine coordinates are Laurent
polynomials in the resulting variables over the small field,
and $b,x$ are coprime in this ring. In the first case
coprimality follows directly by
[the width estimate for Laurent polynomials](window-torus.md#division).
A common nonunit factor would have numerator away from
2 and 5 of positive limiting logarithmic size, and the
cofactors have only small denominators there. This contradicts
the reducedness of $x/b$.

Work over a real closure of the small field with the given
ordering. There is a positive tuple where $b,v>0$, by
transfer from the generic point. We claim $b,v>0$ on
the positive orthant outside the common zero locus of
$b,x$. That locus has codimension at least two even after
extending the coefficient field, since common geometric
factors would give a common factor by conjugation.

To see the claim, two points outside this locus can be
joined in the positive orthant by two line segments avoiding
it. Indeed the union of lines through either given point
and the locus has closure of dimension strictly smaller
than the ambient dimension, so an intermediate point
can be chosen outside both closures. In dimension one
the locus is empty. At a first boundary of simultaneous
positivity along this path, (3) would force $b=v=0$.
However
$$
 \rho=\frac{Lx+y+z/T}{P+v}
$$
is regular there since $P+v=1$. Along the path
$|EGx|\le b|\rho|$ by (4), so $x=0$ too, a contradiction.
These are univariate polynomial sign arguments after
clearing denominators on each segment, valid over a real
closed field. In particular (6) holds on the entire
positive orthant by continuity, and $b,v$ are nonnegative
there.

In the split case choose positive base coordinates with
$Z<1$ such that $b$ is still nonconstant as a Laurent
polynomial in the extra variable. This is possible since
$Z$ is a nonconstant character times a positive constant
and nonconstancy of $b$ only excludes a proper closed
set. At one end of the positive half-line $b$ tends to
positive infinity. But now (6) gives
$$
 0\le\Delta\le 100 b^2(Z^2-1)-20b-1+G^{-2},
$$
which is impossible. This excludes a split curve.

If the two points are conjugate over the base field but
become real over its ordered real closure, $b$ has a pole
at **both** ends by conjugacy and nonconstancy.
Over this real closure take a parameter with the ends
zero and infinity. On the half-line containing a positive
instance, $b,v$ stay positive by (3) and (6), since
$G>1$ at this fixed base and simultaneous zero is impossible.
By [the triangle inequality](a1-js-torus.md#last),
$$
 |y|\le E\sqrt{Z^2-1}\,|x|/b .
$$
Using (5) shows $y$ bounded at both ends. Thus $y$ is
constant on the generic fibre and the same inequality
at either pole gives $|y|\le L\sqrt{1-Z^{-2}}$,
contrary to the strict lower bound in Section 2.
Only the nonreal alternative remains.

### A strict displacement in the Laurent case

In the Laurent case the equality of the limiting valuations
at 2 and 5 of $b$ and of $v$ proves $i-f=o(g)$ and
$d_2-d_5=o(g)$. Also the whole orthant conclusion excludes
$G>1$, $Z\le1$ by (6). The characters of $G,Z$ must therefore
be proportional, since otherwise their joint positive real
values would be unrestricted. Their limiting exponents are
positive, and $r/g$ is bounded away from zero by
[the regular bound](a1-contact-windows.md#regular).
So $Z=c_0 G^\kappa$ with $0<\kappa<1$ rational and $c_0$
a positive constant in the real closure. We have $c_0\ge1$
by the preceding exclusion. At $G=1$ equality would force
$b=v=0$ throughout that positive hypersurface by (6).
Then $x=0$ there as well by (4) and the formula for $\rho$,
using continuity from ordinary points. This contradicts
coprimality. Thus $c_0>1$, proving (2) along the ultrafilter.

In fact **all exponents in $b,v$ lie on the character line
of $G$**. Take an integral direction keeping $G$ fixed, so
it also keeps $Z$ fixed. Start at any positive base point
where $Z<1$. By (6) we have
$$
 100(1-Z^2)b^2+20b+1+2Pv\le G^{-2}.
$$
Thus both $b,v$ stay bounded along the direction, towards
zero and towards infinity. A Laurent polynomial in one
variable bounded at both ends is constant. The starting
point ranges over an open set, so every monomial of $b,v$
is constant in this direction. This proves the assertion
by using a basis of directions.

The largest limiting exponent of $v$ gives $-\lim\nu/g$.
Its least gives $-\lim n/g$, since $\min(a_2,a_5)=n$
by the regular table and their normalized values agree.
Both ratios are therefore rational. The other decimal
lengths $h,r,s,m,a$ follow by the length identities.
Thus all decimal powers in Section 2 lie on the same
character line modulo small constants. In the resulting
single variable $w$ is an ordinary polynomial, by its
nonnegative valuations at 2 and 5. It has positive leading
coefficient at infinity since the original $w$ is positive.
Its lowest coefficient must be negative, since $b=H-w$
is nonnegative on the positive axis and the degree of $H$
is strictly larger than that of $w$. In particular $w$
cannot be a monomial.

<a id="bounds"></a>

## 4. The two local estimates

In both surviving cases we may use
[the inequality for regular functions](window-units.md#lemma).
In particular applying it to $w$ gives $i_p\le r+o(g)$.
Consider the regular function
$$
 F=\frac{v(1+v)}{b}-\frac vH-\frac{1}{E^2 H}.
$$
At the real place
$$
 1+E^2 H F=\frac{u(u+wE/H)}{1-w/H}.
$$
By [the wall comparison](a1-contact-windows.md#regular)
the right side is strictly below one and exceeds $u^2$.
Equivalently use $wE/H+w/H<1-u$ from that argument.
Consequently $F\ne0$ and
$$
 \log_{10}|F|_\infty\le-h-2\nu-a+O(1).
$$
At $p=2,5$ individually we have
$$
 v_p(F)\ge-\max(2a_p+i_p,\ a_p+h,\ 2\nu+h).
$$
Since $a_p\le2g<2\nu$ this proves
$2a_p+i_p\ge h+2\nu+a-o(g)$ when $a/g$ has positive
limit. When $a=o(g)$ instead use $F+1/(E^2 H)$, of
real size at most $1/(E^2 H)$, removing the last term
in the maximum. The same conclusion follows unless
$2\nu-a_p=o(g)$. Even then $2a_p\ge h+2\nu-o(g)$
since $2\nu>h$.

Substituting $a_p=2g-c_p$ proves the first half of (1).
Choose a prime with $c_p=c$, use $i_p\le r+o(g)$,
and substitute $a=g-3r-\tau-1$ to get the second half.
Any violation with a fixed positive margin times $g$
could be taken as the initial sequence in the argument.
This proves the simultaneous asymptotic estimates.

### Separation of the upper slope

Put $`\alpha=\log_{10}2`$ and $\beta=1-\alpha$.
For some fixed $\epsilon_0>0$ we must have
$$
 \alpha i+\beta f\le r-\epsilon_0 g
$$
apart from finitely many lifts. Otherwise take an unbounded
sequence with $r-\alpha i-\beta f=o(g)$. The separate upper
bounds $i,f\le r+o(g)$ imply $i=r+o(g)$ and $f=r+o(g)$.
The positive integer $w/(2^i5^f)$ is then of height $o(g)$,
so $w/10^r$ belongs to the small field. This places $b$
in the torus field, forcing the Laurent case of Section 2.
It contradicts the last conclusion of Section 3.

This gives a strict improvement in the weighted sum of
the two estimates in (1). To retain the full coefficient
of $c$ we separate the two primes next.

<a id="circle"></a>

## 5. Equality at one prime

We record a strengthening which also applies with the
same conic and affine identity on the curvature shell.
When a regular function satisfies
[(3) of the equality lemma](window-units.md#equality)
at either prime and lies outside the small field, that
lemma gives Laurent polynomials on a torus times a
**fixed real circle** in the nonreal case. The positivity
argument of Section 3 then holds on the entire product
of the positive orthant and that circle.

Indeed over a real closure write the circle as $|t|=1$
and parametrize it by $t=(1+\mathrm i q)/(1-\mathrm i q)$
with $q$ real and $\mathrm i^2=-1$.
After this substitution the affine coordinates are real
rational functions, with denominators nonvanishing on
the real chart. The change of parameter is birational,
and $b,x$ have no common divisor on this chart by the
geometric coprimality of the lemma. We can use the
two-segment argument in the variables of the positive
orthant together with $q$. A positive instance exists in
the chart by transfer, since the original parameter is
generic and the additional constants are algebraic.
This proves nonnegativity of $b,v$ everywhere on the
product, including the omitted point by continuity.
Any strict sign of the function depending only on $t$
at the original point can be realized by fixing an angle
in the chart, again by transfer.

It follows that for some $\epsilon_1>0$ and both primes
separately,
$$
 i_p\le r-\epsilon_1 g
$$
outside a finite set on the regular wall. Otherwise take
$i_p=r+o(g)$ and apply the equality lemma to $w/10^r$.
If this is small in height then $b$ is algebraic and we
are in the Laurent case, already excluded for a monomial
$w$. Otherwise fix a real angle where $w/10^r$ is positive.
Then $b=10^r(Z^2-w/10^r)$ becomes negative for small positive
$Z$, a contradiction. Using the prime with $c_p=c$ in (1) and absorbing
the sublinear error now gives (1a). The argument proves the
same separation of $i_p$ from $r$ with $k$ as scale whenever the conclusions
of Sections 2 and 3 about the fibre hold and $k,g$ are
comparable.
