# DD. A surface over the decimal powers

<a id="result"></a>

## 1. Algebraicity of the common divisor suffices

Assume [(V)](window-torus.md#scope) and use
[the moving denominator notation](dd-common-moving.md#result).
Then
$$
 \boxed{D\text{ algebraic over }K
   \quad\Longrightarrow\quad
   B,b\text{ algebraic over }K.} \tag{1}
$$
Consequently [the Laurent conclusions](dd-moving-divisor.md#laurent)
and [the depth bound in dimension zero](dd-common-moving.md#depth)
hold. In particular
$$
         n=o(t),\qquad \liminf k/t>0,\qquad
         v_5(Bb)=o(t),\qquad w=o(t).
$$
The hypothesis permits $D$ of exponential size.

First consider relative dimension one. By the
[conjugate ends theorem](dd-common-moving.md#ends) neither
$X$ nor $Y$ can be constant on the geometric generic curve.
Both have poles at both ends. But then
$$
                R=\frac{D(TX+10Y)+c}{XY}
$$
vanishes at both ends and is regular elsewhere, impossible.

It remains to exclude algebraically independent $X,Y$ over
$K$. We do this by studying the branch curves of a finite
map of affine surfaces. The key observation is that every
possible branch curve is parametrized by polynomials and
therefore avoids the whole positive real quadrant.

<a id="fibre"></a>

## 2. A finite cover of an affine surface

Suppose $X,Y$ are independent and $D$ algebraic. Take the
affine locus over $F$ with coordinates $D,X,Y,R$ and the
torus coordinates and inverses. Normalize it in the field
obtained by adjoining the projective point of the conic.
This is finite by [projective algebraicity](dd-moving-divisor.md#result).
Write $W$ for the resulting normal affine variety.
We have $\bar\kappa(W)\le0$ by the
[logarithmic dimension bound](window-torus.md#dimension).
Indeed a resolution is projective over the original affine
locus and the generic point is the one selected by the
sequence. Equivalently one may include generators integral
over the original affine ring, whose evaluated denominators
outside $2,5$ are small by their monic equations.

Apply [Fujino, *On subadditivity of the logarithmic Kodaira dimension*,
Corollary 1.6](https://arxiv.org/pdf/1406.2759) to $W$ over
the torus. This is the affine-source case. The
[corrigendum, Theorem 2.1 and the paragraph following Theorem 2.3](https://arxiv.org/pdf/1904.11639)
retains this corollary. Since the torus has logarithmic
Kodaira dimension zero, each component of the geometric
generic fibre has logarithmic Kodaira dimension at most zero.
Here logarithmic Kodaira dimension of a possibly singular
variety is computed on a proper smooth resolution. As in
[the curve argument](window-torus.md#covers), one can
work over $\mathbb C$ by descending the data to a finitely
generated field. For the fibre take a complex base point
generic over this field. After resolving and compactifying
the morphism, the plurigenera of the geometric generic
fibre agree with those of a sufficiently general complex
fibre by base change for each multiple of the log canonical
divisor.

Use the relative algebraic closure of $K$ in $F(W)$ as
constant field on the component selected by the sequence,
so in particular $D$ is constant. In the coordinates
$$
            u=T D X/c,\qquad v=10D Y/c,\qquad
            r=cR/(10T D^2)
$$
the fibre is a normal finite cover of
$$
                    S=\{r u v=u+v+1\}. \tag{2}
$$
Indeed $D\ne0$ and the affine relation $RXY=D(TX+10Y)+c$
is the only relation over these constants, by independence.
The map is finite since it already was finite over the
original generic affine surface after adjoining $D$.
We may pass to the algebraic closure for the branch
calculation. For the real argument we use the ordering
of the relative constants induced by the sequence.

<a id="branch"></a>

## 3. Where a finite cover can branch

Let $V\to S$ be any dominant finite map from a normal
irreducible surface with $\bar\kappa(V)\le0$ over an
algebraically closed field of characteristic zero. We claim
that every branch curve lies in
$$
                uv r (u+1)(v+1)=0 . \tag{3}
$$

### A logarithmic volume form

A smooth completion of $S$ is the blowup of
$\mathbb P^1\times\mathbb P^1$ at $(0,-1),(-1,0)$.
The boundary consists of the strict transforms of the
four coordinate lines at zero and infinity. In fact near
$u=0$, $v$ invertible, equation (2) gives the blowup chart
$(v+1)/u=rv-1$. The other chart is symmetric, and
$u=v=0$ never occurs in $S$. Thus
$$
                       \eta=d\log u\wedge d\log v
$$
has no zero and has simple poles precisely at the boundary.
At each blown up point the simple pole along one coordinate
line cancels the Jacobian zero on the exceptional divisor.

Normalize this completion in the field of $V$ and resolve
to a smooth projective surface $P$ with reduced normal
crossings boundary $A$ above the original boundary.
This gives a proper resolution of $V$ over the open part.
With $\eta$ also denoting the pullback, we have
$$
                 E=\operatorname{div}_P(\eta)+A\ge0 ,
                 \qquad \kappa(P,K_P+A)=0. \tag{4}
$$
Indeed $\eta$ pulls back regularly over the open part
and with at most simple poles elsewhere. The dimension
assertion now follows from $\bar\kappa(V)\le0$.

Every component of $A$ dominating a target boundary
curve has coefficient zero in $E$, by the ramification
formula at its generic point. Every connected component
of $A$ contains such a curve. In fact on the finite
normalization all boundary components dominate curves,
and the fibres of the proper birational resolution over
the normal surface are connected. Every point above the
boundary thus connects inside $A$ to the strict transform
of a boundary component.

### Contraction of the ramification

Run the log surface minimal model program starting from
$(P,A)$, using [Fujino, *Minimal model theory for log surfaces*,
Theorem 1.1](https://arxiv.org/pdf/1001.3902). At each stage
write $(P_i,A_i)$ for the normal $\mathbb Q$-factorial
surface and its reduced pushed-forward boundary, and $E_i$
for the pushforward of $E$. Thus $E_i\ge0$ represents
$`K_{P_i}+A_i`$. The program consists of contractions of
curves negative for this divisor and ends with a semiample
log canonical divisor, since (4) gives pseudo-effectivity.
The Iitaka dimension is preserved. More explicitly at a
contraction the log canonical divisor differs from the
pullback of its pushforward by a positive multiple of the
contracted curve, by intersection with that curve.

Each contracted curve belongs to the support of $E_i$,
since all other curves intersect this effective divisor
nonnegatively. Conversely every component of $E$ is
eventually contracted. On the last model a semiample
divisor of Iitaka dimension zero has a trivial positive
multiple, so its effective representative is zero.
In particular the image of $A$ stays in $A_i$ at every
stage. Indeed each connected component contains a curve
of coefficient zero in $E$ which survives, so every
contracted chain in that component maps into the image
of the surviving boundary.

Consider a nonboundary component $C_0$ of $E$. At the
stage where its transform $C$ is contracted we have
$$
              (K_{P_i}+A_i+C)\cdot C<0 \tag{5}
$$
by negativity of the contraction and $C^2<0$. We check
that its normalization has genus zero and at most one
point above $A_i$. The inclusion of the image of $A$ in
$A_i$ then gives the same statement for $C_0$ with
respect to $A$.

### Counting points on the normalization

Here is the adjunction detail for (5), including singular
points of $P_i$. Take its minimal resolution $\pi:Q\to P_i$
and write
$$
          \pi^*(K_{P_i}+A_i+C)=K_Q+A'+C'+G
$$
with strict transforms $A',C'$ and $G$ exceptional.
We have $K_Q\cdot H\ge0$ for every exceptional curve $H$
by adjunction, negative self-intersection and minimality.
Consequently $G\ge0$ by negative definiteness of the
exceptional intersection matrix. We use here that for
such a matrix with nonnegative off-diagonal entries an
exceptional divisor intersecting each exceptional curve
nonpositively is effective. Otherwise intersect it with
its nonzero negative part to obtain a positive number.

Over a singular point of $C\cap A_i$, each exceptional
component meeting $C'$ has coefficient at least one in
$G$. To see this choose a path of exceptional components
from that component to one meeting $A'$, using connectedness
of the fibre. Let $H_0$ be their reduced sum. Then
$$
                  (K_Q+A'+C'+H_0)\cdot H\ge0
$$
for every exceptional curve. Off the path this follows
from $K_Q\cdot H\ge0$. On the path use adjunction and
count at least two intersections with the other curves,
including the contacts with $C'$ and $A'$ at the ends.
The same calculation works for a path of one component.
Thus $G-H_0\ge0$ by the preceding matrix argument.

Intersecting the displayed pullback with $C'$ now gives
$$
       (K_{P_i}+A_i+C)\cdot C
            \ge 2g(\widetilde C)-2+
                  \#\{q\in\widetilde C:q\text{ lies over }A_i\}.
$$
Indeed $K_Q+C'$ gives twice the arithmetic genus minus
two, and every branch above the boundary contributes
at least one intersection with $A'+G$. This proves the
assertion by (5).

### The polynomial curves

An interior branch curve has a ramification curve over
it with positive coefficient in $E$. Indeed over its
generic point the finite extension is flat by torsion
freeness over a discrete valuation ring, and residue
extensions are separable. Some ramification index must
therefore exceed one, so the ordinary ramification formula
gives positive coefficient. Its strict
transform $C_0$ maps nonconstantly to the target. Hence
its normalization must meet the boundary, since $S$
is affine. By the preceding calculation its open part
is an affine line. Thus the branch curve is parametrized
by polynomials $u,v,r$ satisfying (2).

If any of the three is identically zero we have (3).
Otherwise $u,v$ cannot both have positive degree since
the degree of $ruv$ would exceed that of $u+v+1$.
If $u$ is constant and $v$ nonconstant, the polynomial
identity $(ru-1)v=u+1$ forces $u=-1$. The other case
is symmetric, and if both are constant the parametrization
is constant. This proves (3).

<a id="real"></a>

## 4. The positive quadrant

Return to Section 2 and take a real closure of the
ordered relative constant field. By (3) the finite cover
is étale over the positive quadrant $u,v>0$ after
discarding at most finitely many points. Indeed the
non-étale locus has closed image, and its curve components
are disjoint from this quadrant. We may further discard
finitely many points to have the projective map to the
conic defined throughout the inverse image. A rational
map from a normal surface to projective space is defined
in codimension one by properness.

This remaining quadrant is semialgebraically connected.
It has a point with real lift by the ordering at the
generic point and real closed field transfer. Every point
of it therefore has a real lift. One way to see this is
to use the trace pairing on the finite étale algebra.
Its signature is the number of real factors, since each
quadratic nonreal factor contributes one positive and
one negative direction. The signature is semialgebraic
and locally constant by nondegeneracy, hence constant
on the quadrant with the finite set removed.

At every such lift the sphere and the word give a
nonzero projective point $[p:q:s:h]$ with
$$
          p^2+q^2+s^2=h^2,\qquad
          Lu p+(Z/10)v q+s=(u+v+1)h .
$$
Cauchy–Schwarz requires
$$
               L^2u^2+(Z/10)^2v^2+1\ge(u+v+1)^2 .
$$
This fails on an open set near $u=v=0$ on the positive
side, already for sufficiently small equal positive
$u,v$. Thus independent $X,Y$ are impossible. This
finishes (1).
