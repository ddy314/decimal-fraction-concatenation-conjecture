# DD. A gap and the opposite denominator

<a id="result"></a>

## 1. The stronger independence statement

Assume [(V)](window-torus.md#scope) and use
[the odd one-digit notation](dd-moving-divisor.md#result).
Suppose $B,b$ are algebraically independent over the
decimal torus field $K$. For each $\epsilon=\pm1$ we have
$$
 \boxed{\begin{aligned}
       \frac{cB}{z}\left(\mathcal R-\epsilon\,y/b\right)
                    &\text{ is transcendental over } K(B),\\
       \frac{cb}{z}\left(\mathcal R-\epsilon\,x/B\right)
                    &\text{ is transcendental over } K(b).
 \end{aligned}} \tag{1}
$$
In particular the gaps in [the plane projection](dd-gap-projection.md#result)
remain transcendental even over the first original denominator.

We prove both assertions together. For the first put
$$
     U=TB/c,\quad V=10b/c,\quad L_0=L,\quad N=\epsilon Z/10,
     \qquad f=\frac{cx}{Bz},\qquad g=\frac{\epsilon cy}{bz}.
$$
For the second interchange $U,V$ and use
$L_0=Z/10$, $N=\epsilon L$, $f=cy/(bz)$ and
$g=\epsilon cx/(Bz)$. Set $h=c\mathcal R/z$ throughout.
Thus
$$
     f^2+g^2+1=h^2,\qquad L_0 U f+N V g+1=(U+V+1)h.
$$
Both $L_0$ and $N$ are even with absolute values at least 10.
The [primitive sphere](dd-odd-windows.md#depth) makes
$f,g$ even and $h$ a dyadic unit. Consequently
$$
      a=\frac1{h-g},\qquad j=af,\qquad
      2ah=a^2+j^2+1,\qquad 2ag=a^2+j^2-1
      \tag{2}
$$
have $v_2(a)=0$ and $v_2(j)>0$.
The assertion is exactly that $U,a$ are algebraically
independent.

Use the affine locus of the torus with inverses and
$U,V,V(V+1)/U,U(U+1)/V$, normalized in the field obtained
by adjoining the sphere point as in
[the sphere image proof](dd-sphere-image.md#surface).
Each geometric generic surface has logarithmic Kodaira
dimension at most zero. We work first over the relative
constants $K'$ on the selected component, a finite extension
of $K$ inside the rational sequence field. The two functions
$a,j$ are independent by
[the full sphere image](dd-sphere-image.md#result).

<a id="line"></a>

## 2. A line with two pairs of missing points

Suppose $a$ algebraic over $K'(U)$. Let $C$ be the
normalization of the affine $U$-line in $K'(U,a)$.
Its function field will be the base of a rational pencil
with coordinate $j$. Indeed by (2)
$$
 V=R/S,\qquad
 \begin{aligned}
   R&=(U+1)(a^2+j^2+1)-2L_0 Uj-2a,\\
   S&=(N-1)(a^2+j^2)-(N+1).
 \end{aligned} \tag{3}
$$
The full function field is $K'(C)(j)$ since $j$ is
transcendental over $K'(C)$ and (2) recovers the point.
The morphism to $C$ on the generic surface is regular
by normality and integrality over $K'[U]$.

Write
$$
     \kappa=\frac{N+1}{N-1},\qquad
     \ell=L_0^2-1,\qquad
     r=\frac{(U+1)a-1}{U},\qquad
     E=\ell-\frac2U-r^2.
$$
The constants $\kappa$ and $\ell$ are dyadic units
congruent to 3 modulo 4 at evaluation, so neither is
a square in $K'$. The two pairs of roots in $j$ are
$$
    S=0:\quad j=\pm\sqrt{\kappa-a^2},\qquad
    R=0:\quad j=\frac{U}{U+1}(L_0\pm\sqrt E). \tag{4}
$$
The $S$-pair consists of two distinct geometric points
over the generic point of $C$, since $a$ is nonconstant.
The two root sets are disjoint. In fact a common
root would satisfy
$$
       L_0 Uj=(U+1)\frac{N}{N-1}-a .
$$
At evaluation the right side is a dyadic unit whereas
$L_0 U$ is even and either root of $S$ is dyadically
integral by (2). One can also square the equality first
to test it inside the rational sequence field.

All these points are missing on the generic open curve
over $C$. A pole of $V$ is excluded by regularity, and
$V=0$ would force $U(U+1)=0$. Hence the curve has positive
logarithmic Kodaira dimension. By
[subadditivity for curve fibres](window-torus.md#covers),
$C$ has negative logarithmic Kodaira dimension. We may take
the geometric generic fibre here since the rational
function field over $K'(C)$ gives geometric integrality.
As $C$ is affine it is a line geometrically. Its unique
point at infinity is rational over $K'$ and we can take
a coordinate $t$ over $K'$ with $U$ a nonconstant polynomial
in $t$. Thus $a,r$ are rational in $t$.

In particular $E$ is nonconstant. Otherwise $r^2=e-2/U$
for some constant $e$, with $r$ nonconstant. We cannot have
$e=0$ by positivity of $U$ at evaluation. Write $r=M/P$
in relatively prime polynomials. Since
$U=2P^2/(eP^2-M^2)$ is polynomial, $eP^2-M^2$ is constant.
Factoring over the algebraic closure shows both $P$ and $M$
constant, impossible. This also proves that both $R$-roots
are distinct on the generic line.

<a id="pairs"></a>

## 3. Logarithmic forms from the two pairs

Pass to an algebraic closure of the constants $K'$.
For either pair in (4) denote its roots by $j_1,j_2$ and put
$$
               Z_0=\frac{j-j_1}{j-j_2}.
$$
If the pair splits over the geometric $t$-line, meaning
both roots are rational functions of $t$, the forms below
are used directly. Otherwise work first over the quadratic
cover of this line splitting the roots, and use
$$
                  \omega\wedge d\log Z_0 \tag{5}
$$
for a differential $\omega$ on the splitting curve which
changes sign under its involution. Since $Z_0$ goes to its
reciprocal, (5) descends.

### Nonsplit pairs

The splitting field is obtained by adjoining $\sqrt{D(t)}$
for a nonconstant squarefree polynomial $D(t)$, using
$\kappa-a^2$ or $E$ in (4) and removing squares.
Here $D(t)$ is local notation, unrelated to the common
divisor. Its degree is even. Indeed $t=\infty$ is a
$K'$-point and neither radicand vanishes there at a
finite value of $a$ or $r$, by the dyadic nonsquares.
A pole of either radicand has even order.

Take $\omega=dt/\sqrt{D(t)}$. It is regular over the
finite line, also at simple branch points, and has at
most simple poles at infinity. Thus (5) is logarithmic
along the boundary. It is regular on the open model.
A zero or pole of $Z_0$ can only be vertical over the
$t$-line, by the missing points on the generic fibre.
At such a divisor the regular base differential kills
the residue. This argument can be checked upstairs at a
ramified divisor, then descended. For a top form of order
$m$ downstairs the order upstairs is $em+e-1$ with
ramification index $e$. Thus both the lower bound zero
on the open model and the lower bound $-1$ at the boundary
descend.

### Split pairs and collisions

For a split pair we use $\omega=dt/(t-t_0)$ at a suitable
finite $t_0$. This gives the same regularity away from
$t_0$ and the same logarithmic bound on the completion.
At a divisor above $t_0$, it suffices to have
$$
             Z_0/ (t-t_0)^m
              \ \text{with constant nonzero residue} \tag{6}
$$
for some integer $m$, since the extra logarithmic term
wedges to zero. The integer $m$ may vary with the divisor.

Here is a useful check of (6) when two finite roots
coalesce. If $j$ stays away from their common value,
including when $j$ has a pole, the residue of $Z_0$ is 1.
Otherwise suppose an equation at that point gives
$$
       \operatorname{ord}(j-j_*)\ge
             \operatorname{ord}(j-j_1)+\operatorname{ord}(j-j_2),
$$
where $j_*$ is a root of the other polynomial, simple at
$t_0$, expanded in the completed local ring of the base.
Both summands are positive. Thus the two differences
$j-j_i$ have the same initial terms as $j_*-j_i$,
respectively. These are nonzero series in $t-t_0$ by
generic disjointness, so (6) follows. One may work in the
completion of the divisorial valuation throughout.

For a split $S$-pair choose any $t_0$ with $a^2=\kappa$.
Such points exist since $a$ is nonconstant, and are finite
by the nonsquare argument. At the collision $j=0$, if
$R$ also vanishes, then $U\ne0$ since otherwise
$R=(a-1)^2$ at $j=0$. Thus $R_j=-2L_0 U$ is nonzero
there. The equation $R=VS$, with $V$ regular, gives the
required order inequality. This proves (6) and produces
a log canonical section for the $S$-pair in every case.

If the $R$-pair does not split, we now have a contradiction.
The forms (5) for the two pairs are independent since on
the generic line their relative logarithmic differentials
have disjoint pairs of poles. This violates the dimension
bound on the geometric generic surface.

<a id="split"></a>

## 4. The split numerator pair

Assume now the $R$-pair splits. Choose any zero of $E$.
It is finite by the argument at infinity. For the
$R$-pair take $t_0$ to be this zero. We will use (5)
over the open part of the model where the first two
numerators are each coprime to their denominators in the
following geometric sense. Include the original projective
point $[x:y:z]$ in the model by resolving the graph,
and remove the two closed loci $x=B=0$ and $y=b=0$.
This removal requires a separate dimension argument in
Section 5.

### The ordinary collision

Suppose $U(t_0)\ne0,-1$. Then $a$ is finite and the
two $R$-roots meet at $j=L_0 U/(U+1)\ne0$. At this
fibre $V$ is a unit since $U(U+1)/V$ is regular.
If $S$ vanishes at the meeting point its root is simple,
by the formula for $S$. The identity $S=R/V$ therefore
gives (6) by the same order calculation as before.

### The two exceptional values of $U$

If $U(t_0)=0$, then $r^2=\ell-2/U-E$ implies $Ur\to0$
and $a\to1$. The common $R$-root is $j=0$. A divisor
at which $j$ has this value would have $f=j/a\to0$.
Before interchanging $U,V$ the two projective ratios are
$$
             x/z=Uf/T,\qquad y/z=Vg/(10\epsilon).
$$
After interchange they are $y/z=Uf/10$ and
$x/z=Vg/(T\epsilon)$. Thus the numerator attached to $U$
would vanish together with its denominator, contrary to
the removal.
Thus $Z_0$ has residue 1.

If $U(t_0)=-1$, use
$$
                  w_0=\frac{(U+1)j}{U}-L_0.
$$
In this coordinate $Z_0=(w_0-\sqrt E)/(w_0+\sqrt E)$
up to inversion. It suffices to exclude a divisor where
$w_0\to0$. Here $r(t_0)^2=L_0^2+1$, in particular
$r(t_0)\ne1$. Thus
$$
            a=\frac{1+rU}{1+U},\qquad
            j=\frac{U(L_0+w_0)}{U+1}
$$
would have poles of the same order $e_0>0$. The limiting
ratio $j/a=-L_0/(1-r(t_0))$ has square different from
$-1$, since this value is real in an extension of the
given ordering. By (2) the pole order of $g$ is $e_0$.
The order of $S$ is $-2e_0$, whereas
$$
                     R=\frac{U^2}{U+1}(w_0^2-E)
$$
has order strictly greater than $-e_0$. It follows that
$V$ has order strictly greater than $e_0$, and $Vg$
vanishes. This is the other excluded common zero, by
the expression for the corresponding numerator divided by
$z$. As before, a vanishing ratio to $z$ implies vanishing
of the numerator in the projective reduction even if $z$
itself vanishes there. This proves (6) at either exceptional
value and finishes the regularity check on the smaller open.

<a id="descent"></a>

## 5. Using coprimality on the total model

To use this last form we work on the total model over $F$.
The [logarithmic dimension bound](window-torus.md#dimension)
still holds on the smaller open. Over the affine data
before the removal the model was proper. Outside the small
set of bad primes in that proof the reduction also avoids
the removed loci, by coprimality of $x,B$ and $y,b$ at
evaluation. This is the
[common-zero argument](window-units.md#lemma).

We first ensure that the form for the $S$-pair can be
chosen using logarithmic differentials only. This was
already done if it splits. In the nonsplit case of
Section 3, if $\deg D(t)\ge4$, both
$dt/\sqrt{D(t)}$ and $`t\,dt/\sqrt{D(t)}`$ satisfy the
same pole conditions and give two independent forms
on the geometric surface **before** removing anything.
This is impossible by the original dimension bound.
For $\deg D(t)=2$ the splitting curve has genus zero
with two points over infinity exchanged by the involution.
Use the logarithmic differential of a coordinate with
that zero and pole. It changes sign under the involution
and has the required regularity at every finite point.

Let $\theta$ be the wedge of the logarithmic differentials
of the torus. We now have, for each pair, a form
$$
                  \theta\wedge d\log u_0\wedge d\log Z_0
$$
over a finite extension, with the first relative factor
as just described or $u_0=t-t_0$. The possible quadratic
extension in $t$ for the $S$-pair disappears from the
form since the two relative factors change sign together
modulo the base. Thus each form is defined over a finite
extension of the torus field only.

Take a common finite Galois extension of the relative
constants $K'$ containing the coefficients and take
the tensor product of all conjugates over $K'$ for each
pair. These are sections of the same power of the log
canonical bundle on the total model. To verify this,
the forms have at worst logarithmic poles on the completion
by their construction. Regularity at horizontal divisors
on the smaller open is Sections 3 and 4. At vertical
divisors the wedge with $\theta$ kills all residues.
Explicitly, over a divisor of ramification index $e$ with
local parameters related by $u=\text{unit}\cdot w^e$,
write $\theta=du\wedge\theta_1+u\theta_2$ downstairs.
Each logarithmic wedge upstairs has order at least $e-1$,
as in [the ramification calculation](window-curve.md#form).
The tensor products therefore descend regularly. At the
boundary the logarithmic bound descends by the same
ramification formula.

Finally the two sections are independent. On the generic
$j$-line their coefficients as differentials in $j$
have poles at the corresponding root pair and no poles
at the other pair. This persists in the products because
the unordered pairs are defined over $K'(t)$, and the
relative logarithmic differential of a ratio of two
distinct linear factors has no zero on the projective
line. The ratio of the sections is thus nonconstant.
The logarithmic dimension bound on the smaller open
gives the last contradiction, proving (1).
