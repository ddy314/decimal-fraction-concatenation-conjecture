# Projection rigidity without a plane hypothesis

Use the [common quaternion lift](a2-ray24-digit-biquaternion.md).
The two commutative fields of the lifts have a common imaginary
quadratic subfield
$$
      D=\mathbb Q(sr)=\mathbb Q(iT),\qquad
      L=\mathbb Q(s,r),\quad L'=\mathbb Q(i,T).
$$
For any nonzero $h\in L$, $l\in L'$ put
$$
     P_h=\operatorname{Tr}_{L/D}(hu),\qquad
     Q_l=\operatorname{Tr}_{L'/D}(lv).
$$
These are all the nonzero $D$-linear projections as maps. The
values may vanish. A bar on $D$ denotes its nonidentity automorphism.
Consider the single rational bilinear condition
$$
          P_h\overline{Q_l}-\overline{P_h}Q_l=0.               \tag{1}
$$
When both projections are nonzero it says their ratio is rational.
Two rational trace planes as in the [two-plane calculation](a2-ray24-digit-biquaternion-graphs.md)
imply (1), since both projections then have zero real part.

## Theorem

Take $h,l$ integral in the power bases, with coefficients bounded
by $B\ge2$. Two pairs are equivalent if
$$
       (h',l')=(d h,e l),\qquad d,e\in D^\times,\quad d/e\in\mathbb Q .
$$
Write $j\ge0$. At any solution, if two inequivalent pairs satisfy
(1) to precision $5^{E-j}$, then
$$
                  \boxed{ E\ll 1+j+\log B. }                   \tag{2}
$$
Here and below the constants are effective, uniform over the
480 templates, and the precision is at any one extension of the
place where $\pi$ is a unit. Exact equalities are included with
$j=0$. In particular, up to the stated equivalence at most one
small pair of projections can coincide. Neither lift is required
to lie in a prescribed plane.

Even one such congruence gives a power lower bound on the height
of every bounded-degree polynomial taking a highly divisible
value at $G=g/\bar g$ or at $\sigma_G$. More precisely, for
$x$ either of these and nonzero $P\in\mathcal O_H[t]$ of degree
at most $d_0$ and coefficient sum at most $B_0\ge1$ in every
embedding, we have
$$
             v_5(P(x))\ge E-j
      \quad\Longrightarrow\quad E\ll_{d_0}1+j+\log(B B_0).     \tag{3}
$$
Thus the [fourth-precision lattice](a2-ray24-fourth-root.md#gaussian-image)
at a solution satisfies, for every nonzero vector of length $V_4$,
$$
            E\ll 1+j+\log B+\log(2+V_4/z^2).                   \tag{4}
$$
This extends the angular conclusion for two planes to one
projection congruence.

For an exact coincidence the [finite quotient](a2-ray24-digit-synchrony-linear.md)
can also be taken without the plane assumptions. It satisfies
a linear equation in the Gaussian vector and the rotated
Gaussian basis. That calculation treats arbitrary sums of
projection forms too. A separate [interpolation argument](a2-ray24-digit-synchrony-interpolation.md)
excludes small pairs of coprime quadrics on the decimal and
Gaussian factors. The [generic order calculation](a2-ray24-digit-synchrony-torus.md)
explains why a fixed scalar polynomial cannot by itself supply
the missing quotient from the lift identities.
The [exact checks](../checks/ray24/digit_agent_synchrony.py)
cover all templates and the exterior point at $E=3$.

## The two matrix spaces

Use the constants of the common lift, writing $H_\pm=25/2\pm4r$
and $A=2639/4$. Write $a,b,c,d$ temporarily for
$u,u^\tau,u^\sigma,u^*$ and $p,q_1,c',d'$ for
$v,v^\tau,v^\iota,v^{\tau\iota}$. Define
$$
 U=\begin{pmatrix}a&b\\ d/f^\tau&c/f\end{pmatrix},\qquad
 V_0=\begin{pmatrix}p&q_1\\ \nu^\tau c'&\nu d'\end{pmatrix},
$$
$$
 M(h)=\begin{pmatrix}h&h^*f^\tau\\ h^\tau&h^\sigma f\end{pmatrix},
 \qquad
 N(l)=\begin{pmatrix}l&l^\iota/\nu^\tau\\ l^\tau&l^{\tau\iota}/\nu\end{pmatrix}.
$$
The diagonal entries of $M(h)U$ are $P_h,\overline{P_h}$.
Those of $N(l)V_0$ are $Q_l,\overline{Q_l}$. Both multipliers
are invertible. For $M$ this is the
[odd valuation at 13](a2-ray24-digit-quaternion-templates.md#correction-ideals-and-the-two-unit-choices).
For $N$ it follows from the opposite signs of $\nu,\nu^\tau$.

At the chosen place let $W=\Theta^2$, $t_0=e^\tau/e$ with $e$
the template constant, and put
$$
 \rho=-A\gamma_0/(2s t),\qquad
 \xi=\mu\nu^\tau/(s/i).
$$
Up to errors of valuation at least $E-O(1)$ we have
$$
       U=\binom{1}{\rho W}(a,b),\quad
       V_0=\binom{1}{\xi G}(p,q_1),\quad
                         pb=t_0 q_1 a .                       \tag{5}
$$
The first and last statements follow from (4) and (5) of the
[joint directions](a2-ray24-digit-biquaternion-directions.md#the-first-plane),
using the local bounds there. For the middle statement,
$\nu^\tau c'/p=\mu\ell_+/\sigma_G$ and
$\nu d'/q_1=\mu\ell_-/\sigma_G$. Also
$\sigma_G G\equiv s/i\bmod 5^E$.
The coordinates $a,b,p,q_1$ all have bounded orders there.

Substituting (5) in (1) and dividing out the common factor
$q_1 a$ gives, up to sign,
$$
  (1,\xi G)\, Z(l,h)\binom{1}{\rho W}=0
           \pmod{5^{E-j-O(1)}},\qquad Z(l,h)=N(l)^t J_*
                                             M(h),           \tag{6}
$$
where $J_*=\left(\begin{smallmatrix}0&t_0\\-1&0\end{smallmatrix}\right)$.
Indeed $Q_l\overline{P_h}-\overline{Q_l}P_h$ gives
$t_0(N_1\cdot v_0)(M_2\cdot u_0)-(N_2\cdot v_0)(M_1\cdot u_0)$
with $u_0,v_0$ the two columns in (5). Subscripts on the
multipliers denote their rows.
The matrix $Z(l,h)$ is invertible. Thus (6) gives a
nonconstant fractional linear map from $W$ to $G$.

All polynomial coefficients obtained here have bounded
denominators and size $O(B^2)$ at all embeddings. Homogenize
$P$ and substitute the numerator and denominator of this map.
For $\sigma_G$ use $(s/i)/G$ to precision $E$. This yields a
nonzero polynomial in $W$ of degree at most $d_0$, with cleared
coefficient sum at most $B_0(C B^2)^{d_0}$ and order at least
$E-j-O_{d_0}(1)$. No division by a linear polynomial at $W$ is
needed. Take its polynomial norm down to $K=\mathbb Q(s)$ and
use the [power estimate (5)](a2-ray24-compact-direction.md#the-direction-at-the-unit-place)
to obtain (3). The proof of (4) now follows by applying (3)
to the degree-two angular polynomial from the
[fourth-precision calculation](a2-ray24-digit-biquaternion-directions.md#consequences-for-the-two-angular-problems).

For two pairs, the determinant of the two columns
$Z(l,h)(1,\rho W)^t$ has order at least $E-j-O(1)$.
It is a polynomial of degree at most two with coefficient
sum $O(B^4)$ and bounded denominators. The same power estimate
proves (2) unless the determinant vanishes identically. Since
both matrices are invertible, this means they are proportional.

## Why proportionality gives precisely the stated equivalence

Suppose $Z(l',h')=k_0 Z(l,h)$ over $H$. Put
$$
          C=N(l')N(l)^{-1},\qquad B_1=M(h')M(h)^{-1}.
$$
By the two-by-two adjugate identity
$$
 B_1=w\,\operatorname{diag}(1,t_0)^{-1} C
                        \operatorname{diag}(1,t_0),
              \qquad w=k_0/\det C .                           \tag{7}
$$
The diagonal entries of $B_1$ are $d,\bar d$ for some $d\in D$.
Its off-diagonal entries belong to $f^\tau D,fD$, and the
lower one is the $\tau$ transform of the upper one. Likewise
$C$ has diagonal entries $e_1,\bar e_1$ in $D$ and off-diagonal
entries in $D/\nu^\tau,D/\nu$, also exchanged by $\tau$.
These facts follow directly from the displayed inverse products.
For instance $\det M\in r\mathbb Q^\times$ and
$(B_1)_{12}/f^\tau=(h'^*h-h'h^*)/\det M$ is fixed by $*$.
Similarly $\det N\in T\mathbb Q^\times$ and
$\nu^\tau C_{12}=(l'^\iota l-l'l^\iota)/\det N$ is fixed by
$\iota$. In particular $\det C$ is rational.

If $C_{12}\ne0$, comparison of the upper and lower off-diagonal
entries of (7) under $\tau$ gives $w^\tau=w$ because
$t_0^\tau=1/t_0$. The upper entry also gives
$$
                   w\,\frac{t_0}{\nu^\tau f^\tau}\in D .
$$
Put $d_0'=t_0/(\nu^\tau f^\tau)$. We have
$(d_0')^\iota=d_0'$ and
$$
  \frac{(d_0')^*}{d_0'}
       =\frac{e^\sigma f^\tau}{e^*f}\frac1{t_0}
       =\frac{H_+}{H_-}.
$$
The identities follow from the [two slopes](a2-ray24-digit-biquaternion-graphs.md)
and $t_0^\iota/t_0=\nu/\nu^\tau$.
Hence $w^\iota=w$ and $w\in K$. But then
$w^*/w=H_-/H_+$ is impossible since the right side lies in
$\mathbb Q(r)\setminus\mathbb Q$. So both matrices in (7)
are diagonal. Their entries now give
$h'=d h,\ l'=e_1 l$ and $d/e_1=\bar d/\bar e_1=w\in\mathbb Q$.
Conversely these changes multiply the projection determinant
by a rational scalar, and the matrices in (6) by the same
scalar. This proves the theorem, including the case where a
projection itself is zero.
