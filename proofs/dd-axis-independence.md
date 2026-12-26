# DD. The two numerator ratios on an independent surface

<a id="result"></a>

## 1. Statement and the base of a denominator pencil

Assume [(V)](window-torus.md#scope) in the
[odd one-digit setting](dd-moving-divisor.md#result).
Suppose $B,b$ are algebraically independent over the
decimal torus field $K$. Then
$$
 \boxed{\begin{aligned}
         x/z&\text{ is transcendental over }K(B),\\
         y/z&\text{ is transcendental over }K(b).
 \end{aligned}} \tag{1}
$$
In particular when $n=o(t)$, neither original numerator
can be algebraic over the torus and its own denominator.

Use the two choices from
[the gap calculation](dd-gap-independence.md#result)
with positive sign, given by
$$
 \begin{array}{c|c|c|c|c|c}
 U & V & L_0 & N & f & g\\ \hline
 TB/c & 10b/c & L & Z/10 & cx/(Bz) & cy/(bz)\\
 10b/c & TB/c & Z/10 & L & cy/(bz) & cx/(Bz).
 \end{array}
$$
With $h=c\mathcal R/z$ the identities are
$$
 f^2+g^2+1=h^2,\qquad
 L_0 U f + N V g+1=(U+V+1)h . \tag{2}
$$
At the chosen sequence $f,g$ are dyadically even, while
$h$ is a dyadic unit. Both $L_0$ and $N$ are even.

Use the [affine normalization](dd-sphere-image.md#surface)
with the torus and its inverses,
$U,V,V(V+1)/U,U(U+1)/V$, adjoining the projective sphere
point in the function field. Over the torus let $K'$ be the
relative algebraic closure of $K$ in this field. Denote by
$C$ the normalization of the affine $U$-line in the relative
algebraic closure of $K'(U)$ in the same field.

**Even without any dependence assumption on $f$, the curve
$C$ is an affine line over $K'$.** Indeed on the generic
surface over $K'$ we have a morphism to $C$ by integrality
and normality. The generic fibre is geometrically integral
by the relative algebraic closure. On it $V$ is a nonconstant
unit. On the smooth completion it has at least one zero and
at least one pole, and there are at least two distinct
geometric poles. Otherwise the unique pole would be rational
over $K'(C)$. Taking the limit of $[f:g:1:h]$ there gives
a projective sphere point with last coordinate $N$ times
the second one, by (2). This is impossible. The field $K'(C)$
embeds in the rational sequence field, so it is ordered,
and $N^2-1$ cannot be a sum of two squares in it by the
[modulo 4 test](dd-sphere-image.md#result).

Thus there are at least three missing geometric points.
The generic curve has positive logarithmic Kodaira dimension,
whereas the geometric generic surface over the torus has
logarithmic Kodaira dimension at most zero by
[affine subadditivity](dd-moving-surface.md#fibre).
By [subadditivity for curve fibres](window-torus.md#covers)
the affine curve $C$ has negative logarithmic Kodaira
dimension. Hence it is geometrically a line. The unique
point at infinity is rational over $K'$, giving the claim.

<a id="pencil"></a>

## 2. A normalized coordinate on the sphere

Suppose now $f$ algebraic over $K'(U)$. Choose a
coordinate $t_0$ on $C$ over $K'$, so $U$ is polynomial
and $f$ is rational in $t_0$. In this proof $t_0$ is a
function-field coordinate, unrelated to the length $t$.
In fact $K'(C)=K'(U,f)$ since $w=h-g$ is a free
coordinate over $K'(U,f)$, with
$$
            h+g=(1+f^2)/w
$$
and $V$ then determined by (2). The denominator $Ng-h$
is nonzero by the same sum-of-squares test. This recovers
the entire surface field, and $w$ is transcendental because
$V$ is. Also $f$ is nonconstant by
[the full sphere image](dd-sphere-image.md#result).

Set
$$
  A=L_0 U f+1,\qquad
  J=\frac{(U+1)^2(1+f^2)}{A^2},\qquad
  W=\frac{(U+1)w}{A}.
$$
The equation for $V$ becomes
$$
 \frac{V}{U+1}=\frac{R}{S},\qquad
     R=W^2-2W+J,\qquad S=(N-1)J-(N+1)W^2. \tag{3}
$$
These two polynomials in $W$ have disjoint root sets.
Indeed a common root would have $W=NJ/(N+1)$ and
$W^2=J(N-1)/(N+1)$. This is impossible at evaluation
since $J$ is a dyadic unit. The two roots of $S$ are
distinct. All the roots of $R$ and $S$ are absent from
the generic open fibre since $V$ is a unit there.

We recall the differential argument from
[the two pairs of missing points](dd-gap-independence.md#pairs).
For either pair $W_1,W_2$ put $Z_*=(W-W_1)/(W-W_2)$.
We use forms
$$
                         \omega\wedge d\log Z_* . \tag{4}
$$
Work over an algebraic closure of $K'$ on the base line.
If a pair does not split over that line, its quadratic
splitting curve is obtained from a squarefree polynomial
$D(t_0)$ of positive degree. We will have even degree
in each application. Use $\omega=dt_0/\sqrt{D(t_0)}$.
The two factors in (4) change sign together under the
involution. The descended form is regular on the open
surface and logarithmic on its completion, since the
base differential is regular at finite points and the
two roots are missing over the generic point.
If $\deg D\ge4$, one can also use $t_0\omega$, already
contradicting the dimension bound by two independent
sections. For degree two we may use the logarithmic
differential of a coordinate on the splitting curve
with zero and pole over infinity.

For a split pair it suffices to find a finite point
$t_0=a$ such that $Z_*$ has constant nonzero residue
along every divisor on the open model above that point.
Then $\omega=d\log(t_0-a)$ works by vanishing of the
logarithmic residue. This includes the case that there
are no such divisors. At other finite points the regular
base differential suffices as before.

For the $S$-pair the nonsplit argument is always available
if needed. The radicand $J(N-1)/(N+1)$ differs from
$1+f^2$ by a square over the geometric base. At infinity
the latter has even order since the base point at infinity
is rational over $K'$ and $K'$ is ordered.

<a id="poles"></a>

## 3. The poles above zero

We claim
$$
          \operatorname{ord}_a f\le-\operatorname{ord}_a U
             \quad\text{at every zero }a\text{ of }U. \tag{5}
$$
Otherwise $Uf$ vanishes at $a$. Include the projective point
$[x:y:z]$ by resolving the graph and remove the common
zeros $x=B=0$ and $y=b=0$. On this smaller open no divisor
can lie above $a$, since $Uf$ is $Tx/z$ or $10y/z$,
and vanishing of a ratio to $z$ implies vanishing of its
numerator even if $z$ itself vanishes in the projective
reduction.

We obtain two independent logarithmic sections on this
smaller model. Take the $S$-pair in (4), using $a$ if
the pair splits. For the other form use
$$
                       d\log(t_0-a)\wedge d\log V .
$$
It is regular on the smaller open over the geometric base,
since $V$ is a unit on the generic fibre and there are no
open divisors over $a$. On the generic $W$-line its relative
logarithmic differential has a pole at a root of $R$, where
the $S$-pair differential has none. The $S$-pair
differential is nonvanishing there, since a ratio of two distinct linear factors has logarithmic
differential without zeros on the projective line.

Here one must apply the dimension bound on the **total**
model after the removal. Use exactly
[the descent with coprime coordinates](dd-gap-independence.md#descent).
In detail, the case of a nonsplit pair of degree at least
four was excluded before any removal. For the remaining
forms wedge with the torus log volume. They are logarithmic
wedges over finite extensions of the base, since in the
degree two case the sign changes cancel. Vertical residues
vanish against the torus volume, and taking tensor products
of conjugates over $K'$ gives sections of the same log
canonical power. Their ratio is nonconstant by the poles
at the $R$-roots, which are preserved in these products.
The smaller open still satisfies the dimension bound by
coprimality at evaluation. This contradiction proves (5).

<a id="collisions"></a>

## 4. Two collisions on the original surface

Return to the original affine normalization. Put
$$
                    P=\frac{A^2}{1+f^2}
                     =\frac{(U+1)^2}{J}.
$$
At every zero of $U$, (5) shows that $P$ vanishes to
order at least $2\operatorname{ord}_a U$. To see this
write $P=(L_0 U+1/f)^2/(1+1/f^2)$. In particular $J$
has a pole at each such point.

### The numerator pair

The $R$-roots are $1\pm\sqrt{1-J}$. At infinity $1-J$
does not vanish and has even order. Indeed
$$
           \frac1J=
           \frac{(L_0 U f+1)^2}{(U+1)^2(1+f^2)} .
$$
If $f$ has a pole at infinity then $1/J$ has value
$L_0^2$. If $f$ is finite there then $1/J$ has value
$L_0^2 f(\infty)^2/(1+f(\infty)^2)$. This cannot be
1 since $L_0^2-1$ is not a square in $K'$. A zero of
$1/J$ there has even order by the displayed expression.
The nonsplit case thus gives (4).

In the split case choose a finite point $a$ with $J=1$,
which exists since $J$ is nonconstant and has no such
value at infinity. Here $U\ne0$. The ratio $Z_*$ has
residue 1 unless $W$ specializes to the common root 1.
But at that root $S=-2$ and $R=0$, contrary to
$$
                        \frac{U(U+1)}V=\frac{US}{R}
$$
being regular. This argument also covers $U=-1$.
Thus we have a logarithmic section from the $R$-pair.

### The denominator pair

We claim $P$ has a finite pole. At infinity it has pole
order at most $2\deg U$ by the formula for $1/J$.
If it is polynomial, its zeros above $U=0$ therefore give
$P=eU^2$ for a nonzero constant $e\in K'$. This forces
$$
    (L_0^2-e)U^2 f^2+2L_0 U f+1-e U^2=0 .
$$
If $L_0^2\ne e$, its discriminant makes
$1+(L_0^2-e)U^2$ a square over the geometric rational
function field of $t_0$. A polynomial square root would
give two polynomial factors
$`\sqrt{1+(L_0^2-e)U^2}\pm\sqrt{L_0^2-e}\,U`$
of product 1, impossible for nonconstant $U$.
If $L_0^2=e$ the equation gives
$$
                       f=\frac{L_0^2 U^2-1}{2L_0 U},
$$
impossible since $f$ is dyadically even and $L_0 U$
is even at the chosen sequence. This proves the claim.

Use a finite pole $a$ of $P$ for the split $S$-pair,
the nonsplit case having already been treated. At this
point $J$ vanishes and the two roots are opposites
$\pm s$, where $s^2=J(N-1)/(N+1)$. On each open divisor
above $a$ we have
$$
              \operatorname{ord}s
               =\operatorname{ord}(U+1)-\tfrac12\operatorname{ord}P
               >\operatorname{ord}(U+1)\ge0.
$$
If $W$ and $s$ have different orders then
$(W-s)/(W+s)$ has residue $1$ or $-1$. Equal orders
would give
$$
          \operatorname{ord}R=\operatorname{ord}s,\qquad
          \operatorname{ord}S\ge2\operatorname{ord}s,
$$
by (3). But then $\operatorname{ord}V<0$, impossible.
This deals also with possible simultaneous zeros of
$U+1$ and $J$.

The two resulting forms (4) are independent by the
disjoint pairs of poles on the generic line. They
contradict the dimension bound on the original geometric
generic surface. This proves (1).
