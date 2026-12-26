# A factorization forced by a single plane of the second lift

Use the [common lift](a2-ray24-digit-biquaternion.md), put
$D=1581$ and choose a rational projective plane
$\operatorname{Tr}_{L'/\mathbb Q}(l v)=0$ with
$0\ne l\in\mathbb Z[i,T]$. We keep only this one plane.
There is no assumption on the direction of $u$. Define
$$
   \alpha+\beta T=\frac{l l^{\tau\iota}}{\nu},\qquad
   A(z)=31\alpha-4D\beta z,\qquad B(z)=31\beta-4\alpha z .
$$

**Proposition.** Both $\alpha$ and $\beta$ are nonzero for
every such plane and every template. In particular
$z_0=31\beta/(4\alpha)$ is a nonzero rational number and
$S(z_0)=816z_0^2-31>0$. There is a positive integer $d$
depending only on the template such that a point in the
plane gives integers $H,J,P$ satisfying
$$
      HJ=d^2 B(z)/2,\qquad H^2+D(J^2+P^2)=d^2 A(z).            \tag{1}
$$
For fixed plane and sufficiently large $E$,
$|H|,|J|\asymp_l\sqrt z$. Thus a specified shift of a decimal
power must have a divisor in a specified central interval.
Once an ordered signed factor pair is chosen, the second equation
is a single integer square test. At most two lifts arise from
the pair before imposing any of the original arithmetic conditions.

**Proof.** Write $\eta=l l^\tau\in\mathbb Q(i)^\times$. Then
$$
       \alpha^2-D\beta^2=-\frac{|\eta|^2}{31|\mu|^2}<0.
$$
The sign follows from (1) of the common lift. This implies
$\beta\ne0$. If $\alpha=0$, then $31D\beta^2=|\eta/\mu|^2$.
The left side has odd order at 3, while the norm from the
Gaussian field has even order there. Thus $\alpha\ne0$, and
$$
                S(z_0)=31(D\beta^2-\alpha^2)/\alpha^2
                              =|\eta/(\alpha\mu)|^2 .
$$
The plane gives
$$
                    d l v=iH+T(P+iJ)
$$
using a common denominator from (4) of the common lift.
Multiply by the complex conjugate to obtain (1) from
$\nu v v^{\tau\iota}=31-4Tz$. Conversely (1) reconstructs
this norm and the plane. The second equation gives the upper
bounds and the first gives the lower bounds since $\alpha\ne0$.
All starting exponents and interval constants here are effective.

## The two projections at the same rational argument

Define the Gaussian and imaginary quadratic projections
$$
     C=\frac{\eta}{\mu}\sigma_G,\qquad
     F=l l^\iota Z_0,\qquad Z_0=v v^\iota .
$$
Use the bases $1,i$ and $1,iT$ for their real and imaginary
coefficients, so $C=C_1+i C_2$ and $F=F_1+iT F_2$.
The common lift gives $C=(lv)(lv)^\tau$ and
$F=(lv)(lv)^\iota$. Consequently
$$
 \begin{aligned}
  d^2(C+A(z)) &= 2D J(J-iP),\\
  d^2(F+A(z)) &= 2H(H-iT P),\\
  C_2 F_2+B(z)(C_1+F_1)&=0 .
 \end{aligned}                                                \tag{2}
$$
The last equation uses $d^2(C_1+F_1)=-2D P^2$.
The two norms satisfy
$$
       |C|^2=|F|^2=A(z)^2-D B(z)^2=|\eta/\mu|^2 S(z).
$$
In particular at $z_0$ both conics have the rational point
$-A(z_0)$. With $d_1$ a computable positive integer depending
only on the plane and template,
$$
 \begin{aligned}
     d_1(z-z_0)&\in HJ\mathbb Z,\\
     d_1(C+A(z_0))&\in J\mathbb Z[i],\\
     d_1(F+A(z_0))&\in H\mathbb Z[iT].
 \end{aligned}                                                \tag{3}
$$
Indeed $z-z_0=-HJ/(2d^2\alpha)$ by (1), and (2) gives the
other two assertions by clearing fixed denominators. Further,
$\gcd(HJ,S(z))$ is bounded for fixed plane. Clear denominators
in $S(z)-S(z_0)=816(z+z_0)(z-z_0)$ and use $S(z_0)\ne0$.
The same argument with $z_0\ne0$ bounds $\gcd(HJ,z)$.

## Common factors of the two divisors

Put $M=\gcd(H,J)>0$ for large $E$. The rational direction
of $(H,J)$ cuts out a line inside the fixed plane of $v$.
In the displayed coordinates $iH+T(P+iJ)$ this line is
spanned by the $P$-axis and the primitive vector
$(H/M,J/M)$ in the other two coordinates. Its Plücker
height after the fixed coordinate changes is
$O_l(\sqrt z/M)$. The [moving line theorem](a2-ray24-digit-biquaternion-lines.md)
therefore gives
$$
             M\ll_l \frac{\sqrt z\log^2(2E)}{E}.
$$
Indeed $E\ll_l Y\log^2(2Y)$ for $Y=\sqrt z/M$ up to a fixed
multiplier. Split into $Y\ge E$ and $Y<E$ to invert the bound.
If the first lift also lies on a fixed rational plane, the
[joint direction estimate](a2-ray24-digit-biquaternion-directions.md#one-plane-excludes-small-curves-in-the-other-algebra)
improves this to $M\ll_l z^{1/2-\delta}$ for an effective
$\delta>0$, with the constant then depending on both planes.

The factorization and the two simultaneous divisibilities are
necessary conditions. A general central factor pair passing
the square test has not been excluded.
