# A curve equation and one congruence on the rotated Gram matrix

Let $z=10^E$, $E=3n+t\ge3$, $q=10^t$ with $0\le t\le2$.
Use the [rotated Gram notation](a2-ray24-gram-congruences.md),
including $s^2=-31$, $K=\mathbb Q(s)$, $W=\pi^{4n}$, the place
above 5 where $\pi$ is a unit, and $r=3$ for the cube signs,
$r=1$ otherwise. Let $\mathcal G=6400(D,M,F)$.

**Theorem.** Suppose a solution satisfies an additional equation
$$
 A(k,z)+X B(k,z)=0,\qquad A,B\in\mathbb Z[U,Z],
 \qquad H=\|A\|_1+\|B\|_1>0.                                  \tag{1}
$$
Cancel the highest common power of $Z$ and set
$$
 f(U)=A(U,0)+sU B(U,0).
$$
Remove all initial powers of $U$ from $f$, and put
$d=\max(1,\deg f)$. There is no bound on the original degree in $Z$.
Suppose **one** nonzero integer row $(a,b,c)$ of coefficient sum $J$
satisfies
$$
                  (a,b,c)\cdot\mathcal G\equiv0\pmod{5^{E-j}},
                    \qquad 0\le j\le E .
$$
Then with $m=2d$,
$$
 \boxed{\begin{aligned}
 rE&<154000 m^4(1+\log m)^2 (\,m+j+\log H_*\,),\\
 H_*&=(d+2)!\,(6H)^2(10^{24}J)^d .
 \end{aligned}}                                                \tag{2}
$$
All logarithms are natural. No splitting, simple-root or discriminant
condition is needed. The hypothesis on the row includes every equality
$(a,b,c)\cdot\mathcal G=e z$ with $e$ integral.

For the [eleven-coefficient quartic](a2-ray24.md#quartic-sieve),
$f$ before cancellation is
$$
   a_4 U^4+(a_2+s b_1)U^2+a_0,
$$
using the coefficients of $k^4,k^2,Xk,1$ respectively. In particular
the theorem also treats irreducible fibres at both ends. For fixed $d$,
(2) gives an effective power lower bound on $H^2J^d$ when $j$ is small.
It does not force either of the two additional conditions on a general
solution.

## A polynomial at a power

Here is the estimate used for the elimination. Let $P\in\mathcal O_K[T]$
be nonzero, of degree at most $m\ge1$ and coefficient sum at most $H_0$
in a complex embedding. Then
$$
 v_5(P(W))\ge E-j
 \quad\Longrightarrow\quad
 rE<154000m^4(1+\log m)^2\mathcal B,
 \quad \mathcal B=m+j+\log H_0 .                              \tag{3}
$$
The same conclusion holds for a nonzero polynomial
$P(Z,T)\in\mathcal O_K[Z,T]$ of $T$-degree at most $m$ and coefficient
sum at most $H_0$ if $P(z,W)=0$. Cancel the largest power of $Z$,
then apply (3) to $P(0,T)$ with $j=0$.

**Proof.** Assume the reverse bound on $x=rE/\mathcal B$.
The leading coefficient has valuation at most $2\log H_0/\log 5$
by the imaginary quadratic norm. Thus $P$ must have a root $\beta$
with
$$
             v_5(W-\beta)>(E-2\mathcal B)/m .                 \tag{4}
$$
In particular $\beta$ is a unit. Put $a=[K(\beta):K]\le m$.
Its absolute logarithmic height satisfies
$h(\beta)\le(\log H_0)/a$. Indeed the product of the two conjugate
polynomials is integral of Mahler measure at most $H_0^2$.
The minimal integral polynomial of $\beta$ over $\mathbb Q$ either
has degree $2a$, or has degree $a$ and divides both polynomials over
$K$. In the latter case its square divides the product over
$\mathbb Q$. Gauss's lemma gives the height bound in both cases.

The local residue degree in the logarithmic estimate is **one**
regardless of $a$. In fact if $\beta\notin\mathbb Q_5$, a distinct
local conjugate $\beta'$ is equally close to $W\in\mathbb Q_5$.
It is also a conjugate over $K$ at the chosen embedding. The product
formula gives
$$
 v_5(\beta-\beta')\le
     (2m)^2(2h(\beta)+\log 2)/\log 5<6m^2\mathcal B.
$$
This contradicts (4), since $r\le3$. This argument uses distinct
conjugates of a root, even if $P$ has repeated factors.

Put $\xi=\pi$ if $r=1$ and take the
[cube root](a2-ray24-gram-congruences.md#heights-and-precision)
if $r=3$. Thus $W=\xi^N$, $N=4nr\le4rE/3$,
$h(\xi)=3\log(10)/(2r)$, and $W\ne\beta$ by height.
In the dependent case let $\rho=N_{K(\beta)/K}(\beta)$.
All conjugates over $K$ differ from $\beta$ by roots of unity,
so $\beta^a/\rho$ is a root of unity in $\mathbb Q_5$ and
$\beta^{4a}=\rho^4$. Here the fourth power kills the residue
and $1+5\mathbb Z_5$ is torsion free by the binomial formula.
As for the [linear case](a2-ray24-gram-congruences.md#two-logarithms),
$\rho^3=\pm\xi^b$ with $b\in\mathbb Z$, and $|b|<3\mathcal B$
by $h(\rho)\le a h(\beta)$. Thus $0<3aN-b<13mE$, and
$$
 v_5(W-\beta)\le v_5(\xi^{4(3aN-b)}-1)<18+\log_5(13mE).
$$
This contradicts (4). For example $E>50000m^4\mathcal B$,
$m\le E^{1/4}$ and $18+\log_5(13E^{5/4})<E^{3/4}/2$ for $E\ge50000$.

Otherwise apply [Bugeaud–Laurent, as stated in Bugeaud, Proposition 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa80/aa8032.pdf#page=4)
to $\xi^N-\beta$. Use degree parameter $2a$ and logarithmic height
parameters $3.454/r,\mathcal B/a$, both above $\log(5)/(2a)$.
The auxiliary quantity $b'=N/(2\mathcal B)+r/(2a\cdot3.454)$
is below $0.667x$. Using $1920\cdot3.454/(\log5)^4<990$ gives
$$
 x-2r<990m a^3\max\{\log(0.667x)+0.877,5\log5,5\}^2 .
$$
At $x_0=154000m^4(1+\log m)^2$ the maximum is at most
$12.42+6\log m$. Thus the right side is below $x_0-6$ by
$990\cdot12.42^2<154000-6$. Its ratio to $x$ decreases thereafter.
This proves (3).


## Eliminating the trace

Use the integral entries $g=(g_1,g_2,g_3)=\mathcal G$. Set
$$
 \begin{aligned}
 h&=g_1+31g_3,& \delta_\pm&=g_1-31g_3\pm2s g_2,\\
 L&=1600\cdot2639 q^2,& B_0&=-6400\cdot124,&
 \mathcal C&=124(6400\cdot744 q^2/5)^2 .
 \end{aligned}
$$
From the [unit-place identity](a2-ray24-gram-congruences.md#a-power-seen-at-the-unit-place)
and the determinant,
$$
 h\equiv L k,\qquad W \delta_+\equiv B_0 k,\qquad
 \delta_+\delta_-=h^2-\mathcal C                            \tag{5}
$$
with congruences modulo $5^E$. The opposite sign is determined by
the last equality. Use the four polynomials
$$
 \begin{aligned}
 J_0&=124 B_0 U T,&
 P&=2 L B_0 U^2T,& Q&=B_0^2 U^2,& S&=(L^2 U^2-\mathcal C)T^2,\\
 J_1&=31(P+Q+S),& J_2&=-s(Q-S),&J_3&=P-Q-S.
 \end{aligned}
$$
Then at $(U,T)=(k,W)$ we have
$$
                 J_i\equiv J_0 g_i\pmod{5^E}\quad(1\le i\le3).
$$
Indeed $Q\equiv B_0 k W\delta_+$ and $S\equiv B_0 k W\delta_-$.
This uses no division by a local nonunit. All four coefficient sums
are below $10^{24}$ since $q\le100$.

The polynomial $f$ in the theorem is nonzero by the independence
of $1,s$ over $\mathbb Q$. We have $f(k)\equiv0\pmod{5^E}$ since
$X\equiv sk\pmod{5^E}$ and $k$ is a unit. More generally, the proof
only requires a polynomial $f\in\mathcal O_K[U]$ of degree at most $d$
with $f(0)\ne0$, coefficient sum at most $6H$ and
$v_5(f(k))\ge E-j$. A constant $f$ already gives (2) by the norm.

Let $G=aJ_1+bJ_2+cJ_3$. Unless $b=0$ and $c=31a$, the coefficient
of $T^0$ is
$$
                B_0^2 U^2 (31a-s b-c)\ne0 .
$$
It is nonzero at every root of $f$. Hence $P_*(T)=\operatorname{Res}_U(f,G)$
is nonzero, even with multiple roots in $f$. In the exception the
row evaluates to $a h$ and $v_5(h)=2+2t$, so
$E\le j+6+\log_5 J$ and (2) follows directly.
In the other cases the Sylvester determinant bounds the degree of
$P_*$ by $2d$ and its coefficient sum by $H_*$. The resultant
belongs to the ideal of its two arguments, so
$v_5(P_*(W))\ge E-j$. Apply (3).

In particular a [trace congruence](a2-ray24-root-projection.md)
$p k\equiv q' s\pmod{5^{E-j}}$ with $p q'\ne0$ can replace (1),
using $d=1$ and $H=|p|+|q'|$. Here the estimate for the *pair*
of congruences is unconditional.

### Higher degree in the Gram entries

Take any $P(g_1,g_2,g_3)$ of degree $l\ge1$, integral coefficients
of sum $J$, with $v_5(P(g))\ge E-j$. In the proof replace $G$ by
$$
           J_0^l P(J_1/J_0,J_2/J_0,J_3/J_0).
$$
It has degree at most $2l$ in each variable and coefficient sum
at most $10^{24l}J$. If no root of $f$ makes this polynomial
identically zero in $T$, the conclusion is (2) with
$$
 m=2ld,\qquad H_*=(d+2l)!\,(6H)^{2l}(10^{24l}J)^d.
$$
The condition can be checked by taking the gcd of $f$ with all
coefficients in $T$. It is necessary to allow an exception. For
example a polynomial in the trace alone could simply repeat $f$.


## Exact equations before specialization at zero

In the exact case even the last gcd obstruction can often be
removed. Let $P(g_1,g_2,g_3,Z)$ have integer coefficients and vanish
at $(g,z)$, together with (1). Substitute
$$
 g_1=(2h+\delta_++\delta_-)/4,\qquad
 g_2=(\delta_+-\delta_-)/(4s),\qquad
 g_3=(2h-\delta_+-\delta_-)/124 .
$$
Reduce mixed products by $\delta_+\delta_-=h^2-\mathcal C$.
After clearing denominators this gives a sum
$$
             P_0(h,Z)+\sum_{i=1}^l\big(
                 P_i(h,Z)\delta_+^i+P_{-i}(h,Z)\delta_-^i\big).
                                                               \tag{6}
$$
Assume the coefficients have gcd one in $K(Z)[h]$. Thus a shared
factor at $Z=0$ is harmless. At fixed input degrees one has the
unconditional bound
$$
                E\ll_{\deg A,\deg B,\deg P}
                          1+\log H+\log\|P\|_1 .             \tag{7}
$$
The following construction gives a computable bound for each input
by (3). For the zero polynomial among $A,B$ take degree zero.

Write $F(U,Z)=(2639Z^2/4-31)U^2+3720Z^3 U-(744/5)^2 Z^4$.
Take $H_1=100(A^2-F B^2)$, which is nonzero since $F$ has
distinct roots over $\overline{K(Z)}$. In the remainder of the
construction write
$$
            h=LU+6400\cdot3720 q^2 Z .
$$
Remove from $H_1$ every irreducible factor over $\mathbb Q$ shared
with $h^2-\mathcal C$, retaining a primitive integral quotient $H_2$.
No removed factor vanishes at $(k,z)$ since $h>\sqrt{\mathcal C}$ there.
If $H_2$ is independent of $U$, apply the two-variable version of
(3) to $H_2$ directly with $m=1$.

Otherwise put
$$
 \begin{aligned}
 L_\pm&=Z^2h/q^2-62\cdot6400 U\pm12800sX,\\
 \delta_+&=L_+/T,\qquad \delta_-=q^4 T L_-/Z^4 .
 \end{aligned}
$$
These formulas are exact at $U=k,Z=z,T=W$ by the rotation.
They give $L_+L_-=Z^4(h^2-\mathcal C)/q^4$ on $X^2=F$.
Insert them in (6), multiply by $Z^{4l}T^l$, and take the product
of the two expressions with opposite signs of $X$. Replace $X^2$
by $F$ and clear fixed denominators, giving $G_2(U,Z,T)$.
Then
$$
                  R(Z,T)=\operatorname{Res}_U(H_2,G_2)\ne0 .
$$
Indeed at a root of $H_2$ over $\overline{K(Z)}$, both $L_\pm$
are nonzero for either sign of $X$. Some coefficient $P_i$ is nonzero
by the gcd assumption. Its power of $T$ is unique in (6) with the
indicated substitutions. Thus neither factor vanishes identically.

Now $R(z,W)=0$ and (3) applies with $m=\max(1,\deg_T R)$ and
$H_0=\|R\|_1$. To see the uniform dependence in (7), the reductions,
substitutions and determinant have bounded degrees and use boundedly
many sums and products at fixed input degrees. The primitive factor
$H_2$ has coefficient sum at most
$2^{\deg_U H_1+\deg_Z H_1}\|H_1\|_1$ by the
[Mahler measure estimate](a2-ray24-fibres.md#consequences-for-the-quartic-relation).
Hence $m$ is bounded and $\log H_0=O(1+\log H+\log\|P\|_1)$
with effective constants as claimed. This gives a test on two
relations of arbitrary degrees. The determinant equation itself
reduces to zero in (6) and cannot supply the second input.

The [checker](../checks/ray24/gram_elimination.py) verifies the
substitutions, norm and coefficient estimates, and examples of the
two resultant tests, including a repeated root and a common factor
which appears only on specialization.
