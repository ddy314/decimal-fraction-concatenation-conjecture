# Four occurrences on the same pair of branches

Put the two sign choices at 2 and 5 in a pair with their simultaneous
negation. There are two such pairs. The following bound concerns
**legal solutions**, including all the arithmetic and real restrictions
in the [integer system](a2-ray24.md#1-integer-recovery-first-pair-tests-and-the-finite-certificate).
In particular it applies to the surviving roots of the
[enlarged digit test](a2-ray24-digit-plane.md) after its final checks.

**Theorem.** Suppose there are four solutions in one pair of branches.
Order their exponents as $E_1<E_2<E_3<E_4$. Then
$$
 \boxed{\qquad E_1 < 206+4(E_3-E_1)+20(E_4-E_1).\qquad}    \tag{1}
$$
Thus any interval $[e,25e/24-9]$ contains at most **three solutions
in each pair, six in total**. In particular this applies to all
$e\ge2418706$. The estimate is elementary and uniform in all four
points. No coefficient bound for a Subspace Theorem is used.
For a [single solution](a2-ray24-digit-single.md) one can use
auxiliary bases with a trace error and bound that error from below.

The proof uses the same Gaussian columns that give the
[quadratic-precision test](a2-ray24.md#reconstruction-at-quadratic-precision-by-a-reduced-gaussian-basis).
Four occurrences impose four linear equations on two symmetric
matrices and one scalar. An extra quadratic identity cuts out a
nonzero binary form on the first Gaussian pair. Nonvanishing is
certified by a separated-powers determinant even if the four
linear equations are singular in the four variables to be eliminated.

## Nested changes of basis

The exponents in a pair are distinct by [uniqueness on a branch](a2-ray24.md#four-local-sign-choices)
and the [opposite-sign exclusion](a2-ray24.md#opposite-sign-branches-cannot-both-contain-a-solution).
Write $z_i=10^{E_i}=t_i z$, $z=z_1$, $T=t_4$, so $t_1=1$ and
$t_{i+1}/t_i\ge10$. Use
$$
                   c=744/5,\quad a=2639/4,\quad b=3720 .
$$
For each $i$ keep or negate $X_i$ so that the same local roots
$s^2=-31$ work in $X_i\equiv s k_i\pmod{z_i^2/8}$.
The [local factorization](a2-ray24.md#six-frame) gives this congruence.
Only this paragraph and the construction of the columns need the
local signs. The conic and all estimates below use $X_i^2$ or $|X_i|$.

Take integral column vectors $A_i,B_i$ of length two with
$$
 |A_i|^2=k_i,\qquad B_i=(X_iA_i+c z_i^2 J A_i)/k_i,\qquad
 J(p,q)=(-q,p).
$$
These are the [Gaussian columns](a2-ray24-rotated-gram.md).
Negating $X_i$ is allowed by reflecting $A_i$ and taking the
negative reflection of $B_i$. Each $A_i$ is primitive since a
common divisor would divide $X_i$ and $k_i$, which are coprime.
Put $Q_i=[A_i\ B_i]$. Then
$$
 \det Q_i=c z_i^2,\qquad
 |A_i|<3\sqrt{z_i},\qquad |B_i|<100 z_i^{3/2},\qquad
 B_i\equiv s A_i\pmod{z_i^2/8}.
$$
Indeed $k_i$ is a unit at 2 and 5 and $c z_i^2$ is divisible by
$z_i^2/8$ at both places.

For $i\le j$ let $M_{ji}=Q_jQ_i^{-1}$ and $K=5952$. Then
$$
 K M_{ji}\in\mathbb Z^{2\times2},\qquad
 \det M_{ji}=(t_j/t_i)^2,\qquad
 |M_{ji}|_\infty<5(t_j/t_i)^{3/2}.                              \tag{2}
$$
In fact each entry has numerator a two-rowed determinant of rows
from $Q_j,Q_i$, divisible by $z_i^2/8$, and denominator $c z_i^2$.
The norm bound follows from $(300+300)/c<5$.

Define
$$
              C_i=(K M_{i1})^t(K M_{i1}),\qquad
              L_i=(C_{i,11},2C_{i,12},C_{i,22}).
$$
For a symmetric $V$ let $L_i V=\operatorname{tr}(C_i V)$,
using its three distinct entries in the indicated order. In particular
$|C_i|_\infty<50K^2 t_i^3<2\cdot10^9 t_i^3$.

### The common divisor

Every two-rowed minor of $L_i,L_j$ for $i<j$ is divisible by
$t_i^2$. To see this first work with the three distinct entries
without doubling. Put $N=K M_{i1}$, $P=K M_{ji}$. Then
$C_i=N^t N$ and $K^2 C_j=N^t P^t P N$.
The linear map on symmetric matrices $V\mapsto N^t V N$ has all
two-rowed minors divisible by $\det N=K^2t_i^2$. This follows by
taking Smith normal form for $N$, since for a diagonal matrix with
entries $u,v$ the three factors are $u^2,uv,v^2$.
Cancel $K^2$ and double the middle coordinate.

Similarly every determinant on $L_i,L_j,L_l$ with $i<j<l$ is
divisible by $t_i^4 t_j^2$. Multiply the last two rows by $K^2$
and take out the common change by $N$, of determinant
$(\det N)^3$. The two remaining later rows come from
$K M_{ji}, K M_{li}$. Their two-rowed minors are divisible by
$(t_j/t_i)^2$ by the same proof starting at $i$. The resulting
divisor after cancellation is $K^2 t_i^4 t_j^2$ even before
doubling the middle column.

## The linear system

Put $A=A_1$, $B=B_1$, $U=AA^t$, $W=(BB^t+31U)/z^2$.
Then
$$
 L_i W-b K^2 t_i^3 z=a t_i^2 L_i U,\qquad
 [U,W]=c^2 z^2,                                                   \tag{3}
$$
where $[U,W]=U_{11}W_{22}+U_{22}W_{11}-2U_{12}W_{12}$.
The first equality is $|B_i|^2+31 k_i=z_i^2(a k_i+bz_i)$,
obtained from the conic. The second uses $\det Q_1=c z^2$.

For indeterminates $v=(p,q)^t$ write $U(v)=vv^t$. Let $D$ be the
four-by-four integer matrix with rows $4(L_i,-bK^2t_i^3)$, and
$F(v)$ the column of binary quadratics $4a t_i^2 L_i U(v)$.
The determinant $D_0=\det D$ and the coefficients of every entry
of $\operatorname{adj}(D) F(v)$ are divisible by
$$
                             g=t_2^2t_3^2.                      \tag{4}
$$
In a determinant with three ordinary $L$ columns, expand along the
remaining column. The term at row $i$ gains at least $t_i^2$
besides the three-rowed divisor above. For a determinant with two
ordinary columns and two special ones, choose rows $i,j$ of the
two special columns. The term gains $t_i^2t_j^2$ and the square
of the smaller $t$ of the other two rows. In each case $g$ divides
the product since $t_i\mid t_{i+1}$.

Write
$$
      d_0=D_0/g,\qquad (W'(v),Z'(v))=\operatorname{adj}(D) F(v)/g .
$$
For a polynomial write $\|\cdot\|_1$ for its absolute coefficient
sum. The scalar and all four quadratics have this norm below
$10^{58}T^7$. Indeed in row $i$ each entry of $D$ is bounded by
$10^{14}t_i^3$, and $\|F_i\|_1\le10^{14}t_i^5$. Consequently
each quotient is bounded by
$$
           24\cdot10^{56}(t_2t_3t_4)^3T^2/g
             \le 24\cdot10^{56}T^7 .
$$

## Nonvanishing at four distinct scales

Let $P=[A/\sqrt z\ B/z^{3/2}]$. For arbitrary symmetric matrices
use the coordinates $U=zP U_*P^t$, $W=zP W_*P^t$, and for the
unknown scalar in (3) use $z Z_*$. In these coordinates the actual
point is
$$
 U_* = e_1 e_1^t,\qquad W_* = \operatorname{diag}(31/z^2,1),
 \qquad Z_*=1.
$$
The mixed equation becomes $[U_*,W_*]=Z_*^2$ since $\det P=c$.
The four linear equations in these coordinates are
$$
 \operatorname{tr}(E_i W_*)-b t_i Z_*
               =a t_i^2\operatorname{tr}(E_i U_*),\qquad
 E_i=\frac{P^t C_i P}{K^2 t_i^2}
   =\begin{pmatrix} x_i/t_i & \xi_i\\ \xi_i & t_i y_i\end{pmatrix},
$$
where
$$
       x_i=k_i/z_i,\quad \xi_i=X_i/z_i^2,\quad
       y_i=(a-31/z_i^2)x_i+b .
$$

The four columns with entries
$$
              x_i/t_i,\quad \xi_i,\quad t_i(2y_i-b),\quad
                         t_i^2\xi_i                             \tag{5}
$$
are independent. Indeed multiply row $i$ by $t_i$. The powers of
$t_i$ are $0,1,2,3$. In each column the absolute multipliers vary
by a factor less than $1.1$, by $5.39<x_i<5.49$,
$130<|\xi_i|<135$ and the formula for $y_i$. In the determinant
any nonidentity permutation loses a factor at least 10 in the
power product relative to the diagonal. Only the three adjacent
transpositions can lose less than 100. This follows by sorting
the permutation by adjacent swaps of inversions, each improving
the product by at least 10. The other terms together thus have
modulus at most
$$
                      1.1^4(3/10+20/100)<1
$$
times the diagonal term. This also handles the reflected signs.

If $d_0=0$ then $D$ has rank three, since the first three columns
of (5) are combinations of its columns in the new coordinates.
The last column comes, up to a nonzero factor, from varying the
off-diagonal entry of $U_*$. Thus the image of the right side
on symmetric inputs is not contained in the image of $D$.
Rank-one symmetric inputs span this space, so some entry of
$(W',Z')$ is a nonzero quadratic. It vanishes at $A$ by (3).

If $d_0\ne0$ take the integral binary quartic
$$
         f(v)=25d_0[U(v),W'(v)]-744^2 Z'(v)^2.                  \tag{6}
$$
It vanishes at $A$ by (3). If it were identically zero, the mixed
equation would hold for the unique linear output $(W_*,Z_*)$
along $U_*=(1,s)^t(1,s)$ for every real $s$, by taking $v=\sqrt z P(1,s)^t$.
At zero its derivative gives $\dot W_{*,22}=2\dot Z_*$
since $W_{*,12}=0$. Differentiating the four linear equations gives
$$
   (x_i/t_i)\dot W_{*,11}+2\xi_i\dot W_{*,12}
       +t_i(2y_i-b)\dot Z_*=2a t_i^2\xi_i ,
$$
contradicting (5). This proves nonvanishing without assuming a
generic position of the four changes of basis.

## The exponent gap

There is a saving in the two determinants containing all three
ordinary columns. For $i<j<l$,
$$
 |\det(L_i,L_j,L_l)|<10^{25} t_i t_j^2 t_l^3 .
$$
Indeed change by $P$ as above. Congruence by $P$ multiplies the
three-rowed determinant by $c^3$. After removing the three factors
$K^2 t_h^2$ the columns are bounded by $6/t_h,280,8000t_h$ in
row $h$. This gives the claimed bound since
$6\cdot6\cdot280\cdot8000 K^6/c^3<10^{25}$.
Expand along the special column, whose row $h$ has coefficient sum
at most $10^{14}t_h^j$ with $j=3$ for $d_0$ and $j=5$ for $Z'$.
Sort the powers $1,2,3,j$ against the increasing $t_i$, then divide
by $g$. Including the factor $4^3$ on the ordinary columns gives
$$
      |d_0|<10^{42}t_3 T^3,\qquad
      \|Z'\|_1<10^{42}t_3 T^5.
$$
Each entry of $W'$ has coefficient sum below
$10^{58}t_2t_3T^5$ by the earlier estimate. Consequently the
nonzero quadratic in the singular case or the quartic (6) in
the nonsingular case has coefficient sum below
$10^{103}t_3^2 T^{10}$. For the quartic use
$100\cdot10^{100}+744^2\cdot10^{84}<10^{103}$ and $t_2\le T^2$.

The maximum coordinate of a primitive integral zero of a nonzero
homogeneous binary form is bounded by its coefficient maximum.
Remove any factors $p,q$ and use the rational root test, treating
a zero coordinate separately. Hence
$$
      \sqrt z<\sqrt{k_1/2}\le |A|_\infty<10^{103}t_3^2 T^{10}.
$$
Taking decimal logarithms proves (1).

The [checker](../checks/ray24/digit_agent_window.py) verifies the
changes of coordinates, the derivative, the elementary divisor
calculations and the determinant inequalities. This argument needs
four distinct exponents in one pair. It does not exclude the first
solution in such an interval.
