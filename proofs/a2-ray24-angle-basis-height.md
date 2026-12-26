# Rational approximation and separation of the original signs

Suppose there is a legal point at $z=10^E$. Use the
[scalar rotation](a2-ray24-compact-direction.md) with
$s^2=-31$, $E=3n_0+t$, $q=10^t$, $\alpha=\pi^{2n_0}$ and
$r=1$ or $3$ as there. Put
$$
 C_2=154000\cdot 2^4(1+\log 2)^2,\qquad
 \mathcal R=\exp(rE/C_2-31).
$$
The following inequalities concern the point itself, including the
original signs of the two angular squares.

**One exponent.** For every $(a,b)\in\mathbb Z^2\setminus\{0\}$,
$$
              \boxed{\max\{|b|,\,|bX-a z^2|/z\}>\mathcal R.}   \tag{1}
$$
In particular the partial quotients of $X/z^2$ cannot give
approximations with both denominator at most $\mathcal R$ and
linear error at most $\mathcal R/z$.

Use the [fourth-lattice forms](a2-ray24-angle-basis.md) and
$A(v)=3264P(v)-625\mu(v)^2$. For every nonzero direction set
$c_v=\gcd(6u(v),\mu(v))$. Then
$$
       \boxed{\frac{J\sqrt{A(v)}}{c_v}>
                       \frac{\sqrt{3264}}{30}\mathcal R,\qquad
                          J=6m-k .}                            \tag{2}
$$
The mapped lattice $(6u,\mu)$ has index $18J$. Thus on a
primitive direction $c_v\mid18J$. In particular even on the
[bounded first minimum of $A$](a2-ray24-angle-integral-isolation.md#directions-with-a-fixed-quadratic-field),
where $A(v)<200000$, a power of $z$ must remain in the index
after division by the common factor of the two coordinates.

**Two exponents.** Suppose $E_2>E_1$ in the same pair of branches,
with $w=10^{E_2-E_1}$. Take $z=z_1$, $E=E_1$ and the rotation
of the first point. With the given signs of $X_i$, put
$$
 H_* = 1+ z\min\left(
       |k_2/z_2-k_1/z_1|,\ |X_2/z_2^2-X_1/z_1^2|\right).
$$
Then
$$
                       w^3 H_*>\exp(rE/C_2-33).               \tag{3}
$$
In particular a short gap in the exponent precludes too small a
gap in either normalized coordinate. Only a quadratic polynomial
in the rotation is needed.

## The compact plane and the approximation lattice

Write $B=16(X+sk)/\alpha=U+sV$, $K=qk$. In the embedding into
$\mathbb Q_5$ in which $\alpha$ is a unit,
$$
       \alpha B\equiv32s k,\qquad
       \bar B\equiv5278 q^2\alpha k/s\pmod{5^E}.              \tag{4}
$$
These are the [unit-place formulas](a2-ray24-compact-direction.md#the-direction-at-the-unit-place).
The power estimate there says that any nonzero polynomial over
$\mathcal O_{\mathbb Q(s)}$ of degree at most two, of coefficient
sum $H_0$ in complex absolute value, which vanishes modulo
$5^E$ at $\alpha$, gives $rE<C_2(2+\log H_0)$.

For the pair of integers in (1) let
$$
 \xi=bB-16a q^2\bar\alpha
        =\frac{16}{\alpha}(bX-a z^2+s b k)=\xi_1+s\xi_2 .
$$
Both coordinates are integers, and $\xi\ne0$ since $k>0$.
The columns $(\xi_1,\xi_2,a)$ form a rank-two lattice on the plane
$$
              V\xi_1-U\xi_2+256q K a=0 .
$$
In fact the cross product of the columns for $(a,b)=(0,1),(1,0)$
is $(V,-U,256 q^2 k)$. The index in the saturated plane is at
most $256q^2$, since $(U,V,k)=1$ by $\alpha B=16(X+sk)$,
$(X,k)=1$ and $k$ odd. This identifies the plane of linear
relations with the real approximation lattice up to bounded index.

For the constants use (4) directly. As
$\bar\alpha=z^2/(q^2\alpha)$, the polynomial
$$
 G(T)=496\bar\xi+496\cdot16a q^2 T+2639q^2\xi T^2
$$
vanishes at $\alpha$ modulo $5^E$ by $496\cdot5278=32\cdot31\cdot2639$.
Writing $H$ for the maximum in (1), we have $|a|<140H$ and
$|\xi|<60000H$ since $k<6z$, $|X|<139z^2$ and $q\le100$.
Thus $H_0<2\cdot10^{12}H$ and the power estimate proves (1).

## The angular index

Put $S=816z^2-31$, $\gamma=31\cdot625/3264$ and define
$$
 M(a,b)=\frac{(bX-a S)^2+\gamma b^2 J^2}{S}
       = S a^2-2Xab+\left(k^2-\frac{625}{3264}J^2\right)b^2 .
$$
Indeed $X^2+h^2J^2=S k^2$ and $h^2=(625/3264)(S+31)$.
This form is positive definite, of determinant $\gamma J^2$.
From $J>6z$, $\sqrt S<29z$, $|X|<139z^2$ and $S>815z^2$
we get
$$
  |b|<3\sqrt M,\qquad |a|<\sqrt M,\qquad
  |bX-816a z^2|/z\le(\sqrt{SM}+31|a|)/z<30\sqrt M
$$
for every nonzero pair. Apply (1) with $816a,b$.

On an oriented lattice basis, $\det(u,\mu)=(kY-X^2)/G=3J$.
Further, $X\mu=6Su+Jn$ and
$3264n^2+31\cdot625\mu^2=S A$ by the original square equations.
Consequently
$$
     M(6u,\mu)=J^2 A/3264 .
$$
Taking $a=6u/c_v$, $b=\mu/c_v$ proves (2). The divisibility
assertion follows by completing the primitive vector to a basis.
This argument applies without a radius cutoff or a bound on the
ratio of the successive minima.

## Subtracting two rotations

Choose $\epsilon\in\{1,-1\}$ so that $X_2+s\epsilon k_2$ has
the same high sides as $X_1+s k_1$. Set
$$
 B'_2=16(X_2+s\epsilon k_2)/\alpha,\qquad
 D=B'_2-w^2 B,\qquad h_*=k_2-w k_1 .
$$
Here $B$ is from the first point and $B'_2$ is integral since
the second rotation is multiplied by $\pi^{2(n_{0,2}-n_{0,1})}$.
The imaginary coordinate of $\alpha D$ is nonzero by
$w\ge10$ and $5z_i<k_i<6z_i$.

Use (4) on the two points, keeping the common denominator $\alpha$.
For the second point the conjugate formula acquires a factor $w^2$,
by the norm of the extra power of $\pi$. Thus modulo $5^E$,
$$
 \alpha D\equiv32s(\epsilon k_2-w^2k_1),\qquad
 \bar D\equiv5278q^2w^2\alpha(\epsilon k_2-k_1)/s .
$$
Since $\epsilon k_2-w^2k_1=
\epsilon(1+\epsilon w)h_*-\epsilon w(\epsilon k_2-k_1)$,
a nonzero polynomial for the power estimate is
$$
      2639q^2wD T^2
      -32s\cdot2639q^2w\epsilon(1+\epsilon w)h_* T
      -496\epsilon\bar D .
$$

For the real bounds write $x_i=X_i/z_i^2$, $y_i=k_i/z_i$.
Subtract the two equations
$$
        x_i^2=(2639/4)y_i^2+3720 y_i-(744/5)^2-31 y_i^2/z_i^2 .
$$
The multiplier of $y_2-y_1$ lies between $10000$ and $12000$,
$238<|x_1+x_2|<278$ and the last terms differ by at most
$1116/z^2$. Thus
$z|y_2-y_1|\le H_*$ and $z|x_2-x_1|\le60 H_*$.
In particular $|h_*|\le w H_*$ and $|D|<210000 w^2 H_*$.
The coefficient sum is below $10^{13} w^3 H_*$, proving (3).

The lower bounds grow effectively. Their exponents are much
smaller than $1/2$, the scale supplied by planar reduction in (1).
The separation of two points does not give a second point starting
from one. The [checker](../checks/ray24/angle_agent_basis_height.py)
tests the identities and numerical margins.
