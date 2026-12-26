# DD. A moving pair of denominators

<a id="result"></a>

## 1. A restriction on every relative curve

Assume [the truncated inequality (V)](window-torus.md#scope).
Use [the odd one-digit notation](dd-moving-divisor.md#result),
in particular
$$
 \begin{gathered}
  t=m_2,\quad n=n_3\ge2,\quad k=n_2+n-t-1>0,\\
  T=10^{t+1},\quad L=10^k,\quad Z=10^n,\quad c=b_3,\\
  B=b_1=DX,\qquad b=b_2=DY,\qquad
  RXY=TB+10b+c,\qquad D=\gcd(B,b).
 \end{gathered}
$$
Let $t\to\infty$ with all length ratios convergent and use
the [small field](window-torus.md#scale) $F$ at scale $t$.
Write $K=F(\mathbb T)$ for the field of the decimal torus
of $T,L,Z$, allowing fixed divisions of its powers.
Set
$$
 \delta=\lim \frac{\log_{10}D}{t},\qquad
 \xi=\lim \frac{\log_{10}X}{t},\qquad
 \psi=\lim \frac{\log_{10}Y}{t}=1-\delta,\qquad
 \lambda=\lim k/t,\qquad \nu=\lim n/t .
$$
The [small-divisor exclusion](dd-dyadic-gap.md#result) gives
$\delta>0$. In particular $\psi<1$.

Suppose
$$
               \operatorname{trdeg}_K K(D,X,Y)=1 . \tag{1}
$$
Use the affine coordinates $D,X,Y,R$, the torus coordinates
and their inverses, and keep the projective point of the conic
on a model projective over this affine locus. Then the smooth
geometric generic curve is a projective line with **exactly
two missing points, conjugate over a quadratic extension of
the small constants**. In particular it has no rational end.
If $\nu,\lambda>0$ the two points are nonreal. For $\nu>0$
this last assertion also holds without $\lambda>0$ unless
the pole order of $B$ exceeds that of $b$.

The [field at 2](#dyadic) forces $v_5(DXYR)=o(t)$.
The [strict depth bound](#depth) gives $\nu<1/2$ at either
of the high depths $w=2n-2$ or $w\ge2n$. Other consequences
include the following.

* If $D$ and either $X$ or $Y$ are algebraic over $K$, then
  all three are algebraic. Thus the
  [Laurent conclusions](dd-moving-divisor.md#laurent) hold,
  including $n=o(t)$ and $\lambda>0$.
* If $X,Y$ are both algebraic and $\nu>0$, then $D$ moves on
  a curve with nonreal ends. This includes algebraic $X,Y$
  of positive limiting exponents.

The central point is to bound the leading ratio of two
denominators even when **both** move on a relative affine
line. We first give the differential argument for this.

<a id="leading"></a>

## 2. Comparing leading coefficients at an end

Use a smooth model projective over an affine locus as in
[the constant-term lemma](window-curve.md#statement).
Take a relative rational curve over $K$ with one or two
points removed geometrically. In the two-point case suppose
the points split over $K$ or over a quadratic constant
extension $F'/F$. Let $X,Y$ be nonzero regular functions
with positive integer values at evaluation. Suppose that
at a chosen missing point they have equal orders, possibly
zero. Write $r$ for the value of $X/Y$ there. For a nonzero
torus rational function $a$ over the splitting constants
write $\mu(a)$ for its lowest limiting exponent, the difference
of the lowest exponents of its numerator and denominator.
We have
$$
                     \boxed{\mu(r)\ge-\psi.} \tag{2}
$$
Here $\psi$ is the limiting size exponent of $Y$. This lemma
does not require the word or the sphere.

### A regular tensor in one variable

Let $\theta$ be the wedge of the logarithmic differentials
of the base torus, and $s$ a coordinate on the completed line
with the chosen end at infinity. For one end take $s$ over
$K$. For two take it over the splitting field, with the
other end at zero. We construct tensors $\Omega_f$ of
a common positive degree $m$ for $f=X,Y$.

* With one end write $f=C_f\prod_i(s-a_i)$ over an algebraic
  extension of the base. Both polynomials have the same
  degree $m$. If $m=0$ then $r=X/Y$ on the base, and (2)
  follows from $2^{v_2(Y)}5^{v_5(Y)}\le Y$ and
  $v_p(r)=\mu(r)t+o(t)$ for $p=2,5$, since $X$ is integral.
  For $m>0$ put
  $$
             \Omega_f=C_f(\theta\wedge ds)^{\otimes m}.
  $$
* With two ends write
  $`f=C_f s^{j-d_f}\prod_{i=1}^{d_f}(s-a_i)`$ with $a_i\ne0$,
  so the highest exponent $j$ is the same for both functions.
  Choose $m\ge\max(1,d_X,d_Y)$ and put
  $$
             \Omega_f=C_f s^j(\theta\wedge d\log s)^{\otimes m}.
  $$

In both cases $\Omega_X=r\Omega_Y$. Moreover $\Omega_f/f$
is a tensor product of logarithmic wedges. Each root gives
one factor $\theta\wedge d\log(s-a_i)$, since the differential
of $a_i$ disappears after wedging with $\theta$. In the
two-point case pad with $m-d_f$ copies of
$\theta\wedge d\log s$.

For rational ends use these tensors as they stand. In the
conjugate case multiply each tensor by its conjugate, so that
it descends, and write $h=2$ in this case and $h=1$ otherwise.
Denote the resulting tensors by $\Psi_f$ and write $r_0$
for $r\bar r$ or $r$, respectively. Thus
$$
          \Psi_X=r_0\Psi_Y,\qquad \mu(r_0)=h\mu(r).
$$
The last equality uses that conjugating the constants
preserves the monomial support.

### Verification at the boundary

The tensors $\Psi_f/f^h$ are logarithmic on any smooth
completion after including the divisors of the data downstairs.
More precisely they have order at least $-mh$ along every
prime divisor, and $\Psi_f$ is **regular on the open model**.
For the first bound work over a finite extension of the base
field containing the roots and the ends. Above a divisor of
ramification index $e$ each wedge of logarithmic differentials
has at worst a simple pole. The correction for pullback of
a tensor of degree $mh$ is $mh(e-1)$, giving the stated
bound downstairs.

For regularity at open horizontal divisors use the defining
expressions of $\Omega_f$ on the affine line or punctured
line. At a vertical divisor $E$ use $f$ regular and the
factorization of $\Omega_f/f$. As in
[the squared differential calculation](window-curve.md#form),
locally at $E$ with parameter $u$ one can write
$\theta=du\wedge\theta_1+u\theta_2$ with regular forms.
Indeed $\theta$ restricts to zero there. Each logarithmic
wedge upstairs has order at least $e-1$. For $u$ a unit
times $w^e$ the possible pole in $dw/w$ wedges to zero
against the leading term of $du$. This proves regularity
after the ramification correction, also for the conjugate
product.

### Applying (V)

Apply the [top differential test](window-torus.md#volume)
to $\Psi_Y$, with the logarithmic comparison factors
$Y^h$ at infinity and $X^h/r_0$ at 2 and 5. To spell out
the tensor version, in the absolute construction append
the logarithmic small-base differentials in every wedge.
The same pole calculation applies, up to a base divisor
of height $o(t)$. On the projective model use
$`\operatorname{div}(\Psi_Y)+mh\,D'`$ with $D'$ the enlarged
reduced boundary. At the three places this divisor dominates
the divisors of the respective comparison factors by the
logarithmic bounds. Outside those places regularity pays
$mh$ times the truncated count, up to $o(t)$ as in the
linked argument. Multiplying (V) by $mh$ therefore gives
$$
        -h\log_{10}Y+
        \sum_{p=2,5}\big(hv_p(X)-v_p(r_0)\big)\log_{10}p
        \le o(t).
$$
At either prime $v_p(r_0)=h\mu(r)t+o(t)$ by dominance of
the lowest term. Since $X$ is integral, this proves (2).

<a id="ends"></a>

## 3. The conic at the ends

By [algebraicity of the projective point](dd-moving-divisor.md#result)
the model of Section 1 has relative dimension one under (1).
The [curve argument](dd-common-growth.md#curve) gives genus
zero with one or two missing points. It also gives relative
constant field $K$ after dividing torus powers, and the
assertion on the splitting field in the two-point case by
[the relative coordinate lemma](window-units.md#lemma),
using $D,1$ as the coprime pair.

At least one of $B,b$ is nonconstant on the curve.
Otherwise [recovery of the common divisor](dd-moving-divisor.md#laurent)
would make all three of $D,X,Y$ algebraic over $K$.
Choose an end where at least one of $B,b$ has a pole.
Use the value $[u:v:w:h]$ at this point of the map to
projective space given by
$$
      [x/B:y/b:z/c:\mathcal R].
$$
It satisfies $u^2+v^2+w^2=h^2$.
The linear condition before specialization is
$$
        TBLu+bZv+cw=(TB+10b+c)h .
$$

If the pole order of $B$ is strictly larger, then $Lu=h$
at the end. This is impossible over $K$ since it would make
$L^2-1$ a sum of two squares. Indeed $u\ne0$ by the sphere
over an ordered field, and on specializing the torus at
the sequence and then the small coefficients we have
$L^2-1\equiv3\bmod4$. If the pole order of $b$ is larger,
the condition is $Zv=10h$, and $(Z^2-100)/4\equiv3\bmod4$
gives the same contradiction. Over ordered splitting
constants these two cases are still impossible for
$\lambda>0$ and $\nu>0$, respectively. In fact we may
then specialize the corresponding monomial to be arbitrarily
small and positive, contradicting the sphere.

Suppose instead that the orders are equal. Then $X,Y$
also have equal orders. By (2) the ratio $r$ at this end
satisfies
$$
                  \mu(Tr)\ge 1-\psi=\delta>0.
$$
Write $P=Tr$, $J=(PL)^2+Z^2$ and $Q=P+10$. At the end
the linear relation becomes $PLu+Zv=Qh$. Specialize
along an integral direction close to the limiting length
vector, keeping the terms in the relevant finite supports
distinct. Towards zero we have $P\to0$ and $L$ bounded.
If $\nu>0$, also $Z\to0$, so $J<Q^2$ and Cauchy–Schwarz
excludes a point over ordered constants.

For $\nu=0$ we have $Z\in F$. A rational end is still
impossible. The identity
$$
            (Zu-PLv)^2=(J-Q^2)h^2-Jw^2
$$
would make $J-Q^2$ a square if $w=0$ and otherwise would
make $(J-Q^2)(h/w)^2-J$ a square. Use
[the dyadic test at a rational pole](dd-common-growth.md#curve)
with its $Y=1$. Only $P\to0$ and bounded $L$ are needed
there. Explicitly $Z^2-100$ is a nonsquare, excluding
$w=0$ and a pole of $h/w$. At a finite limit $a$ of
$h/w$, the constant $(Z^2-100)a^2-Z^2$ cannot be a square
even allowing zero. For $a\ne0$ divide by
$2^{2\min(1+v_2(a),n)}$ after rational specialization.
The two negative squares give 2 or 3 modulo 4 and $Z^2a^2$
vanishes modulo 4. For $a=0$ the sign suffices.

This proves all assertions on the ends. In particular every
nonconstant regular function over $K$ has poles at **both**
ends, since the pole divisor is stable under conjugation.
There is no nonconstant unit on the generic open curve
defined over $K$.

Finally, if $D$ and $X$ are algebraic over $K$ but $Y$
is not, (1) holds and
$$
                (RX-10D)Y=TDX+c
$$
would make $Y$ such a unit. With $D,Y$ algebraic use
$(RY-TD)X=10DY+c$ instead. If both $X,Y$ are algebraic
and $\nu>0$, the [Laurent conclusions](dd-moving-divisor.md#laurent)
exclude algebraic $D$, and its poles give equal orders
for $B,b$. These observations prove the implications in
Section 1.

<a id="dyadic"></a>

## 4. The quadratic end field at 2

Keep (1) and write $F'=F(\sqrt a)$ for the quadratic
extension splitting the ends. We claim
$$
       \boxed{a\text{ is nonsquare in }\mathbb Q_2
              \text{ on a set in the ultrafilter}.} \tag{3}
$$
Here $a$ is evaluated as a sequence of rational numbers.
In particular for every fixed nonzero regular function $f$
on the model we have
$$
         v_5(f)\le v_2(f)+o(t),\qquad
         v_5(DXYR)=o(t). \tag{4}
$$

To prove (3), if $a$ were a square at 2 along the ultrafilter
the splitting constants would embed in the ultraproduct of
the dyadic fields. Specialize the point of Section 3 at
a pole of $B$ or $b$. For unequal orders specialize the
remaining torus powers at evaluation. The relations
$Lu=h$ and $Zv=10h$ are each impossible on the sphere
over $\mathbb Q_2$. A zero sum of three squares is trivial
by scaling and reduction modulo 4. Otherwise we would express
a dyadic unit congruent to 3 modulo 4 as a sum of two
squares, again impossible by scaling.

At equal orders take the integral direction towards $P=0$
as in Section 3 and take the limit **projectively**, by
removing the common order of the four coordinates. The
specialized point is defined over $F'$. For $\nu>0$ it
has $h=0$, and for $\nu=0$ it has $Zv=10h$. Both have just
been excluded over the dyadic field. These contradictions
prove (3).

### The least torus exponent of each mode

Use the Laurent construction of
[the relative coordinate lemma](window-units.md#equality)
after extending constants to $F'$. Its rescaling by vertical
divisors works equally for real conjugate ends. Write
$$
          \bar s=M/s,\qquad f=\sum_j c_j s^j,\qquad
          c_j\in F'[\mathbb T],\qquad M\in K^\times.
$$
Here $s$ has zero and pole at the two ends and the bar is
the nontrivial automorphism on constants. By a further
fixed division and scaling $s$ by a torus monomial we may
assume $\mu(M)=0$. Indeed the lowest exponent of $M$ comes
from a single quotient of monomials.

By (3), conjugation preserves the 2-adic valuation at
evaluation, so $v_2(s)=v_2(M)/2=o(t)$. Each nonzero mode
$c_j s^j$ has valuation at least $v_p(f)-o(t)$ at $p=2,5$
and magnitude at most $`|f|_\infty 10^{o(t)}`$ at infinity.
These are the [derivative and interpolation estimates](window-units.md#equality)
in the proof of the equality lemma, which only need that
the derivative changes by a sign. In particular
$$
          v_2(f)/t=\min_{c_j\ne0}\mu(c_j)+o(1). \tag{5}
$$
At 5 the two terms of a conjugate pair have limiting
valuations of the form $\mu(c_j)\pm j\lim v_5(s)/t$,
since $`c_{-j}=\bar c_j M^j`$. Their minimum is at most
$\mu(c_j)$. The constant term has the same limiting
valuation at both primes. This is the
[comparison of the two finite places](a1-js-shells.md#circle),
here with the direction determined by (3), and proves the
first assertion of (4). For the second use that all four
coordinates are odd integers.

<a id="depth"></a>

## 5. A strict depth bound

Still under (1), write
$$
      w=v_2\big(5(10^tB+b)+c\big),\qquad
      \omega=\lim w/t .
$$
Then
$$
               \boxed{\omega<1.} \tag{6}
$$
In particular the high ranges $w=2n-2$ and $w\ge2n$
require $\nu<1/2$. For $\omega>0$ the ends are necessarily
nonreal even if $k=o(t)$. The same bound (6) holds in
relative dimension zero, where in fact $\omega=0$.

Indeed let $\omega>0$. The regular function $5b+c$
has limiting 2-adic valuation at least $\min(1,\omega)$.
By (5) all torus exponents in $D,X,Y,R$ are nonnegative,
and all those in $5b+c$ are strictly positive. The
coefficients of exponent zero in the torus are Laurent
polynomials in $s$, and satisfy
$$
            D_0Y_0=-c/5,\qquad R_0X_0Y_0=-c .
$$
They are all nonzero constants in $F$. In fact the
products make every factor a Laurent monomial in $s$,
and conjugation $s\mapsto M_0/s$ at the lowest exponent
fixes each of these factors, forcing degree zero. Here
$M_0\in F^\times$ is the ratio of the leading coefficients
at the lowest terms of $M$.

### Positivity on a real component

If $F'$ is real in the given ordering, choose the embedding
and the sign of $s$ at evaluation. Over a real closure,
on the product of the positive torus and this half-line
the four coordinates are everywhere defined Laurent
polynomials. On this product one has
$$
        \Delta=(TBL)^2+(bZ)^2+c^2-(TB+10b+c)^2\ge0 .
$$
Indeed the projective point gives the inequality by
Cauchy–Schwarz where defined, hence everywhere by continuity.
The same argument works for nonreal $F'$ when $M$ is a
positive constant, using $s\bar s=M$ and the real circle
instead. The rational map is defined on a dense open of
this real parameter space, as one can also see using the
ordinary rational parametrization of the circle over a real
closure.

The functions $D,X,Y$ are positive throughout this
component. Start where all three are positive by evaluation
and real closed field transfer. A first zero of $X$ or $Y$
with $D>0$ contradicts $RXY=D(TX+10Y)+c$. At $D=0$ the
other factors are nonzero and on approach the linear
term $-2cD(TX+10Y)$ dominates in $\Delta$, again impossible.
This is the [positive component argument](dd-moving-divisor.md#laurent).
Taking the torus towards zero along a nearby integral
direction at fixed $s$ now contradicts $b\to-c/5$.
Consequently the ends are nonreal and $M$ is nonconstant.

### Excluding equality

The function $b$ cannot be constant on the generic curve.
Otherwise $DY=b$ would make $D,Y$ units and hence constants,
and $X$ divides the nonzero constant $10b+c$ there.
Assume $\omega\ge1$. The regular function
$$
                       f=(5b+c)/T
$$
has $v_2(f)\ge-o(t)$ and real logarithm at most $o(t)$.
Thus it attains the bound of
[the equality lemma](window-units.md#equality). Since $f$
is nonconstant on the curve, the angular norm is a monomial
times a constant in the Laurent coordinate construction.
For clarity, a nonzero pair of opposite modes of $f$ has
product $`c_j c_{-j}`$ in the base Laurent ring, of smallest
exponent nonnegative and largest exponent nonpositive by
the mode estimates. Hence the product is a constant, and
both coefficients are Laurent units. The formula
$`c_{-j}=\bar c_j M^j`$ makes $M$ a monomial times a constant.
As $\mu(M)=0$, it is constant, positive by the nonreal
conjugation at evaluation. This was excluded above.

In relative dimension zero the
[Laurent description and positivity](dd-moving-divisor.md#laurent)
already give a positive constant term of $b$. Thus the
lowest term of $5b+c$ is nonzero of exponent zero, giving
$\omega=0$ as claimed.
