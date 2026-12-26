# DD. The dimension of the sphere image

<a id="result"></a>

## 1. A converse for two independent denominators

Use the [odd one-digit setting](dd-moving-divisor.md#result)
under [(V)](window-torus.md#scope). Write
$$
     U=TB/c,\qquad V=10b/c,\qquad N=Z/10,
     \qquad [p:q:s:h]=[x/B:y/b:z/c:\mathcal R].
$$
Suppose $B,b$ are algebraically independent over the decimal
torus field $K$. Then
$$
             \boxed{\operatorname{trdeg}_K K([p:q:s:h])=2.} \tag{1}
$$
Thus the normalized projective point is generic on the
sphere. It already is
[algebraic over $K(B,b)$](dd-moving-divisor.md#result).
Conversely, by (1) the two denominators are algebraic over
the field of this point and the torus. There is no condition
on the algebraicity of $D$.

The identities are
$$
       p^2+q^2+s^2=h^2,\qquad
       (Lp-h)U+(Nq-h)V=h-s . \tag{2}
$$
Neither $Lp=h$ nor $Nq=h$ is possible. Indeed both would
make a rational integer congruent to 3 modulo 4 a sum of
two rational squares, using $L^2-1$ or $N^2-1$. Also
$s\ne h$ by positivity of $x,y$. Set
$$
       a=(h-s)/(Lp-h),\qquad d=(h-s)/(Nq-h),\qquad
       U/a+V/d=1. \tag{3}
$$
We have $a,d\ne-1$. For $a=-1$ we would get $s=Lp$,
hence $B\mid cL$ by coprimality of $x,B$. Similarly
$d=-1$ would imply $b\mid cN$. Either contradicts
[the radical bound](dd-radical.md#result).

These observations already exclude a zero-dimensional
image, since $U,V$ remain independent over an algebraic
extension of $K$. We rule out a curve image by constructing
two logarithmic differential forms.

<a id="surface"></a>

## 2. An affine surface with two extra functions

Use the torus coordinates and inverses together with
$$
                U,\quad V,\quad
                P=V(V+1)/U,\quad Q=U(U+1)/V .
$$
These are integral outside the decimal primes up to bounded
denominators by [the divisibilities](dd-moving-ratio.md#result).
Normalize this affine locus in the field obtained by
adjoining $[p:q:s:h]$, a finite extension. By the
[logarithmic dimension bound and affine subadditivity](dd-moving-surface.md#fibre)
a geometric generic fibre over the torus has logarithmic
Kodaira dimension at most zero. In this application the
surface has equations
$$
            UP=V(V+1),\qquad VQ=U(U+1) \tag{4}
$$
among its affine relations. The proof uses these relations
even over $U=V=0$ and does not invert $D$.

Let $K'$ be the relative algebraic closure of $K$ in this
function field. It embeds in the rational sequence field.
Suppose the sphere image is a curve, and take its smooth
projective model $C$ over $K'$. The functions $a,d$ live on
$C$ and cannot both be constant. The function field of
the surface over $K'$ is $K'(C)(U)$ with
$V=d(1-U/a)$ and $U$ transcendental over $K'(C)$.
For the differential argument extend the constants to
an algebraic closure and take a smooth resolution of the
surface with a morphism to $C$, resolving the graph if
necessary. This is still a proper modification over the
affine surface.

### Distinct poles on the curve

Every nonconstant $a$ has at least two **distinct**
geometric poles. At any pole the projective point
satisfies $Lp=h$, by (3). If there were a single pole,
it would be rational over $K'$ by characteristic zero.
At a point on the sphere over this ordered field $h\ne0$,
and $L^2-1$ would be a sum of two squares over $K'$.
Specialization in the sequence field gives the same
modulo 4 contradiction as before. The argument for $d$
uses $Nq=h$.

If $a$ is constant, $d$ has at least two distinct zeros
as well. Any such zero satisfies $s=h$, and the identity
$h-s=a(Lp-h)$ forces $Lp=h$ there. Again a single zero
would be rational. The symmetric statement holds for
constant $d$.

<a id="forms"></a>

## 3. Two independent logarithmic forms

For a differential $\omega$ on $C$ use the same notation
for its pullback. We will construct nonzero differentials
$\omega_1,\omega_2$ on $C$ with at most simple poles such
that
$$
          \Omega_1=\omega_1\wedge d\log U,\qquad
          \Omega_2=\omega_2\wedge d\log V
$$
are regular on the open model. They are then logarithmic
on a smooth compactification resolving the boundary and
the map to $C$. In fact, along any divisor, pullback of a
differential on a curve with at most simple poles is
logarithmic, and a wedge has at most one logarithmic
factor in a local uniformizer.

First consider a divisor where the base differential has
no pole. Along $U=0$ the function $V$ has value 0 or
$-1$ by (4). The image in $C$ is a point, since otherwise
(3) would make $d$ identically 0 or $-1$. Thus the
pulled-back regular differential restricts to zero there,
killing the residue of $d\log U$. The analogous argument
works for $V=0$. This already suffices if $C$ has positive
genus, using any nonzero holomorphic differential in
both forms.

### Poles of the intercepts

Suppose $C$ has genus zero. If $d$ varies, choose $\omega_1$
with simple poles at two distinct poles of $d$ and no
other poles. One may take the logarithmic differential
of a coordinate with that zero and pole. At either chosen
point, wedging with $\omega_1$ permits replacing $d\log U$
by $d\log(1-V/d)$ by (3). On the open model $V$ is regular
so $1-V/d$ has value 1 on each divisor above the point.
Its logarithmic differential kills the possible residue.
This constructs $\Omega_1$. Symmetrically, if $a$ varies,
the same choice using two poles of $a$ gives $\Omega_2$.

### A constant intercept

If $a$ is constant, keep the preceding $\omega_1$ and
choose $\omega_2$ with simple poles at two distinct
zeros of $d$. At such a point we have $V=0$ on the open
model by $V=d(1-U/a)$, so $U$ has value 0 or $-1$ by (4).
Wedging with $\omega_2$, replace $d\log V$ by
$d\log(1-U/a)$. The argument $1-U/a$ restricts to a
nonzero constant, since $a\ne0,-1$. This again gives
regularity. The case where $d$ is constant is symmetric.

Finally $\Omega_1,\Omega_2$ are independent. Their ratio
is a nonzero function of the curve times $V/U$ by (3),
and $V/U$ varies with $U$ on its generic fibre. There
would thus be two independent logarithmic canonical
sections, contradicting Section 2. This proves (1).

<a id="bound"></a>

## 4. Pulling back the differential of the sphere

Keep the independence assumption of (1). Write
$$
 \begin{gathered}
       g=\gcd(x,y,z),\qquad \alpha_2=\log_{10}2,\quad
       \alpha_5=\log_{10}5,\qquad
       w=v_2(5(10^t B+b)+c),\\
       \lambda=\lim k/t,\quad \nu=\lim n/t,\quad
       \tau=\max(0,\min(\nu,\lambda-\nu)).
 \end{gathered}
$$
Then
$$
 \boxed{
       \alpha_2\min(w,2n)+\alpha_5v_5(B)+2\log_{10} g
                     \le \log_{10}Y+\tau t+o(t).
 } \tag{5}
$$
For instance at high depth and $k\le n+o(t)$, (5) and
[the radical inequality](dd-radical.md#independent) give
$$
            2n\alpha_2+v_5(B)\alpha_5+\log_{10}g
                    \le t/2+o(t),
$$
by adding the estimates and using $DY=b$.

### The homogeneous form

Use the homogeneous coordinates
$$
       [A:J:C:H]=[cYx:cXy:DXYz:cDXY\mathcal R]
$$
on the same sphere. At the sequence divide all four
entries by $g$. They are still integers. For $H$ use
$H^2=A^2+J^2+C^2$ and rationality. We also have $D\mid H$
after this division, by the
[norm denominator](dd-odd-windows.md#growth) and $(D,g)=1$.

Write $\theta$ for the wedge of the torus logarithmic
differentials, appending $d\log D$ if $D$ is transcendental
over $K(B,b)$. Use the smooth model over the affine locus
of $D,X,Y,R$ and the torus, keeping both projective points
$[x:y:z]$ and $[A:J:C:H]$. By (1) the following is a nonzero
top differential with values in the pullback of the second
power of the hyperplane bundle of the sphere. Write
$$
    \Omega=\frac{\theta\wedge\Xi}{DXY},\qquad
    \Xi=\frac{A\,dJ\wedge dC-J\,dA\wedge dC+C\,dA\wedge dJ}{H}.
    \tag{6}
$$
Indeed $A/H,J/H$ are independent over the torus, and
the extra $D$ when used is independent over the field of
the point as well. The numerator is homogeneous of weight
three under changing the projective scale, with differentials
of the scaling factor cancelling. On the sphere one may
put any of the four entries in the denominator and use
the other three in the numerator up to sign, by
differentiating $A^2+J^2+C^2=H^2$. This also proves
regularity of $\Xi$ in projective charts.

### Division by the three denominator factors

We check regularity of (6) on the open model away from
the common loci $x=B=0$ and $y=b=0$, using the original
projective coordinates to specify $x=0,y=0$.
Only one of $D,X,Y$ can vanish at any point by the
affine relation $RXY=D(TX+10Y)+c$. Use a local scale for
$x,y,z$ to define $A,J,C$ by the displayed products and
$H$ by their sphere equation with the prescribed rational
sign. This last function is regular by normality.

* At $X=0$ the entry $A$ is a unit and $J,C$ are divisible
  by $X$. In the expression of $\Xi$ with denominator $A$,
  even $dJ\wedge dC$ is divisible by $X$, since the two
  leading terms involving $dX$ wedge to zero.
* At $Y=0$ interchange $A,J$.
* At $D=0$ use $A$ a unit and $C,H$ divisible by $D$.
  Here $H=cDXY(TLx+Zy+z)/(TB+10b+c)$ with denominator
  a unit. The same calculation gives the factor $D$.
  If $d\log D$ was appended to $\theta$, wedging first
  with $dD$ gives two factors of $D$ from $\Xi$,
  paying for this extra denominator too.

Thus the [top differential test](window-torus.md#volume)
in base ten gives
$$
                          \sum_{v\in S}\log_{10}|f_v|_v
                                  \ge-o(t), \tag{7}
$$
where $S=\{\infty,2,5\}$ and $f_v$ is the coefficient of
(6) in a wedge of logarithmic differentials at the chosen
place, using our **integral** homogeneous scale.

For precision, apply that test to the scalar differential
$\Omega/H^2$. Its poles away from the two common loci are
bounded by twice the hyperplane $H=0$. On resolving the
common ideals the remaining poles are bounded by fixed
multiples of their effective pullback divisors. Their
outside contributions are $o(t)$, since the original
coordinate pairs $x,B$ and $y,b$ are coprime, exactly
as in [the vertical divisor argument](window-units.md#vertical).
At the other good primes the hyperplane costs at most
$`2v_p(H)\log_{10}p`$. This cancels the extra factor
$H^{-2}$ at $S$ by the product formula, giving (7).
In particular the test does not require a small denominator
for a preferred affine chart of the sphere.

<a id="local"></a>

## 5. The three local estimates

At 2 both $C,H$ are units by
[the primitive sphere](dd-odd-windows.md#depth), and
$v_2(AJ)\ge\min(w,2n)$. Use
$$
                \Xi=\frac{AJC}{H}
                         d\log(A/C)\wedge d\log(J/C).
$$
All of $D,X,Y$ are odd. This gives
$v_2(f_2)\ge\min(w,2n)$.

At 5 if $5\mid D$ then $X,Y$ are units, by the
[three patterns](dd-odd-windows.md#five) when $c=5$
and by $RXY=D(TX+10Y)+c$ otherwise. The entries $C,H$
have depth at least $v_5(D)$ and $v_5(A)=v_5(J)=v_5(c)$
by reducedness. Use the expression with denominator $A$
and numerator coefficient $JCH$. After division by
$DXY$ it gives depth at least $v_5(D)$. If $5\nmid D$
but $5\mid XY$, then $c=5$, $5\nmid Y$, and
$v_5(X)\ge2$ by the same patterns. Now $v_5(A)=1$ and
$C,J$ each have depth at least $v_5(X)$. The same
expression gives depth at least $v_5(X)-1$ after division.
When all denominator factors are units, put an entry of
minimum valuation in the denominator of $\Xi$ to get
nonnegative depth. Thus $v_5(f_5)\ge v_5(B)-O(1)$.

### Differentiating the word at infinity

Use affine coordinates $p=A/H,\ q=J/H,\ s=C/H$ in (2).
Write $e(f)$ for the limiting base-ten logarithm of a
positive quantity divided by $t$, passing to subsequences
as needed. Set
$$
       \beta_0=e(B)>0,\qquad \psi=e(Y),\qquad
       \ell=\max(\nu,\lambda-\nu),\qquad \gamma=e(g).
$$
The carrier estimate $p<1/5$ and digit lengths give
$$
 \begin{gathered}
       e(\mathcal R)=\ell,\quad e(q)=\lambda-\nu-\ell,
       \quad e(s)=\nu-\ell,\qquad e(p)\le-\lambda,\\
       e(U)=1+\beta_0,\quad e(V)=1,\qquad
       e(H)=\beta_0+\psi+\ell-\gamma .
 \end{gathered}
$$
For $p$ use $Lp<1+(V+1)/U$ directly from (2).
In particular both coefficients in
$$
        \Lambda=(Lp-1)U\,d\log U+(Nq-1)V\,d\log V
$$
have upper exponent $1+\tau$, since
$\lambda-\ell\le\tau$ and their sum is $1-s$.

Modulo base differentials, (2) gives
$$
      LU\,dp+NV\,dq+ds=-\Lambda,\qquad
      p\,dp+q\,dq+s\,ds=0.
$$
Consequently the sphere differential
$`\Xi=H^2\,dp\wedge dq/s`$ has the following two expressions
up to sign,
$$
           \frac{H^2\,\Lambda\wedge dq}{LU s-p},
                  \qquad
           \frac{H^2\,\Lambda\wedge ds}{LU q-NV p}.
$$
If $\lambda\le2\nu$ use the first. Then $e(s)=0$ and the
denominator has exponent $1+\beta_0+\lambda$. If
$\lambda\ge2\nu$ use the second. Now $e(q)=0$ and the
denominator has the same exponent since
$e(NV p)\le1+\nu-\lambda$. In either case replacing the
last differential by its logarithmic version costs the
exponent $\lambda-2\ell$.

After wedging with $\theta$ we can choose a single
logarithmic wedge in (7) with coefficient at most twice
the largest of the two bounds just obtained. Indeed both
summands are multiples of a common top differential.
Choose the nonzero summand with larger absolute scalar
in that trivialization and use its logarithmic wedge.
Including the denominator $DXY$ in (6), this yields
$$
 \begin{aligned}
     \limsup \frac{\log_{10}|f_\infty|}{t}
        &\le 2(\beta_0+\psi+\ell-\gamma)+1+\tau
             +\lambda-2\ell-(1+\beta_0+\lambda)-(\beta_0+\psi)\\
        &=\psi+\tau-2\gamma .
 \end{aligned}
$$
Substitution in (7) proves (5).
