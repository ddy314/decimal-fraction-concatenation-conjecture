# Three independent relations on the angular coordinates

This section is elementary. It uses one extra digit block of a
determinant which vanishes modulo the full working modulus.

Take a solution at $z=10^E$ and put $M=z/2$. In the
[Gaussian coordinates](a2-ray24-angular.md#projection-of-the-exact-solution)
form the matrix and the lattice
$$
  Y=\begin{pmatrix}u&v\\n&m\end{pmatrix},\qquad
  \mathcal R=\{C\in\mathbb Z^{2\times2}: C\cdot Y=0\bmod M\},
$$
where the dot product pairs entries, in row order. The necessary
identities are
$$
 \begin{gathered}
 u=a^2-b^2,\quad v=2ab,\quad u^2+v^2=k^2,\qquad k=a^2+b^2,\\
 \gcd(a,b)=1,\quad \gcd(k,10)=1,\quad 5z<k<6z,\quad
 |Y|_\infty<29z,\\
 \det Y=(2976/5)M^2-25Mk.                              \tag{1}
 \end{gathered}
$$
Primitivity also follows from $g^2\mid C+iX-hk$ in the
[descent](a2-ray24.md#a2-g25). A rational prime dividing both
$a,b$ would divide $k,X$. In particular $Y$ is primitive modulo $M$
and $\mathcal R$ has index $M$.

**Theorem.** The largest absolute three-rowed minor of any three
independent rows of $\mathcal R$ is at least
$$
                   \boxed{5^{E/2}/2000.}                  \tag{2}
$$
For example their sup norms have product at least $5^{E/2}/12000$.
The third sup-norm minimum exceeds $z^{.116}$ for $E\ge2418706$.
This does not require the two [spectral](a2-ray24-angular.md)
[estimates](a2-ray24-root-projection.md).

## A line modulo a divisor

First suppose that $g\mid M$ is positive, $q=M/g$, and
$$
                Y\equiv t R\pmod q,qquad
                R\in\mathbb Z^{2\times2},\quad \gcd(t,q)=1,
                \quad H=|R|_\infty\ge1 .
$$
We prove $gH\ge5^{E/2}/2000$. Assume the contrary. Since $\det Y$
is divisible by $M$, we have $q\mid\det R$. But $2H^2<q$, so
$\det R=0$ over the integers.

Write $Y=tR+qD$ and use $[R,D]=\det(R+D)-\det R-\det D$.
The integer
$$
 L=[R,D]=[R,Y]/q
$$
satisfies $|L|\le232gH$ by (1). Taking the determinant, multiplying
by five and dividing by $q$ gives
$$
       5tL\equiv-125g k\pmod q,\qquad
       k^2\equiv t^2(R_{11}^2+R_{12}^2)\pmod q.              \tag{3}
$$
Write $q_p,g_p$ for the $p$-parts of $q,g$. We have
$q_5>125g_5$ since $g_5\le g<5^{E/2}/2000$. Thus $g_5\mid5tL$.
Multiplying the first congruence in (3) by $5tL-125gk$ preserves
the extra factor $g_5$ at 5. Squaring the second pair of entries
as in (3) and cancelling the unit $t^2$ gives
$$
 5^E=q_5g_5\mid (5L)^2-(125g)^2(R_{11}^2+R_{12}^2).
$$
The absolute value of the right side is less than $(1400gH)^2<5^E$.
Consequently
$$
 B=-5L/(125g)\in\mathbb Z,\qquad
 B^2=R_{11}^2+R_{12}^2,\qquad q\mid125g(k-tB).               \tag{4}
$$
The rational square root is integral. Also $B\ne0$, since
$k\equiv tB\bmod 5$ and $k$ is a unit.

## Recovering the same direction

By (3) and (4), $q_5\mid k-tB$ since $k+tB$ is a unit at 5.
If $q_2\ge4g_2$, then $4\mid k-tB$ and $k+tB$ has order one
at 2, giving $q_2/2\mid k-tB$ as well.

Let $A=(a,b)^t$ and form
$$
    P=\begin{pmatrix}B+R_{11}&R_{12}\\R_{12}&B-R_{11}\end{pmatrix}.
$$
This is a nonzero rank-one matrix with entries bounded by $3H$.
Use a nonzero integral row $f$ annihilating $P$ of size at most
$3H$, obtained from a nonzero column. The first row of $Y$ and the
recovered sign give $2AA^t\equiv tP\bmod q_5$, and modulo $q_2/2$
if $q_2\ge4g_2$. Hence $q_5\mid fA$ and in the latter case
$q_2/4\mid fA$ too, by primitivity. On the other hand
$$
                  0<|fA|\le6H\sqrt{6z}.
$$
Indeed $fA=0$ would imply $3H\ge |A|_\infty>\sqrt{5z/2}$.
If $q_2\ge4g_2$, then $q/4\le |fA|$ forces
$gH\ge\sqrt z/(48\sqrt6)$. Otherwise $g_2\ge2^{E/2}/2$,
and $q_5\le |fA|$ gives
$gH\ge5^{E/2}/(12\sqrt6)$. Both contradict the assumption.

## Passing from minors to a line

Let $V$ be the row of signed maximal minors of the three relations,
arranged as a matrix in the same order as $Y$. Then
$$
           V_iY_j-V_jY_i\equiv0\pmod M
$$
for every pair of entries. Indeed, on deleting column $i$ from the
relation matrix, multiply the congruences by the adjugate of the
remaining square matrix. The identity holds without dividing by
any minor. Since $Y$ is primitive modulo $M$, this gives
$V\equiv cY\bmod M$ for a scalar $c$, by taking a linear combination
of the entries of $Y$ equal to one modulo $M$. Set $g=\gcd(c,M)$.
Then $R=V/g$ is integral and satisfies the line congruence modulo
$M/g$ with $t$ inverse to $c/g$ there. Since $gH=|V|_\infty$ this
proves (2).

## A bound for the joint count when the angular image is a line

At the exact centre take the [common residues](a2-ray24-returns.md)
and the bounds $K=4400$ of the [minima argument](a2-ray24-minima.md).
The vector $2639h(U,W)/z$ is within $R_0$ of the integer lattice
in the sup norm, with $R_0=2639\cdot384 K^2\epsilon$.
There is an absolute integer $D_0$ such that the same residues
satisfy
$$
            \|D_0 hY/M\|_\infty\le 10^{26}R_0,              \tag{5}
$$
where the left norm now means distance to the nearest integral matrix.

Indeed write $40(A_0,B_0)=C(A,B)$ as in the
[Gaussian projection](a2-ray24-angular.md#projection-of-the-exact-solution).
The bounds $|A_0|_\infty<3\sqrt z$, $|B_0|_\infty<180z^{3/2}$
and Cramer's rule give $|C|_\infty<4\cdot10^7$. Apply simultaneous
congruence by $C$ to both symmetric matrices. The results are
$1600 U_0,1600 W_0$. Taking the two traceless coordinates of the
first gives $1600(u,v)$. Taking them on the difference with multiplier
$2639$ gives $1600\cdot(5952/5)(-m,n)$. Thus
$D_0=2639\cdot800\cdot5952$ works after multiplying the first
pair by $5952$ and the second by five. The entrywise amplification
is bounded by $8(4\cdot10^7)^2\max(5952,5\cdot2640)<10^{26}$.

If the centred matrices in (5) span at most a line, put
$R_*=10^{26}R_0$. There are at most
$$
          2D_0\left(1+4000 M R_*/5^{E/2}\right)              \tag{6}
$$
common residues. To see this let $R$ be the primitive integral
generator of the line, $H=|R|_\infty$. Each centred hit is $bR/M$
with integral $b$. For $g=\gcd(M,\{D_0h\})$ a Bézout combination
gives $gY\equiv b_0 R\bmod M$. Primitivity gives $g\mid b_0$,
and $b_0/g$ is a unit modulo $M/g$. Apply the line estimate.
Every $b$ is divisible by $g$, so there are at most
$1+2M R_* /(gH)$ choices. Each hit has at most $2D_0$ preimages
modulo $z$ since $Y$ is primitive modulo $M$. If all hits are zero
the same bound holds directly. Equation (6) does not yet bound the
higher-dimensional angular images.

The [checks](../checks/ray24/angular_rank.py) verify the determinant
identities, the reduction of minors and the numerical constants.
