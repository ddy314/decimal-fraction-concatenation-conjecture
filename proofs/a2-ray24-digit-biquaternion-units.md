# A lower bound on the number of powers in the second lift

Every lift $x=b_6$ in the [common construction](a2-ray24-digit-biquaternion.md#denominators-and-the-quaternion-coordinates)
satisfies
$$
        x\in d^{-1}\mathcal O,\qquad
        \operatorname{Nrd}(x)=c\ne0,\qquad \mathcal Q(x)=10^E,
        \qquad \mathcal O=\mathbb Z[i]+\mathbb Z[i]J .
$$
Here $d,c$ and the positive definite rational quadratic form
$\mathcal Q$ run over a fixed finite list. Take $c=31/m$ and
compose (6) there with the inverse of (5). No plane condition
is imposed in this note.

**Theorem.** Fix any finite set of rational quaternions of norm
one and integral reduced trace in $B_6$. In any expression
$$
              x=C_0 u_1^{n_1} C_1 \cdots u_b^{n_b} C_b,       \tag{1}
$$
take the $u_j$ from this set, arbitrary integer exponents and
arbitrary nonzero rational quaternions $C_j$. Write $h(C)$ for
the logarithm of the largest absolute coordinate of the primitive
integer tuple representing $(1,C)$ in the rational basis
$1,i,J,iJ$, and put $H=1+b+\sum h(C_j)$. With an effective
constant depending only on the set and the finite list above,
$$
          E\le H\big(C(b+1)\log(2b+2)\big)^{b+1}.             \tag{2}
$$
In particular for fixed $b$ at least one separator $C_j$ has
multiplicative height at least a fixed positive power of $10^E$
for large $E$. For uniformly bounded separators every expression
satisfies
$$
        b\ \ge\ (1-o(1))\frac{\log E}{\log\log E}.             \tag{3}
$$
The count in (3) charges one for a whole power, irrespective of
the magnitude of its exponent.

There is a concrete set of 172 such units giving expressions for
**every** lift, with all separators except the first equal to one
and with the first in an effective finite set.

## Reduction to a finite region

Write $x=p+qJ$ and $y=a+b'J$ with complex coordinates. The
[interval certificate](../checks/ray24/digit_agent_biquaternion_units.py)
lists 22 intervals of slopes covering $[0,1]$, each with a unit
$y\in\mathcal O$ such that $\operatorname{Re} a>1$ and
$N=|b'|^2\le1800$. For each endpoint direction
$\zeta=(1+it)/\sqrt{1+t^2}$ it checks by squaring twice that
$$
           \operatorname{Re}(\overline{a b'}\zeta)>
                                  \sqrt{51}\,N+1/200.          \tag{4}
$$
All intermediate unit directions are normalized convex
combinations of the endpoints, so satisfy the same inequality.
Conjugating both coordinates and rotating $b'$ by powers of $i$
gives 172 distinct units covering the full circle.

Suppose $|p|^2>2000|c|$. Then $q\ne0$ and
$\rho=\sqrt{51}|q|/|p|=\sqrt{1-c/|p|^2}$ satisfies
$|\rho-1|<1/2000$. Use (4) at $\zeta=-(q/p)/|q/p|$. The
first coordinate of $xy$ is $p'=p a+51q\overline{b'}$, so
$$
      \frac{|p'|^2}{|p|^2}
       < 1+51 N(\rho-1)^2-2\sqrt{51}\rho/200 <24/25.
$$
Right multiplication preserves the norm and the denominator
bound. Iteration therefore reaches
$|p|^2\le2000|c|$, $|q|^2\le2001|c|/51$, a finite set in the
specified lattice. Reverse the steps with negative powers.
This proves the coverage assertion independently of (2).

## The leading coefficient of a product

Elements of integral trace in $[-2,2]$ have finite order by
their quadratic equations and the absence of nonzero nilpotents
in a division algebra. Absorb these factors into the separators.
For every other generator the two real eigenvalues are signed
reciprocal algebraic units in a real quadratic field $D$.
Fix the smallest totally positive norm-one unit $\lambda_D>1$
of that field. The eigenvalues are simultaneously a sign times
$\lambda_D^{\pm k}$ for an integer $k$. By identifying the
quadratic subalgebra with $D$, replace the generator with the
preimage of $\lambda_D$ or its inverse and multiply the exponent
accordingly. Absorb signs and remove zero exponents. This leaves
a fixed finite set of possible oriented generators $w_j$ with
exponents $m_j\ge1$. The expanding eigenvalue of $w_j$ is
$\lambda_j=\lambda_{D_j}$.

Whenever $w_j$ commutes with $C_j w_{j+1}C_j^{-1}$, the two
elements lie in the same quadratic subfield, since the centralizer
of a nonscalar quaternion is its quadratic subfield. Their
primitive normalization makes them equal or inverse. Combine
the two exponents and multiply the neighboring separators as
needed. Each multiplication costs only an additive constant
beyond the sum of the logarithmic heights. The changes so far
cost at most a fixed factor in $H$, even if there are many such
multiplications, since there are at most $O(b)$ of them.

Let $F$ be the fixed compositum of the fields $D$. We may
include an auxiliary real quadratic field if the original set
has no hyperbolic elements. Over $F$ write
$$
     P_j=\frac{w_j-\lambda_j^{-1}}{\lambda_j-\lambda_j^{-1}},
   \qquad
     w_j^{m_j}=\lambda_j^{m_j}P_j+
                        \lambda_j^{-m_j}(1-P_j).
$$
The projectors have rank one in the real splitting with
$i\mapsto\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$
and $J\mapsto\operatorname{diag}(\sqrt{51},-\sqrt{51})$.
If $P_j C_j P_{j+1}=0$, the expanding eigenline of
$C_j w_{j+1}C_j^{-1}$ is the contracting eigenline of $w_j$.
Their additive commutator then has a kernel. As a rational
quaternion in a division algebra it must be zero. This would
have allowed the preceding combination of powers.

Renumber the remaining factors and use $b,H$ for the current
count and height. If $b\ge1$ the product
$$
      A=C_0 P_1 C_1 \cdots P_b C_b
$$
is nonzero, because every adjacent rank-one contraction is
nonzero and the outside factors are invertible. Its coordinates
have logarithmic heights $O(H)$, as do the corresponding products
using any choices of $P_j$ or $1-P_j$. Indeed one can clear
the common denominator of each separator and a fixed denominator
of each projector, then bound the integral numerator products
at all embeddings using the fixed multiplication table. In
particular $\alpha=\mathcal Q(A)$ is totally positive, has height
$O(H)$ and is at least $\exp(-O(H))$ at the chosen embedding.
Total positivity uses the rational positive definite form and
the fact that an embedding cannot send a nonzero vector to zero.

Set $S=\sum_j m_j\log\lambda_j$ and $L=\min_j m_j\log\lambda_j$.
Expanding (1) and absorbing the number of terms into $\exp(O(H))$
gives
$$
          \left|\frac{10^E}{\alpha\exp(2S)}-1\right|
                                      \le \exp(C_1 H-2L).     \tag{5}
$$
This estimate does not require any a priori bounds on the
exponents in (1).

## A short power or a small exponent

If $L\le (C_1+2)H$ there is already a short power. Otherwise
(5) gives $S=O(E+H)$ and, for
$\Lambda=E\log10-2S-\log\alpha$,
$$
                   |\Lambda|\le 2\exp(C_1H-2L).
$$
Equality $\Lambda=0$ implies $E=O(H)$ on taking field norms
to $\mathbb Q$, since each $\lambda_j$ is a unit. In all
other cases we claim
$$
       -\log|\Lambda|\ll H\big(1+\log^+(E/H)\big),             \tag{6}
$$
where $\log^+ t=\max(0,\log t)$.

For clarity, use the general fixed-number-of-logarithms form
of [Matveev's theorem cited in the rotated Gram estimate](a2-ray24-rotated-gram.md#a-logarithmic-estimate-uniform-in-the-root).
For independent logarithms in a fixed field, with a nonzero
last coefficient and $A_i\ge\max([F:\mathbb Q]h(\gamma_i),
|\log\gamma_i|,1)$, its bound on the negative logarithm is
$$
        \ll (1+\log B)\prod_i A_i,\qquad
             B=\max(1,\max_i |b_i| A_i/A_{\rm last}).
$$
The implied constant here depends on the field degree and
the number of logarithms. No numerical constant for two or
three logarithms is used.

Group the exponents by their distinct quadratic fields. The
fixed logarithms $\log 10,\log\lambda_D$ are linearly independent
over $\mathbb Q$. Indeed norms isolate 10 and the distinct
quadratic characters of $\operatorname{Gal}(F/\mathbb Q)$
isolate the units. If $\log\alpha$ is independent of these,
put it last with coefficient $-1$ and parameter $C_2 H$. The
other parameters are fixed and their coefficients are $O(E+H)$.
This gives (6).

In the dependent case a positive integral power of $\alpha$
is a product of integral powers of 10 and the $\lambda_D$.
Write $G=\operatorname{Gal}(F/\mathbb Q)$. For each character
$\chi$ put $\alpha_\chi=\prod_{g\in G}(g\alpha)^{\chi(g)}$.
The trivial projection is positive rational and has a positive
power equal to a power of 10, so is itself an integral power
of 10 by valuations. The projection belonging to $D$ lies in
$D$ and is a totally positive norm-one unit, since a positive
power is a power of $\lambda_D$. The remaining projections
are one by positivity. Thus
$\alpha^{|G|}=\prod_\chi\alpha_\chi$ is a product of powers of
the fixed numbers with exponents $O(H)$ by the height bound on
each projection. Apply the same logarithm theorem to
$|G|\Lambda$ with only fixed numbers and coefficients $O(E+H)$,
discarding zero coefficients. A single logarithm is immediate.
This gives $O(1+\log(E+H))$ for the negative logarithm, sufficient
for (6).

Combining (5) and (6) proves that either $E\ll H$ or some
power has $m_j\log\lambda_j\ll H(1+\log^+(E/H))$.

## Removing powers

Absorb such a power into its two adjacent separators. Its
logarithmic height is $O(m_j\log\lambda_j)$ since the oriented
generators form a fixed finite set. Combine any new commuting
neighbors. The new height is at most
$$
                   C_3 H(1+\log^+(E/H)).
$$
With no powers left $E\ll H$ follows directly from
$\mathcal Q(x)=10^E$. The function $t(1+\log^+(E/t))$ is
nondecreasing for $t>0$. Starting with the original $H$, use
successive nondecreasing upper bounds in this recursion, absorbing
the initial normalization and the last estimate into the constant.
With $X=\max(1,E/H)$ and the original $b$, this gives
$$
                  X\le [C_4(1+\log X)]^{b+1}.
$$
For $Y=X^{1/(b+1)}$ and $D=C_4(b+1)\ge1$ this implies
$Y\le D(1+\log Y)$, whence $Y\le4D\log(4D)$ by monotonicity
of $Y/(1+\log Y)$. This proves (2). Taking logarithms for
$H=O(1+b)$ gives (3).

This argument rules out every bounded number of powers from a
fixed finite set with bounded separators. It leaves expressions
with an increasing number of powers, which the reduction itself
permits.

## Allowing the generators to vary

For fixed $b$ we can also let every rational norm-one generator
in (1) vary, retaining integral reduced trace. Put
$$
           H_*=1+b+\sum_{j=0}^b h(C_j)+\sum_{j=1}^b h(u_j).
$$
Then
$$
       E\ll_b H_*^{1+b(b+1)/2}(1+\log H_*)^b .              \tag{7}
$$
In particular, a fixed number of powers cannot suffice with
all generator and separator heights polynomial in $E$.
If the real quadratic fields are restricted to a fixed finite
list, the right side can be replaced by $O_b(H_*)$.

Here are the uniformity details. The compositum degree is at
most $2^b$. For a hyperbolic generator with absolute expanding
eigenvalue $\xi$ the logarithms of $\xi$ and of the corresponding
primitive unit are $O(1+h(u_j))$, by the trace equation. Its
projectors also have logarithmic height $O(1+h(u_j))$, by the
formula in terms of the original eigenvalues. They are unchanged
up to interchange by primitive normalization. Thus the primitive
generator, obtained from the two projectors and the primitive
unit, has height $O(1+h(u_j))$. The constants in these algebraic
height estimates are uniform. The elliptic factors have bounded
order and cost $O(1+h(u_j))$ to absorb. Combinations of commuting
powers keep one of the original normalized generators or its
inverse.

In the remaining product let $T$ be an upper bound for the sum
of the current logarithmic heights of separators, generators and
projectors plus $1+b$, initially $O_b(H_*)$. With $j$ powers
left put $R_j=\prod_D(1+\log\lambda_D)$ for the distinct
remaining fields. We have $R_j\ll_b H_*^j$ even after previous
absorptions. Estimate (5) holds with $T$ in place of $H$ by the
ordinary algebraic height inequalities in bounded degree.
To obtain (6) with an extra factor $R_j$, choose parameters
$O_b(1+\log\lambda_D)$ for the units and $O_b(T)$ for the last
logarithm. The coefficient times parameter of each unit is
$O_b(E+T)$ since $S=O_b(E+T)$ in the required case and
$\log\lambda_D$ is bounded away from zero by its integer trace.
For the dependent case the character projections have heights
$O_b(T)$, so their exponents times the corresponding parameters
are $O_b(T)$ as well. With only the unit and decimal logarithms
the negative logarithm is therefore $O_b(R_j(1+\log(E+T)))$,
sufficient for the same estimate.

Consequently one can stop with $E\ll_b T$ or remove a power at
cost at most $O_b(T R_j(1+\log^+(E/T)))$. For the latter use
the projector expansion of the power to bound its height by
$O_b(T+m_j\log\lambda_j)$. The same monotone recursion gives
$$
        E/H_*\ll_b H_*^{b(b+1)/2}(1+\log^+(E/H_*))^b .
$$
This implies (7), for example by first bounding
$(1+\log^+ y)^b\ll_b \sqrt{y}$ for $y\ge1$ and then substituting
the resulting logarithm bound. For a fixed list of fields all
$R_j$ are bounded, which gives the last assertion.
