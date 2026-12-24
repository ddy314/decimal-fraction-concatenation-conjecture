# Decimal splitting in the intersection problem

The [joint lattice](a2-ray24-intersection.md) and the
[angular projection](a2-ray24-pencils.md) both lead to equations in
a primitive pair and $z=10^E$. Here the primitive pair has size
about $\sqrt z$. The following estimates are unconditional. They
include some planes on which the determinant is irreducible over
$\mathbb Q$, and some with a repeated determinant zero.

## Weighted quartic estimate

Give $x,y,Z$ weights $1,1,2$. Let
$$
       P=H(x,y)+ZG(x,y)+cZ^2
$$
be irreducible over $\mathbb Q$, with integral coefficients, $H,G$
binary forms of degrees four and two, $c\ne0$. Let
$B\ge\max(10^{12},16\|P\|_1)$ be an integer. For a primitive pair $A$
suppose
$$
 P(A,z)=0,\qquad z^{1-\beta}/3\le |A|_\infty\le3z^\beta .
$$
Suppose $H=fg$ with coprime nonconstant integral forms. With powers
kept in their respective factors we have

| Degree partition | $\beta$ | Bound |
|---|---:|---:|
| $1+3$ | $.52$ | $z<B^{1000}$ |
| $2+2$ | $.52$ | $z<B^{101}$ |
| $2+2$ | $.50$ | $z<B^{75}$ |

As in the [plane-curve estimate](a2-ray24-fibres.md), assign each of
2 and 5 to the factor of larger valuation at $A$. At a tie either
choice works. Put $i=\deg f$, after choosing a group whose assigned
share of $\log z$ exceeds $i/4$. Call a lower bound on that share
$\alpha$. If $i=1,2,3$, respectively, we can take $.30102,.69896,1$.
The homogeneous resultant $R$ satisfies
$$
  0<|R|\le \|f\|_1^{4-i}\|g\|_1^i\le B^{\max(i,4-i)} .
$$
Indeed $\|f\|_1\|g\|_1\le16\|H\|_1$ by dehomogenizing and applying
the Mahler measure bound. The adjugate of the homogeneous Sylvester
matrix and primitivity of $A$ give
$\min(v_p(f(A)),v_p(g(A)))\le v_p(R)$, even for a factor at
infinity. For every prime assigned to $f$ this bounds $v_p(g(A))$.

### A recurrence with small coefficients

Seek $Q=\sum_j Z^j Q_j(x,y)$ of weight $N$ which is not a multiple
of $P$ and satisfies
$$
                 g^r Q\equiv 0\pmod{(P,Z^r)}                    \tag{1}
$$
over the integers. Use $Q_0=fU_0$, $U_{-1}=0$, and impose
$$
       g^j Q_j=f U_j+G U_{j-1}+cg U_{j-2}\quad (1\le j<r).
                                                                    \tag{2}
$$
Here $Q_j$ has degree $N-2j$, interpreted as zero for negative
degree, and $U_j$ has degree $N-i+(2-i)j$. Comparing coefficients
in $P\sum_{j<r}g^{r-1-j}U_j Z^j$ gives (1).

Restrict $U_0$ to a monomial complement to the multiples of $g$ in
its degree, and $Q_j$ for $j>0$ to a monomial complement to the
multiples of $H$. Such complements exist by taking nonpivot columns
after row reduction over $\mathbb Q$. Thus any nonzero solution gives
a nonzero $Q$ not divisible by $P$. Otherwise its first nonzero
coefficient would have to be divisible by $H$, and if $Q=0$ then
(2) forces every $U_j=0$. The dimensions for $U_0$ and $Q_j$,
$j>0$, are $4-i$ and $m_j=\min(4,\max(N-2j+1,0))$.

Put $w_j=\lceil j/2\rceil$, $b_j=N+1+(2-i)j$. For $j\ge1$ the
system uses $b_j$ equations, $b_j-i$ coefficients of $U_j$ and
$m_j$ coefficients of $Q_j$. For the choices below $r>N/2$ and
the excess of variables over equations is $2N-ir$.
Use integer boxes starting at zero with upper endpoints
$$
     B^{u+w_j}\quad\text{for }U_j,\qquad
     B^{u+1+w_j-j}\quad\text{for }Q_j\ (j>0).
$$
Each coefficient of (2) moved to one side has modulus at most
$4B^{u+1+w_j}$, since $w_j-w_{j-2}=1$ for $j\ge2$.
If $D=\sum_{j=1}^{r-1} b_j$, the ratio between the input count
and the number of possible outputs is at least $B^h/9^D$ with
$$
 h=u(2N-ir)-
 \sum_{j=1}^{r-1}\big((1+w_j)b_j-w_j(b_j-i)-(1+w_j-j)m_j\big).
$$

| $\beta$ | $i$ | $N$ | $r$ | $u$ | $D$ | $h$ | $b$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $.52$ | 1 | 7 | 13 | 228 | 174 | 16 | 1000 |
| $.52$ | 2 | 6 | 5 | 20 | 28 | 4 | 101 |
| $.52$ | 3 | 5 | 3 | 12 | 9 | 1 | 66 |
| $.50$ | 2 | 5 | 4 | 12 | 18 | 2 | 75 |

The ratio exceeds one. Subtract two inputs with identical outputs.
The resulting polynomial has $\|Q\|_1\le 2N B^{u+1}$, including
the multiplication by $f$ in $Q_0$.

### Bounding the integer point

If $Q(A,z)\ne0$, then $z^r$ divides $g(A)^r Q(A,z)$ by (1).
It follows that
$$
 z^{r\alpha}\le |R|^r |Q(A,z)|
       \le B^{r\max(i,4-i)+u+2} z^{\beta N}.
$$
In each row the exponent on $B$ is less than $b(r\alpha-\beta N)$.
If $Q(A,z)=0$, take the resultant of $P,Q$ in $Z$. It is a
nonzero homogeneous binary form by irreducibility, the nonzero
constant leading coefficient $c$, and weighted homogeneity.
The rational root test gives, with $n=\lfloor N/2\rfloor$,
$$
 z^{1-\beta}\le 3|A|_\infty\le
   3(n+2)!\|P\|_1^n\|Q\|_1^2
      \le B^{n+2(u+1)+1}<B^{b(1-\beta)} .
$$
The [integer checks](../checks/ray24/weighted_fibres.py) verify all
four budgets and the recurrence, including repeated factors.

## Rank three of the joint count

Use the [notation of the double cover](a2-ray24-double-cover.md).
If $V$ projects onto $(U,z)$, maximal minors give
$$
       DW=M(A)+zC,\qquad
       P=4DZ^2-[vv^t,C]Z-[vv^t,M(v)],\quad v=(x,y)^t
$$
with $D>0$ and all entries and coefficients bounded by $H'$.
Here $P(A,z)=0$ and $\|P\|_1\le 20H'$. If $K\le z^{.02}$ then
$|A|_\infty$ is between $z^{.48}/2$ and $z^{.52}$.
For irreducible $P$ take $B=10^{12}H'$. For $E\ge2418706$,
$$
  H'>\begin{cases}
      z^{1/1100} &\text{if the binary quartic has a }1+3
                    \text{ coprime partition},\\
      z^{1/102} &\text{if it has a }2+2\text{ coprime partition}.
      \end{cases}
$$
The rank-three count in [the joint estimate](a2-ray24-intersection.md)
therefore satisfies $N<112000 K^2 z^{1-\delta}R_0^3$ in these
cases, with the respective exponent $\delta$ above. No assumption
on the smoothness of the double cover is needed.

## Angular planes

Now use the notation of the [angular pencils](a2-ray24-pencils.md)
at the exact exponent. Suppose the first row projection of the
plane is invertible. Write $U=(u,v)^t$, $V=(n,m)^t$ and
$U=(a^2-b^2,2ab)^t$ at the candidate. By the minors of the plane,
$D_0V=L_0U$ on the plane with $0<D_0\le H$ and entries of $L_0$
bounded by $H$. The congruence modulo $z/(2g)$ gives
$$
 DV=LU+zC,\qquad D=2gD_0,\quad L=2gL_0,\quad
 C\in\mathbb Z^2,\qquad |C|_\infty\le82gH.
$$
Indeed $|V|_\infty<29z$, $|U|_\infty<6z$. With
$U(x,y)=(x^2-y^2,2xy)^t$ form the polynomial
$$
 P=10\det(U,LU)+10Z\det(U,C)+125DZ(x^2+y^2)-1488DZ^2 .        \tag{3}
$$
The sign of each term follows from
$\det(U,V)=744z^2/5-(25/2)zk$. Thus $P(a,b,z)=0$ and
$\|P\|_1<10^4gH$. Use $B=10^{12}gH$, $\beta=.50$, which is
permitted by $5z<a^2+b^2<6z$.

**Conclusion.** If (3) is irreducible and its binary quartic has
a coprime $2+2$ partition, then for $E\ge2418706$
$$
           gH>z^{1/80},\qquad
           N<32D_0^* M R_*^2 z^{-1/80}.                       \tag{4}
$$
Here $D_0^*$ denotes the fixed multiplier in the
[centred projection](a2-ray24-angular-rank.md), unrelated to the
plane minor $D_0$. As in the pencil argument the same bound on $gH$
gives a lower bound $z^{1/80}$ on the largest minor of any pair of
angular relations whose plane and associated lift pass the tests.

### Detecting the new cases

Set $F(u,v)=\det((u,v)^t,L(u,v)^t)$. This is the determinant on
the plane up to a nonzero scalar and change of coordinates.
A nonsplit irreducible $F$ automatically has invertible first
projection, since the kernel of that projection would give a
rational determinant zero.

* If $F$ is irreducible, take a point $(u:v)$ of $F=0$ over its
  quadratic field $K$. The quartic has the required partition exactly
  when $u^2+v^2$ is a **nonzero square** in $K$. Indeed the preimage
  under $(x:y)\mapsto(x^2-y^2:2xy)$ is obtained by solving
  $v x^2-2u xy-v y^2=0$. Here $v\ne0$. Two distinct $K$-points
  give two separate pairs of conjugate points over $\mathbb Q$.
  A nonsquare gives a single orbit of length four. A zero
  discriminant gives just one double orbit.
* If $F$ is a nonzero multiple of $(p u+q v)^2$, the quartic
  splits into two coprime squared linear factors precisely when
  $p^2+q^2$ is a square over $\mathbb Q$. This follows from the
  same quadratic formula, including the two coordinate roots
  when $p=0$.

For example $F=u^2-3v^2$ pulls back to
$(x^2+4xy+y^2)(x^2-4xy+y^2)$, and $F=v^2$ pulls back to
$4x^2y^2$. With $D=1,C=0$ the polynomials (3) in both examples
are irreducible. These examples distinguish the tests on forms,
without asserting that a ray solution realizes either plane.

The [second fibre test](a2-ray24-octic.md) also uses the fixed determinant or Gaussian norm remainder. It covers some cases with irreducible binary quartic.

The partition is required on the chosen model. If (3) factors,
its component through the point may have a single zero orbit.
The estimate also leaves the nonsplit cases of the quadratic
formula and higher ranks of the centred images open.
