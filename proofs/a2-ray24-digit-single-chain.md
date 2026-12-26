# Longer chains of bounded auxiliary frames

Assume one solution at $z=10^E$ and use the
[notation and boxes (1), (2)](a2-ray24-digit-single.md) for as
many auxiliary frames as specified below. Thus $t_1=1$, $M_1=I$,
the scales are integers with $t_{i+1}\ge10t_i$,
$\det M_i=t_i^2$ and $K M_i$ are integral. No later point
is required to satisfy a root congruence or the equation of the ray.
Use
$$
 R_j=\max\left(1,\max_{2\le i\le j}|\delta_i|/t_i^3\right),
 \quad S=10^{33}K^{10}(t_2t_3t_4t_5)^5,
 \quad J=10^{39}K^{12}(t_2t_3t_4t_5t_6t_7)^5 .
$$

**Theorem.** Five frames, including the original one, force
$$
                         R_5>z^{1/4}/(10^5 S).                  \tag{1}
$$
For seven frames there is a stronger estimate
$$
       \boxed{\qquad t_6\ge10^6 S^2\quad\Longrightarrow\quad
                              R_7>\sqrt z/J.\qquad}             \tag{2}
$$
In (2) the final two scales can be chosen once the first five and
$K$ are fixed. When the seven homogeneous rows below have rank at
least six the second bound holds without the lower bound on $t_6$.
The theorem allows unrelated changes of basis at every scale.

## The fifth row

Use the homogeneous rows in seven coordinates $(U,W,Z)$,
$$
 F_i(U,W,Z)=8K^2\left(\operatorname{tr}(C_i W)
       -a t_i^2 \operatorname{tr}(C_i U)-b t_i^3 Z\right),
 \qquad C_i=M_i^tM_i.
$$
At the actual point $y=(U,W,z)$ the values $F_i(y)=8K^2t_i^2\delta_i$
are integral. Each entry of the row is bounded by $10^6 K^2 t_i^5$
in absolute value. The same bound multiplied by $R_j$ applies to
$F_i(y)$ for $i\le j$. Every maximal minor on the first five rows
is at most $S$ in absolute value, or $S R_5$ when the column of
values is appended. For any six rows among the seven, the analogous
bounds are $J,J R_7$. This follows by expansion, using the value
column at most once.

Any five homogeneous rows are independent. As in the
[four-frame proof](a2-ray24-digit-single.md#four-affine-relations)
change coordinates using $P=[A/\sqrt z\ \ B/z^{3/2}]$.
The three $W$ columns and the last two $U$ columns give, after
rescaling,
$$
              x_i,\quad t_i\xi_i,\quad t_i^2y_i,\quad
                         t_i^3\xi_i,\quad t_i^4y_i .
$$
All absolute multipliers in each column vary by less than a factor
of $1.1$. Each inversion removed by an adjacent swap gains a factor
at least ten in the product of powers. The sum over nonidentity
permutations relative to the diagonal is therefore below
$$
       1.1^5\left(\prod_{j=1}^5(1+10^{-1}+\dots+10^{1-j})-1\right)
           \le 1.1^5((10/9)^4-1)<1 .
$$
The product counts inversions by inserting the next largest entry.
Thus the five rows with their appended negative value column have
rank five in eight coordinates. Their common kernel contains
$(y,1)$ and has height at most $S R_5$ by complementary minors.
Apply the [dimension-three estimate](a2-ray24-digit-single.md#a-general-consequence-for-five-affine-relations)
to obtain (1).

If six rows with the value column are independent, their kernel
projects to dimension at most two on $U$. There is then a nonzero
integral relation on the three entries of $U$ with coefficients
bounded by $J R_7$, by the same complementary-minor argument.
The rational root test on $U=AA^t$ gives $\sqrt z<J R_7$.

## The remaining rank

Suppose the seven homogeneous rows have rank five. Choose a nonsingular
five-column minor on the first five rows. Setting one unused coordinate
at a time to its determinant, and the other to zero, gives two
integral basis vectors over $\mathbb Q$ of the homogeneous kernel by
Cramer's rule. Denote either vector by $(V,W',Z')$. All entries have
modulus at most $S$. Solving instead with the two unused coordinates
zero and right side $F_i(y)$ on those five rows gives a vector $h$
of sup norm at most $S R_5$, since the denominator is a nonzero
integer. Thus $y-h$ belongs to this homogeneous kernel.

We claim that both first blocks $V$ have a **common integer null
vector** $q\ne0$ with $|q|_\infty\le S$. Put
$V_*=P^{-1}V P^{-t}$ and $W_*=P^{-1}W' P^{-t}$. Their entries
have modulus at most $4S$, since each entry of $P^{-1}$ is below
one in absolute value. For $i=6,7$ put $t=t_i$. The row equation
after division by $8aK^2t^3$ gives
$$
 \begin{aligned}
 2t\xi_i V_{*,12}+t^2 y_i V_{*,22}
  ={}&-x_i V_{*,11}\\
       &+\frac1a\left(\frac{x_i}{t^2}W_{*,11}
       +\frac{2\xi_i}t W_{*,12}+y_i W_{*,22}-b Z'\right).
 \end{aligned}
$$
The right side is bounded by $100S$. Solve these two equations
for $t_6 V_{*,12}$ and $t_6t_7 V_{*,22}$, multiplying the second
row by $t_6/t_7$. The coefficient determinant has absolute value
at least $2(129\cdot7150-136\cdot7450/10)>1.6\cdot10^6$.
Both unknowns thus have modulus below $S$.

Consequently
$$
    V=V_{*,11}P e_1e_1^t P^t+E_V,\qquad
            |E_V|_\infty\le 30000 S/t_6 .
$$
Here the sup norm of a matrix is its largest absolute entry, and
$|P|_\infty<100$. Every column of either $V$ is within this
error of the same real line. All two-rowed minors of the concatenated
two blocks have modulus at most
$$
        4 S(30000 S/t_6)+2(30000 S/t_6)^2<1
$$
by the assumption on $t_6$. They vanish by integrality. Taking a
perpendicular to any nonzero column, or a coordinate vector if
both blocks vanish, proves the claim.

In particular $Uq=h_U q$ where $h_U$ denotes the first block of
$h$. If $A^t q\ne0$ we obtain
$$
       \sqrt z<|A|_\infty\le |Uq|_\infty
              \le2 S^2 R_5 < J R_7 .
$$
If $A^t q=0$, primitivity gives $|A|_\infty\le |q|_\infty\le S$,
also sufficient. This proves (2).

## What the bound does and does not force

There are frames in the box **simultaneously at all decimal scales**
$t=10^h$, $h\ge0$, with a common denominator $K\le10^{54}$. This choice can
be made before fixing $t_6,t_7$, so the height condition in (2) is
compatible with the construction. Write $P=[x\ y_0]$, round
$10^8 y_0$ down to an integral column $v$, and put $L=10^{34}$.
Let $w$ be the unique real column with $w^t x=0$, $w^t v=1$.
For each such $t$, choose a rational column
$$
   q_t=\frac{(t-1)v}{v^tv}+\frac{m_t}{L}\binom{-v_2}{v_1}
   \qquad\text{with}\qquad |q_t-(t-1)w|\le |v|/L .
$$
This is possible by rounding along the line $q_t^t v=t-1$.
Take $m_1=0$. Write
$$
  D_t=\begin{pmatrix}1&-3\\3&1\end{pmatrix}^{h},
    \qquad D_t^t D_t=tI,\qquad \det D_t=t.
$$
Then
$$
  M_t=D_t(I+v q_t^t),\qquad
  \det M_t=t^2,\qquad K M_t\text{ integral},\quad K=L v^tv .
$$
Here $|v|<10^{10}$, so $K<10^{54}$. After normalization and undoing
the common rotation $D_t/\sqrt t$ in the two columns, the first
column differs from $x$ by at most $|x||v|^2/L$. The second differs
from $y_0$ by at most
$$
   |v w^t y_0-y_0|+|y_0||v|^2/L
      =\frac{|x|\,|\det(y_0,v)|}{|\det(x,v)|}+|y_0||v|^2/L
      <10^{-7}
$$
since $|x|<2.4$, $|y_0|<87$, $|v-10^8y_0|<2$ and
$\det(x,y_0)=c$. This suffices for the box by the
[original margins](a2-ray24-digit-single.md#auxiliary-points-without-additional-solutions).
For this construction the integer $m_t$ may change at each scale.
The matrices need not arise from a common projection. For a finite
chain ending at $T$, multiplying the columns at every scale by $KT^2$
gives integral columns satisfying the same root congruence modulo
$(tz)^2/8$. Indeed $KM_t$ is integral, $t\mid T$ and the original
columns satisfy the congruence modulo $z^2/8$. Determinants then
acquire the factor $(K T^2)^2$.

In particular the same family has, for $t_i=10^{i-1}$ through $i=5$
and $t_6=10^{1252}$, $t_7=10^{1253}$,
$$
         R_4>10^{E/8-498},\qquad
         R_5>10^{E/4-628},\qquad
         R_7>10^{E/2-13262}.
$$
Indeed $S\le10^{623}$, $10^6 S^2\le t_6$ and $J\le10^{13262}$.
These estimates concern a single hypothetical exponent $E$ and
explicit auxiliary frames.

The normalized columns are uniformly close to the original ones,
giving an absolute error upper bound of order $tz$. It exceeds the
lower bounds (1) and (2) at fixed scales as $z$ grows. The construction
therefore does not rule out the first solution. The
[checker](../checks/ray24/digit_agent_single_chain.py) verifies the
row calculation, the determinant and height margins, and the rational
family on an exact real frame.

## An obstruction to an upper bound from the real arc alone

Here is an explicit family satisfying the central equation and all
the real windows for which even **one** arbitrary rational auxiliary
frame has a large discrepancy. This separates the remaining arithmetic
problem from real approximation. The central columns in this example
are real and no integrality or local congruence is asserted.

Take
$$
  d=1270754=25^2+1127^2,\qquad \kappa=592/109,\qquad
  \xi=-64\sqrt d/545,\qquad \xi^2=\kappa(a\kappa+b)-c^2 .
$$
Let $J_0$ be counterclockwise rotation through a right angle. Choose
$x$ with outer product
$$
     U_0=xx^t=\frac\kappa2
     \left(I+\frac1{\sqrt d}\begin{pmatrix}25&1127\\1127&-25\end{pmatrix}\right).
$$
This matrix has trace $\kappa$ and rank one. At $z=10^E$, $E\ge3$,
set
$$
  \xi_z=-\sqrt{\xi^2-31\kappa^2/z^2},\qquad
  y_z=(\xi_z I+cJ_0)x/\kappa,\qquad
  A=\sqrt z\,x,\qquad B=z^{3/2}y_z .
$$
Then $\det(A,B)=cz^2$ and the central trace equation holds exactly.
We have $-132.38<\xi_z<-132.37$, so
$$
 \frac N{z^2}=\frac{\xi_z+30\kappa}{31}\in(.98,.99),\qquad
 \frac{a_3}{z^3}=\frac{120+60N/z^2-(31/2+z^{-2})\kappa}{93}
          \in(1.01,1.03)
$$
where $a_3$ denotes the third numerator. All these are real tests.

For any $t\ge10$ integral and rational $M$ with $KM$ integral,
$\det M=t^2$ and auxiliary frame in the same box, one has
$$
 z>10^{24}K^2t^4\quad\Longrightarrow\quad
             |\delta_t|>\frac{z}{10^{43}K^4t^7}.             \tag{3}
$$
In particular this fixed central family cannot provide the competing
upper bound in the [four-frame test](a2-ray24-digit-single.md).
Indeed if its right side is at least one, the hypothesis of (3)
holds already at $t=t_2$, and (3) divided by $t_2^3$ exceeds that
right side. Thus any argument forcing such an upper bound at a
solution must use more information than the real arc and the
determinant and trace identities.

To prove (3) put $C=M^t M$ and
$$
 W_0=(\xi I+cJ_0) U_0(\xi I-cJ_0)/\kappa^2,\qquad
 F=\operatorname{tr}(C W_0)-a t^2\operatorname{tr}(C U_0)-b t^3 .
$$
The conjugation $\sigma$ of $\mathbb Q(\sqrt d)$ gives
$U_0+U_0^\sigma=\kappa I$. Both $W_0$ and $W_0^\sigma$ are positive
semidefinite of trace $a\kappa+b$. Consequently
$$
 F+F^\sigma\le(2(a\kappa+b)-a t^2\kappa)\operatorname{tr} C-2b t^3<0 .
$$
In particular $F\ne0$. With $D=8\cdot109\cdot592\cdot545^2 d<10^{18}$
we have $D K^2 F\in\mathbb Z[\sqrt d]$ by substitution. The frame
box gives $\operatorname{tr} C\le100t^3$ by the inverse matrix
bound in the four-frame proof, so $|F^\sigma|<10^6 t^5$.
Taking the nonzero integral norm yields
$|F|>1/(10^{42}K^4 t^5)$.

Finally $|\xi_z-\xi|<4/z^2$. The two columns $y_z,y_\infty$,
using $\xi$ for the latter, have norms below $87$ and differ by
less than $2/z^2$. Thus
$$
 \left|t^2\delta_t/z-F\right|
  =\left|\operatorname{tr}(C(y_z y_z^t-W_0+31U_0/z^2))\right|
  <10^5 t^3/z^2
$$
by the operator norm bound. This proves (3).
