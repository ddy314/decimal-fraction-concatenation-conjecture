# A1. The two signs at the third denominator

<a id="result"></a>

## 1. A restriction on the first radius shell

Assume [the truncated height inequality (V)](window-torus.md#scope).
On the first radius shell
$$
   N=4g+1,\qquad k\ge 2g+2,\qquad b_2=10^\nu
$$
one has, outside a finite set,
$$
   \boxed{k\le \left(5+\frac{3}{2\log_{10}2}-\epsilon\right)g}
   \tag{1}
$$
for some absolute $\epsilon>0$. In particular the part
$k\ge 9.983g$ is finite. The bound is ineffective.

We give the proof along an infinite sequence with $k\ge 9g$,
using the [high-depth notation](a1-js-high.md#result).
Take all logarithms in base ten. In this range
$\nu=k-g+s-1\ge 8g$. By the
[short-tail bound](a1-shell-low.md#result) and the
[first radius exclusion](a1-js-torus.md#result) we may assume
$n=n_3>2g$. The [high-depth reductions](a1-js-high.md#depth)
and [sphere image theorem](a1-js-surface.md#result) give
$$
 \begin{gathered}
        i=v_2(b),\quad f=v_5(b),\quad \max(i,f)\ge\nu,\quad
        \alpha=\log 2,\quad\beta=\log 5,\qquad
        \alpha i+\beta f\le r\le 3g,\\
        d_2,d_5>g,\quad a_2\ge 2,\quad a_5\ge 1 .
 \end{gathered}
$$
Here $b=b_1=H-w$ with $H=10^h$, $h=2k+r$.
Since $0<w\le10^r/2$ and $3g/\alpha<h$, the depths
of $b$ at both primes equal the corresponding depths of $w$.
Thus $i\ge\nu$, $f<\nu$ and $\nu\le 3g/\alpha$.
In particular $s\le(1+3/\alpha)g-k+1<2g$ for large $g$,
so $r=3g$. The [dependent case](a1-js-high.md#circle)
is impossible. Hence $b$ and $v=b_3/10^{m_3+\nu}$ are
independent over the decimal torus field $K$.

Keep the notation of [the area argument](a1-js-surface.md#result),
in particular
$$
 \begin{gathered}
   E=10^\nu,\quad G=10^g,\quad Z=10^k,\quad T=10^n,\quad L=10EGZ,
   \qquad P=10b+1,\\
   B=b/(2^i5^f),\qquad v=j/X,\qquad
   J=j/\gcd(B,j),\qquad J\mid P,\\
   a=Ex/b,\quad Y=z/(GT),\quad W=Y/v,\quad
   R^2=a^2+y^2+W^2,\quad U=R-W,\\
   P R+vU=(P-1)Za+y/G,\qquad
   y=\lambda x+c,\qquad \lambda=EZ/H,\qquad
   c=10^s(w/10^r-C_*).
 \end{gathered} \tag{2}
$$
We will prove the two bounds
$$
       2k-4g\le\log J+o(k),\qquad
       \log J\le14g+2s+o(k). \tag{3}
$$
The first uses the radius to sharpen the area estimate.
For the second we modify the area form in two ways, so
that at each good prime of $J$ away from $P/J$ at most
one of the two forms needs a pole. We first prove both forms are nonzero.

<a id="directions"></a>

## 2. Two maps of the surface

Write $p=a/y$, $q=W/y$, $l=R/y$. We claim
$$
       p,\quad F=P^\delta U/y
       \quad\text{are algebraically independent over }K
       \quad(\delta=\pm1). \tag{4}
$$
Use the [same affine model](a1-js-surface.md#image) over
the torus. The field has transcendence degree two over
$K$. The geometric generic fibre has logarithmic Kodaira
dimension at most zero, and $p$ is nonconstant over the
relative algebraic closure $K'$ of $K$ in the full field.

Suppose instead that $p,F$ generate a curve. Let $\mathcal C$
be its smooth projective model over $K'$. Put
$$
      A=1/F,\qquad D=p/F,\qquad B_0=H/(Zp).
$$
Since $l-q=F/P^\delta$ and $(l-q)(l+q)=1+p^2$, (2) gives
$$
 \begin{array}{ll}
 \displaystyle v/P=f_+(P),
   &\displaystyle f_+(S)=-\frac{A^2+D^2}{2}S^2+ZD(S-1)+A/G-\frac12,
     \\[5pt]
 \displaystyle vP=f_-(P),
   &\displaystyle f_-(S)=-\frac12 S^2+ZD(S-1)+A/G-\frac{A^2+D^2}{2}.
 \end{array} \tag{5}
$$
Use the line matching $\delta$. Since
$y(1-b/B_0)=c\ne0$, all coordinates are recovered over
$K'(\mathcal C)(b)$. In particular $b$ is transcendental over
the curve.

### Three finite points

Besides $b=\infty,B_0$, consider the two points
$b=B_j=(S_j-1)/10$ for the roots $S_j$ of $`f_\delta`$.
They are distinct and nonconstant. Indeed, as proved in
[the intercept argument](a1-js-surface.md#image), there is
a divisor dominating the torus where $b=v=0$, $x$ is
a unit, $R,y$ are regular and $a$ has a pole. There
$U/a$ has square $-1$ in the residue field. Thus $p$
has a pole, $A=0$ and $D^2=-1$ in specialization.
Both values of $D$ occur on the geometric curve by
conjugation, since $K'$ is ordered. At these two points
the polynomial in (5) specializes to
$$
                (S-1)\big(\delta(S+1)/2+ZD\big).
$$
The roots are distinct. The only possible constant root
is 1, but
$$
     f_\delta(1)=\tfrac12(G^{-2}-1-(A-G^{-1})^2-D^2)<0
$$
at the real sequence.

Neither $B_j$ equals $B_0$ as a function. To see this,
specialize at 2 and use $i\ge\nu$ and $x,y$ odd. Then
$$
       v_2(B_0)=k+r+i-\nu>i,\qquad
       v_2(1+10B_0-P)=1+i.
$$
Put $t=i-\nu$. We have
$v_2(U)=a_2-d_2$ from $(P+v)U=(Lx+y)/G-PW$ since
$d_2>g$. Also
$a_2=2d_2-2t-1+[t=0]$ by the
[dyadic identity](a1-js-high.md#depth). Thus
$$
        v_2(A)=d_2-a_2,\qquad v_2(D)=d_2-a_2-t\ge -a_2/2 .
$$
Both nonconstant coefficients of $`f_\delta`$ have depth
at least $-a_2-1$. Consequently the difference of the
values at $1+10B_0$ and $P$ has depth strictly above
$-a_2$, whereas $`v_2(f_\delta(P))=-a_2`$ by (5).

It follows that all three finite points are missing
from the affine open above the generic point of the curve.
At $b=B_0$ this follows from $y(1-b/B_0)=c$ and the
nonconstancy of $B_0$. At the other two points $v=0$
would contradict regularity of $bP/v$.

<a id="forms"></a>

## 3. Logarithmic forms for a quadratic pair

Work over the algebraic closure of $K'$. If the polynomial
in (5) is irreducible over the geometric curve, take the
smooth projective quadratic cover $\mathcal D$ of
$\mathcal C$ carrying a root and put $B_*=(S_*-1)/10$
there. In the split case take the two copies of
$\mathcal C$ with their respective functions $B_1,B_2$.

Each such curve with its function $B_*$, and also
$\mathcal C$ with $B_0$, gives forms
$$
             d\log(b-B_*)\wedge\omega \tag{6}
$$
from curve differentials $\omega$ with at most simple poles
supported on the poles of $B_*$. These forms are logarithmic
on a smooth compactification and regular over the affine
open by the [missing-point calculation](a1-js-surface.md#forms).
For clarity, take a resolution over the open with a morphism
to the curve. At a divisor over a point where $\omega$ is
regular, its pullback kills any residue of $d\log(b-B_*)$.
At a pole of $B_*$ use $d\log(1-b/B_*)$ instead, since
$b$ is regular and the argument specializes to 1.

In the quadratic case take the trace, summing over the two
roots. This gives the same regularity downstairs. Indeed,
after resolving on both sides, the order of a pulled-back
top form over a divisor with ramification index $e$ is
$e$ times the original order plus $e-1$, by characteristic
zero. Thus regularity and the logarithmic bound descend.
One can check this at the generic point of each divisor by
normalizing in the extension and then resolving the graph.
The trace is nonzero for $\omega\ne0$. More generally,
the contributions of the three points are independent by
partial fractions in $b$, since their $db$ coefficients
are $1/(b-B_j)$ times the corresponding differentials.
This check works over the splitting field, including for
the two conjugate terms of the trace.

Consequently a function on a curve of genus $g_0$ with
$u_0\ge 1$ distinct poles supplies $g_0+u_0-1$ independent
forms by Riemann–Roch. If we obtain two in total, we have
the desired contradiction to the logarithmic dimension bound.

### Poles of the roots

In the connected quadratic case $B_*$ has at least two
distinct geometric poles. If it had only one, the pole
and its image on $\mathcal C$ would be rational over $K'$
since the quadratic curve and function are defined there.
Put $p_0$ for the value of $p$ at that image, allowing
infinity. The symbol $s$ in the next substitutions denotes
a local variable. For finite $p_0$, substitute $S=Fs$ in (5)
for $\delta=+1$, and $S=s/F$ for $\delta=-1$.
An unbounded root requires $F$ to have a pole in the first
case and a zero in the second. Indeed in the first case
multiplying by $F^2$ gives leading coefficient
$-(1+p^2)/2$, a unit, and in the second one uses the
constant leading coefficient of $f_-$.
After the substitution the limiting equations for $s$ are
respectively
$$
      (1+p_0^2)s^2-2Zp_0s+1=0,\qquad
      s^2-2Zp_0s+1+p_0^2=0 .
$$
Both have two distinct nonzero roots, since
$(Z^2-1)p_0^2\ne1$ by the
[modulo four test](a1-js-surface.md#forms) over $K'$.
If $p$ has a pole, instead put $S=(F/p)s$ or
$S=(p/F)s$, respectively. Now an unbounded root requires
a pole of $F/p$ or $p/F$, respectively, by (5).
The limiting equation is $s^2-2Zs+1=0$ in both cases.
Thus over the algebraically closed constants the two
simple roots lift to distinct places with poles, a
contradiction.

We will also use the calculation at any point with $p=0$.
If one root has a pole then both do, and their leading
terms in $S$ are $\pm\sqrt{-1}$ times $F$ or $1/F$
respectively. At a point rational over $K'$ a pole shared
with $B_0$ therefore cannot cancel in $B_*-B_0$. Indeed
for equal pole orders the ratio has a nonreal leading
value. Here $p,F,B_0$ are defined over the ordered field
$K'$ and one can use a local parameter over that field.

### Extra forms from a collision

Call a point of a root curve usable if $B_*=B_0$ there
with common finite nonzero value, or if
$$
     \operatorname{ord}(B_*-B_0)>
         \min(\operatorname{ord} B_*,\operatorname{ord} B_0)>0 .
$$
The function $B_0$ here is pulled back to the root curve.
At a usable point the ratio
$$
                        (b-B_*)/(b-B_0)
$$
has value 1 at every open divisor above the point.
For a common zero use the [order argument](a1-js-surface.md#forms),
since $c$ is a unit when $b=0$. At a nonzero common
value the only possible specialization of $b$ to that value
would require $c=0$, hence $b=b_c=H-10^r C_*>0$.
Then $p=H/(Zb_c)$ is finite and positive, so $1+p^2$
is nonzero. A root of (5) with $S=10b_c+1$ finite and
nonzero requires $F$ finite and nonzero, as follows on
multiplying by $F^2$ in the zero case and using (5) directly
in the pole case. Thus $v=0$, impossible by $bP/v$.

When the curves have genus zero, choose a differential
$\omega$ with simple poles at a usable point and a pole
of $B_*$, and a differential $\omega_0$ on the same
curve with simple poles at that usable point and a pole
of the pulled-back $B_0$. Choose opposite residues at
the usable point. Then
$$
       d\log(b-B_*)\wedge\omega+
       d\log(b-B_0)\wedge\omega_0 \tag{7}
$$
is regular on the open and logarithmic on the compactification.
This follows from the ratio specialization at the usable
point and the same argument as for (6) elsewhere. Take
the trace when required. The form is independent of the
earlier ones by the new pole of $\omega$ in the coefficient
of $1/(b-B_*)$.

### Counting forms

If the total from (6) is at most one, all curves have
genus zero. Indeed positive genus of $\mathcal C$ gives
at least one contribution from $B_0$ and at least one
from the roots. Positive genus on a connected quadratic
cover gives at least two by the distinct poles just proved.

Suppose $B_0$ has a single pole. This pole is rational over
$K'$, so no shared pole cancels. On a root curve with
no usable point the zero divisor of $B_*-B_0$ would be
bounded by the zero divisor of the pulled-back $B_0$.
Its degree is at least the degree of that divisor, since
no pole cancels. Therefore every pole of $B_*$ must be
shared with $B_0$, and every zero of $B_0$ must also be
a zero of $B_*$. In the connected case this last condition
fails, since at the pole of $p$ in Section 2 one root has
$S\ne1$ while $B_0=0$. Thus we obtain (7) as well as
the form from the two poles of $B_*$.

In the split case, a root without a usable point would
have its only pole at the pole of $B_0$. There its
leading term is nonreal by the calculation at $p=0$.
Conjugation over a real closure of $K'$ must then exchange
the two roots. Neither would have a usable point, which
again contradicts the root with $S\ne1$ above the pole
of $p$. Hence both roots contribute a form of type (7),
independent by the respective root coefficients.

Finally, if $B_0$ has at least two poles, we only need
to consider the split case in which both roots have a
single pole. If one root has no pole shared with $B_0$,
the degree of the zero divisor of $B_*-B_0$ is strictly
larger than that for $B_0$, giving a usable point.
Otherwise both roots have their single pole at the same
point since a pole at $p=0$ occurs for both. This point
is rational over $K'$ by uniqueness, so no pole cancels.
At least one root again has a usable point by the zero
divisor argument above. This finishes the construction
of two forms in all cases and proves (4).

<a id="bounds"></a>

## 4. A shared prime cost for two differentials

Write $\eta_0$ for the torus log volume and use the three
nonzero top forms
$$
 \begin{aligned}
     \Omega &=\eta_0\wedge
       \frac{a\,dy\wedge dW+y\,dW\wedge da+W\,da\wedge dy}{R},\\
     \Omega_\delta
        &=\Omega+\delta\,\eta_0\wedge y^2dp\wedge d\log P
          =\eta_0\wedge y^2dp\wedge d\log(P^\delta U/y).
 \end{aligned} \tag{8}
$$
Indeed $dp\wedge d\log(l-q)=-dp\wedge dq/l$ by the sphere.
Nonvanishing follows from the
[sphere image theorem](a1-js-surface.md#result) and (4).

### The local gains

At infinity the [fourth-order cancellation](a1-js-surface.md#area)
gives a gain of $5k-O(1)$ from $dp$ after wedging with
$\eta_0$. The [radius estimate (JS11)](a1.md#a1-04) gives
$$
     \psi=G W/(10E),\qquad
     \mathcal K-5\psi^2=Gv+O(10^{4g-2k})=O(10^{g-\nu}).
$$
Here $2k-3g>\nu$. Since $y=L(1+O(Z^{-2}))$,
$$
         (ZG^2q)^2=\mathcal K/5+O(10^{g-\nu}).
$$
By differentiating the remainder and writing its differential
logarithmically, $dq$ therefore gains $k+\nu+g-O(1)$.
If the remainder vanishes identically the corresponding
wedged differential is zero. Since $\mathcal K\ge1$, the
size of $ZG^2q$ is bounded away from zero. It follows
that the real gains from (8) are at least
$$
    4k-\nu-g-O(1)\quad\text{for }\Omega,\qquad
    5k-2\nu-2g-O(1)\quad\text{for each }\Omega_\delta .
$$
Here $d\log P$ gains $2k-O(1)$ using $db=-dw$ modulo
torus differentials, and $\nu\ge k-g$. For a sum of two
forms we can use the logarithmic wedge of the larger
nonzero summand in a common trivialization of the top
differentials, at cost $O(1)$.

At 2 and 5 all three forms gain at least
$\nu-\alpha i-\beta f-O(1)$ in total. This is the
[finite-place calculation](a1-js-surface.md#area) for
$\Omega$. For the added term use $`y^2dp=y\,da-a\,dy`$
and the same logarithmic factors, since $y$ is a unit.

### The outside cost

As in [the area proof](a1-js-surface.md#area), on a smooth
model off $b=x=0$ and $v=z=0$, the form $\Omega$ has at
most simple poles on $bv=0$ and is otherwise regular.
The omitted loci cost $o(k)$. This gives an outside cost
at most $\log B+\log J+o(k)$. For $`\Omega_\delta`$ all
poles are still at most simple and supported on $bP=0$.
Indeed at $b=0$ the added term has $`dP=10\,db`$, killing
the derivative of $1/b$ in $da$, and at $P=0$ only the
logarithmic differential of $P$ can have a pole in the
added term.

Consider the locus where $b,Y,P/v$ are units. Here
$vR$ is regular by the sphere and
$$
       (vR/Y)^2=1+v^2(a^2+y^2)/Y^2 .
$$
Every divisor with $v=0$ therefore has a sign
$\sigma=\pm1$ given by the value of $vR/Y$. This sign
is the same on any such divisors meeting in a good
reduction of characteristic different from two. Put
$`M=a\,dy-y\,da`$. In (8) the factor after $\eta_0$ for
$`\Omega_\delta`$ can be written as
$$
       \frac{W}{R}\big(da\wedge dy+M\wedge d\log W\big)
          -\delta M\wedge d\log P .
$$
Since $d\log W=d\log Y-d\log v$ and $P/v$ is a unit,
the pole cancels when $\delta=-\sigma$.

Take a good prime outside $S$ dividing $J$ and not
$P/J$. Then $b$ and $Y$ are units there by $J\mid P$
and reducedness of $z/b_3$, and $P/v$ is also a unit.
Thus the pole count summed over the two signs costs at
most one copy of this prime. This conclusion uses the
same affine open in reduction. In particular after
spreading out the model, the two possible signs are
separated there by the regular function $vR/Y$. One
can take the graph of the regular function $bP/v$ in
the affine model to make the unit condition explicit.
All other primes of $P$ may be counted twice.
The [truncated differential test](window-torus.md#volume)
therefore has average outside cost at most
$$
        \log B+\log(P/J)+\tfrac12\log J+o(k)
          =\log B+h-\tfrac12\log J+o(k).
$$
As usual the exceptional primes from spreading out have
total log weight $o(k)$, and the local assertions hold on
further resolutions.

### Conclusion

Apply the differential test first to $\Omega$, then to
both $`\Omega_\delta`$ and average. Using
$\log B=h-\alpha i-\beta f+O(1)$ gives
$$
 \begin{aligned}
       4k-g &\le h+\log J+o(k),\\
       5k-\nu-2g &\le 2h-\tfrac12\log J+o(k).
 \end{aligned}
$$
These are (3) since $h=2k+3g$ and $\nu=k-g+s-1$.
Consequently $k\le9g+s+o(k)$, or $2k\le10g+\nu+o(k)$.
Finally the [part of $w$ prime to ten](a1-js-high.md#independent)
has logarithm at least $\epsilon_0 k$ with $\epsilon_0>0$.
Since $i=v_2(w)\ge\nu$ here, $\alpha\nu\le3g-\epsilon_0 k$.
This proves (1).
