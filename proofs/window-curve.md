# Extracting a constant term on a relative curve

<a id="statement"></a>

## 1. A lemma under (V)

Use the [sequence fields and conventions](window-torus.md#scale)
with length scale $l$. This note assumes
[the truncated inequality (V)](window-torus.md#scope).
Let $X$ be a smooth model as in
[Lemma 1](window-torus.md#dimension), projective over an affine
locus with coordinates integral outside $S=\lbrace\infty,2,5\rbrace$
up to small denominators. Include among them a basis
$T_1,\ldots,T_s$ of the decimal torus and its inverses.

Assume $X$ has relative dimension one over this torus. Work over
the relative algebraic closure $L$ of $F(\mathbb T)$ in $F(X)$.
Assume the smooth **geometric generic curve**, over $L$, is
a projective line with two points removed. For a regular
function $f$ on $X$ write its restriction in a coordinate $z$
having the two removed points as zero and infinity,

$$
 f=\sum_{j=-d}^d c_j z^j,\qquad c_j\in\bar L .
$$

Then the constant term $f_0=c_0$ is in $L$, is independent of
the coordinate and has the following properties.

* At evaluation it has small denominator outside $S$.
  Consequently it is a Laurent polynomial in divided decimal
  powers, with coefficients in $F$.
* For nonzero $f$ and each $v\in S$ one has
  $|f_0|_v\le |f|_v\exp(o(l))$.

In particular, if $`|f|_\infty\le\exp(-c l)`$ for some $c>0$
and $v_2(f)\ge-o(l)$, then $f_0=0$. Indeed the largest limiting
exponent of a nonzero Laurent polynomial would be negative,
while the smallest would be nonnegative. The same conclusion
holds with 5 in place of 2.

The statement allows the two points at infinity to be conjugate
and does not require a rational parametrization over $L$.

<a id="form"></a>

## 2. A squared logarithmic differential

Set
$$
 \eta=d\log T_1\wedge\cdots\wedge d\log T_s,\qquad
 \omega=\eta\wedge d\log z,\qquad \partial=z\,d/dz
$$
along the curve. All data over $\bar L$ can be defined over a
finite Galois extension of $L$. The transformations of $z$ are
$z\mapsto a z^{\pm1}$ with $a\in\bar L^\times$. Since
$\eta\wedge da=0$, the only ambiguity in $\omega$ and $\partial$
is a simultaneous sign. The tensor square $\omega^{\otimes 2}$
descends, as do $\partial^2$ and $f_0$. In fact
$$
 f_0=\prod_{j=1}^d(1-\partial^2/j^2)f . \tag{1}
$$
The contraction of $\omega$ by the relative vector field
$\partial$ gives $\pm\eta$.

The square is regular on $X$. To see this first work on the
finite extension with $z$ defined. A prime divisor dominating
the torus has $z$ a unit at its generic point. At a vertical
divisor the possible pole of $d\log z$ is simple, with residue
killed by the restriction of $\eta$. For descent one needs
the vanishing along ramification as well. At a divisor over
a prime divisor of $X$ with ramification index $e$, take
a local parameter $u$ downstairs and $w$ upstairs with
$u=\text{unit}\cdot w^e$. In the vertical case write
$$
 \eta=du\wedge\eta_1+u\,\eta_2
$$
with regular forms at the generic point downstairs. This is
possible since $\eta$ restricts to zero on the divisor.
After pullback and wedging with $d\log z$ the order is at
least $e-1$. Indeed the $w^{e-1}dw$ term has zero wedge
with $dw/w$, and all remaining terms start at $w^e$.
In the horizontal case there is no ramification, since the
extension is a separable extension of the relative constants.
By the ramification formula for a top form, these orders
give regularity of the descending tensor square in codimension
one and hence everywhere on the smooth model.

On any smooth completion the square has at worst double poles
at prime divisors. On the finite extension this follows from
the wedge of logarithmic differentials, with at most one
factor of $dw/w$ in local coordinates. If the order downstairs
is $a$, the order upstairs is $ea+2(e-1)$, so the same lower
bound $a\ge-2$ follows downstairs.

<a id="height"></a>

## 3. Local estimates without a splitting assumption

Use the absolute construction over $\mathbb Q$ in
[the proof of Lemma 2](window-torus.md#volume). In particular
wedge $\omega$ with the logarithmic base form before squaring,
and denote the descended square on the absolute model by
$\Psi$. All the assertions about signs and logarithmic poles
apply also to this absolute differential, since the wedge
now includes the base differentials. At divisors over the
discarded coefficient base one can alternatively allow a
fixed base divisor of height $o(l)$.

Fix any nonzero rational function $a\in F(X)$ with
$\partial a\ne0$. On the absolute model enlarge the reduced
normal crossings boundary $D$ to contain zeros and poles of the
torus coordinates, base functions and $a$. Include the original
boundary, resolve the graphs, and put
$$
 M=\operatorname{div}(\Psi)+2D .
$$
Up to a fixed base divisor $M$ is effective. The same holds for
$$
 M+\operatorname{div}\big((\partial a/a)^2\big),
$$
since the corresponding section is the square of the wedge
using $d\log a$ in place of $d\log z$. The quotient is a
rational function downstairs. In particular at a place in
$S$ we have a lower bound for the local height of $M$ by
$$
 \max\big(0,\log |(\partial a/a)^2|_v\big)-o(l)-O(1).
$$

Outside $S$, ordinary regularity of the square on the open
model pays twice the truncated count for $D$ up to total
error $o(l)$, exactly as in Lemma 2. We may also retain the
finite local contributions of the **zeros** of the square
on the open model. Here are the details needed for denominators.
If $q\in F(X)^\times$ is regular wherever the square is
nonvanishing on $X$, choose a fixed $m>0$ so that
$$
 m\,\operatorname{div}(\Psi)+\operatorname{div}(q)
$$
is effective on the open family after shrinking the coefficient
base. This is possible because all poles of $q$ on $X$ are
supported on zeros of the square.
As in Lemma 2 both this comparison and the effectivity
of $\operatorname{div}(\Psi)$ extend to the projective model
after adding fixed pullbacks of a base divisor and of infinity
in the affine coordinates. The sums of these extra local
heights outside $S$ are $o(l)$. Thus outside $S$ the local
height of $\operatorname{div}(\Psi)$ contributes at least
$\frac1m\log^+|q|_p$ up to these errors and model constants.

Since $M$ represents $2(K+D)$, (V) now gives
$$
 \sum_{v\in S}\log^+|(\partial a/a)^2|_v+
 \frac1m\sum_{p\notin S}\log^+|q|_p=o(l). \tag{2}
$$
This uses the genericity over $\mathbb Q$ and the limit in
$\epsilon$ as in the two original lemmas.

In the open set where the square is nonzero, take an étale
local square root, i.e. a nowhere vanishing ordinary volume
form. Contraction with that form identifies vector fields
with forms of degree one less. The vector field corresponding
to $\pm\eta$ is regular there, and on the generic fibre is
$\partial$ up to sign. Thus $\partial^2$ preserves regularity
there, since the sign disappears on iteration. By (1) we may
take $q=f_0$ in (2) when $f_0\ne0$. This proves the claimed
denominator bound.

For the size bound first apply (2) with $a=f$. Next use
$a=(\partial f)^2$, a rational function downstairs, to bound
$2\partial^2 f/\partial f$ after squaring. Whenever a derivative
vanishes the corresponding later estimates are automatic.
It follows at each place in $S$ that
$|\partial^2 f|_v\le|f|_v\exp(o(l))$. Iterate on the even
derivatives and use (1).

Finally $f_0\in L$ is algebraic over the torus. Take the
affine locus of the torus with $f_0$, using the denominator
bound just proved. By the [finite-cover argument](window-torus.md#covers)
and [Laurent divisibility](window-torus.md#division) it is a
Laurent polynomial in divided torus parameters. This finishes
the proof.
