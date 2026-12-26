# The common lift to two quaternion algebras

In [A2-G25](a2-ray24.md#a2-g25) the field element $v_6$ gives
a quaternion of reduced norm $31/m$ by a rational change of
coordinates. We write $v=v_6$ and use the Gaussian orientation
with $+iX$, also for the $E=3$ example outside the real window.

The [joint direction bounds](a2-ray24-digit-biquaternion-directions.md)
and [bilinear congruence](a2-ray24-digit-biquaternion-graphs.md)
use both lifts. The [plane factorization](a2-ray24-digit-biquaternion-factors.md),
[moving line estimates](a2-ray24-digit-biquaternion-lines.md)
and [bounds for products of powers](a2-ray24-digit-biquaternion-units.md)
only require the second lift.

## The field element

Use the [480 templates](a2-ray24-digit-quaternion-templates.md),
including their orientations of the deep primes. Thus
$s^2=-31$, $r^2=51$, $K=\mathbb Q(s)$, $F=\mathbb Q(r)$,
$L=KF$, and $H=L(i)$. Let $\sigma,\tau,\iota$ negate $s,r,i$
respectively. Put $*=\sigma\tau$, $b_0=s/i$, $T=sr/i$ and
$L'=H^*=\mathbb Q(i,T)$. In particular $T^2=1581$ and
$\tau\iota$ is complex conjugation on $L'$.

For $E=3n+j$, $0\le j\le2$, put
$$
 q=10^j,\quad \Theta=(\pi_2\pi_5)^n,\quad
 \gamma_0=\begin{cases}\pi_2^{-1}&j=0,1,\\ \pi_5&j=2.\end{cases}
$$
Then $\gamma=\gamma_0\Theta^2$ and $z=q\Theta\bar\Theta$,
where $\bar\Theta=\Theta^\sigma$. Write
$$
 \begin{gathered}
 A=2639/4,\quad c_0=744/5,\quad h_0=25/2,\quad
 H_\pm=h_0\pm4r,\quad \ell_\pm=31\pm4Tz,\\
 L_\pm=Ak+c_0 H_\pm z,\quad \delta=X-sk,\qquad
 V=c_0 z^2-h_0 z k+iX=\sigma_G g^2,\quad g\bar g=k .
 \end{gathered}
$$
In particular $H_+H_-=-A$ and $\ell_+\ell_-=-31S$ where
$S=816 z^2-31$. The lift $u$ has
$u u^\sigma=f L_+$ and $u u^\tau=t\delta/\gamma$.
Define **template constants**
$$
 \begin{aligned}
 a&=\gamma_0/t=\alpha+\beta s,&
 b&=-q H_+/(A f^\tau)=\lambda+\epsilon r,\\
 e&=i a+b,& \mu&=\lambda+i\alpha,\\
 m&=-31\beta,& \nu&=m+\epsilon T .
 \end{aligned}                                                \tag{1}
$$
The norm compatibility is $b b^\tau=-a a^\sigma$. Directly
$m^2-1581\epsilon^2=-31|\mu|^2$. The
[checker](../checks/ray24/digit_agent_biquaternion.py) verifies
$e\mu m\ne0$ for every row, including those removed by the
dyadic test. In particular $m$ here is unrelated to the coefficient
of $1$ in $f^{-1}$.

Put
$$
 D=\frac{i\gamma}{t}u-\frac{H_+z}{A f^\tau}u^*,\qquad
 v=\frac{D}{e\Theta g}.
$$
Then $v\in L'$ and
$$
 \boxed{\qquad
           \mu v v^\tau=\sigma_G,\qquad
           \nu v v^{\tau\iota}=\ell_- .\qquad}               \tag{2}
$$

**Proof.** Put $w=\Theta u$. Then
$e g v=i a w+b w^*$. The norm compatibility gives
$i a e^*=b^\tau e$ and $b e^*=i a^\sigma e$,
so $v^*=v$. The elementary products needed for the two norms are
$$
 e e^\tau=2 i a\mu,\quad s e e^{\tau\iota}=2 a\nu,\qquad
 D u^\tau=V+\ell_- k/b_0 .                                  \tag{3}
$$
For the last identity the second term of $D u^\tau$ is
$-H_+ z L_-/A=c_0 z^2-H_+ z k$. Applying $\tau$ and
$\tau\iota$ to the last expression in (3) gives respectively
$V+\ell_+ k/b_0$ and $\bar V-\ell_- k/b_0$. The products with
the original expression are $2V i\delta$ and
$-2\ell_- k i\delta/b_0$ by $V\bar V=S k^2$.
Divide by $u u^\tau$ and then by the appropriate factors from
$e\Theta g$. This proves (2).

## Denominators and the quaternion coordinates

The field element $v$ has a bounded denominator even at the
unknown primes of $k$. Indeed
$$
      gv=\frac{i a}{e}w+\frac b e w^*,\qquad
      \delta v=\frac{\gamma_0}{et}w
                      \left(\sigma_G g+\frac{\ell_-}{b_0}\bar g\right).
                                                                  \tag{4}
$$
Both right sides are integral after clearing fixed denominators.
The ideals $(g)$ and $(\delta)$ in $H$ are coprime because $g$
divides $k$ and $(X,k)=1$. This proves the assertion by taking
valuations at each prime. Write $v=P+TQ$ with $P,Q\in\mathbb Q(i)$.
If $d v$ is integral then $6324d P$ and $6324d Q$ are Gaussian
integers by the four traces with $1,i,T,iT$. Also $P,Q=O(\sqrt z)$
by the two embeddings in the second equation of (2).

In $B_6=\mathbb Q(i)\oplus\mathbb Q(i)J$, with $J^2=51$ and
$Ji=-iJ$, use the **quaternion**
$$
       \boxed{\quad
       b_6=\left(P+\frac{1581\epsilon}{m}Q\right)
                        +\frac{31\mu}{m}QJ .\quad}           \tag{5}
$$
The scalar part of $\nu v v^{\tau\iota}$ gives
$$
 m(|P|^2+1581|Q|^2)+3162\epsilon\operatorname{Re}(P\bar Q)=31.
$$
Completing the square with (1) proves
$\operatorname{Nrd}(b_6)=31/m$. The algebra is ramified at 3
since 3 is inert in the Gaussian field and divides 51 exactly
once. At all other odd primes it splits, including 17 where
$-1$ is a square. It splits at infinity, so reciprocity gives
the remaining ramification at 2. Formula (5) is an invertible
rational linear map with a fixed denominator for every template.

The coefficient of $T$ gives a second, positive definite, form
$$
      Z(P,Q)=-\frac{\epsilon(|P|^2+1581|Q|^2)
                  +2m\operatorname{Re}(P\bar Q)}4=z .       \tag{6}
$$
Here $\epsilon<0$ because $f,f^\tau>0$, $H_+>0>H_-$.
Its determinant on each of the two real coordinate pairs is
$(1581\epsilon^2-m^2)/16>0$.

## The sign at the exterior point

For the stored second primitive orbit $(a_0,b_0)$, the positive
$X$ in [A2-G25](a2-ray24.md#a2-g25) is the negative imaginary
part of $(7712+27505i)(a_0+i b_0)^2$. Thus the convention
$V=c_0z^2-h_0zk+iX$ uses
$$
              \sigma_G=7712-27505i,\qquad g=a_0-i b_0 .
$$
The [exact reconstruction](../checks/ray24/digit_agent_biquaternion_witness.py)
uses $\pi_2=(1-s)/2$, $\pi_5=1+2s$, and the correction ideal
$P_5^{56}P_2$. It verifies the principal generator by ideal
equality, matches the template by a real unit and checks (2),
(3), (5), (6) and the mixed identity below. Both Gaussian
coordinates $P,Q$ in this example have denominator
$11898723040229744386226297480860699173081634385$.
The example is outside the upper real window.

## An identity joining the two imaginary quadratic projections

Put $D'=\mathbb Q(sr)$ and
$$
 U=u u^*,\qquad Z_0=v v^\iota,\qquad
 \chi=\frac{2 A a f s}{H_-(b^2+a^2)} .
$$
All three belong to $D'$ and
$$
 \boxed{\quad
 Z_0\overline U=\chi\left(c_0 z-h_0 k+\frac{4sr}{31}X\right).
 \quad}                                                       \tag{7}
$$
Here the bar on $D'$ negates $sr$. To verify this, multiply
the first identity of (4) by its $\iota$ transform, then multiply
by $e e^\iota\overline U$. The two terms on the right become
$$
   a f\left(\delta L_++\frac{H_+^2}{A}\bar\delta L_-\right).
$$
Use $H_+^2/A=-H_+/H_-$, and cancel $k$ to obtain (7).
The invariance of $\chi$ under $*$ follows also from (1).
The norm of the last parenthesis is
$S(Ak^2+3720zk-c_0^2 z^2)/31$. Thus the lifts encode a product
in the same fixed imaginary quadratic field, with a real part
of size $O(z)$ and an imaginary part of order $z^2$ after
division by $\chi$.

## Rational lift formulas and cyclic orbits

Here are precise versions of the two effective assertions in
[A2-G25](a2-ray24.md#a2-g25).

* A prescribed rational function formula for the four rational
  coordinates of $u$ in $\Theta,\bar\Theta$, with fixed algebraic
  coefficients, works only up to an effectively bounded exponent.
  This also covers an arbitrary fixed arithmetic progression.
* The same holds for a prescribed rational projective line in
  the four coordinates of $v$ or $b_6$. In particular it holds
  for any fixed cyclic orbit $b_*\varepsilon_*^j$ in the algebra,
  since the quadratic equation of $\varepsilon_*$ puts that orbit
  in a rational vector space of dimension at most two.

For the first assertion treat $\Theta=x+s y$, $\bar\Theta=x-s y$
as formal variables with real $x,y$. The first norm recovers
$k$ and the second recovers $X$, using $z=q(x^2+31y^2)$.
Reality of the coordinates and both lift identities give polynomial
equations in $x,y$ after clearing denominators. They cannot all
hold identically. Otherwise on a nonempty real open set arbitrarily
close to the origin the resulting real values would satisfy
$$
            X^2+(c_0 z^2-h_0 z k)^2=(816z^2-31)k^2 ,
$$
which is impossible there even when $k=0$. Use a nonzero polynomial
among these equations, change variables to $\Theta,\bar\Theta$,
and take a coefficient field norm down to $K$. Remove the highest
common power of $\bar\Theta$. The resulting polynomial at
$\bar\Theta=0$ is nonzero, and its value at $\Theta=\pi^n$
has 5-adic order at least $3n$ at the unit place after clearing
denominators. Multiply by the transform under
$\Theta\mapsto-\Theta$ and apply the
[power estimate](a2-ray24-compact-direction.md#the-direction-at-the-unit-place)
to the resulting polynomial in $\pi^{2n}$.

For the second assertion use the fixed denominator in (4) and
a basis for the intersection of the line with the corresponding
lattice. On this binary lattice the reduced norm condition is
$A_1 x^2+B_1 xy+C_1 y^2=N$ with fixed integer coefficients
and $A_1N\ne0$. The form is anisotropic since $B_6$ is a
division algebra. A definite form gives a finite search.
Otherwise $\Delta=B_1^2-4A_1 C_1$ is positive nonsquare and
$$
  (2A_1 x+B_1 y)^2-\Delta y^2=4A_1 N .
$$
Consequently $2A_1 x+B_1 y+\sqrt\Delta\,y=\theta\varepsilon^j$
for a finite effective set of $\theta$ and a norm-one integral
unit $\varepsilon>1$ in the real quadratic field. To get a finite
set multiply by powers of the unit to place the first absolute
value in $[1,\varepsilon)$, which bounds both embeddings.
By (6) we then have
$$
                      z=A_2\varepsilon^{2j}+B_2+
                                   C_2\varepsilon^{-2j}
$$
with $A_2,C_2>0$ by positive definiteness. Thus
$E\log10=2|j|\log\varepsilon+O(1)$ for large $|j|$.
At a fixed place above 5 the displayed quadratic, multiplied by
$\varepsilon^{2j}$, forces $\varepsilon^{2j}$ to be within
valuation at least $E/2-O(1)$ of one of two fixed algebraic roots.
A root this close is a local unit. For multiplicatively independent
units the [two-logarithm bound](a2-ray24-angular-effective.md#a-regulator-bound-with-a-reduced-pair-of-logarithms)
gives $O(\log^2(2+|j|))$ with effective constants since all fields
and heights are fixed. In the dependent case raise the root to
a fixed nonzero power making it an integral power of $\varepsilon$.
The elementary binomial valuation bound then gives
$O(\log(2+|j|))$, apart from the single equality of exponents.
Dependence here can also be checked directly by testing if the root
is a unit and some power lies in the quadratic field. For the latter
test take the ratios to its conjugates over that field and check
whether they are roots of unity. These estimates bound $j$ and $E$.
