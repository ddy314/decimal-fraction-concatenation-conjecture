# A bounded ternary search on each sign branch

Fix $E\ge3$ and a [fourth-precision root](a2-ray24-fourth-root.md) $R$.
Put $z=10^E$, $A=2639$, $D=3264$ and
$$
 d=A z^2/4-31,\quad C=744z^2/5,\quad h=25z/2,\quad
 H=C^2/18,\quad G=hC/3=620z^3 .
$$
We allow the constant on the right of the branch congruence to vary.
For **all** integers $k,X,j$ satisfying
$$
                     RX-dk+3G j\equiv0\pmod H                 \tag{1}
$$
take the vectors
$$
     v=(a,b,t)=\left(\frac{k}{C},\frac X C,
                         25j-\frac{A z k}{2C}\right).
$$
They form a lattice $L_R$. Use the fixed quadratic form and metric
$$
 q(v)=A(31a^2+b^2)-t^2,\qquad
 \|v\|^2=A(31a^2+b^2)+t^2 .
$$

**Theorem.** In each odd residue class of $j$ modulo $2A$ there is
at most one vector in $L_R$ satisfying
$$
            q(v)=-D,\qquad -74\le t<0,\qquad 3\nmid k.          \tag{2}
$$
There is no size condition on $k$ in this assertion. In particular
the test can keep every $j\equiv-1\pmod{5278}$ at once.

Every original solution occurs in this class. In the other direction,
if this one vector exists, test the original windows, integrality and
coprimalities for $k,N=(X+30zk)/31$ and the third numerator.
Passing those tests suffices. The outstanding problem is to exclude
the band $5z<k<174z/31$ together with the remaining tests for this
vector. Its first coordinate must be of order $1/z$ even though (2)
only bounds it by a constant.
For the original point the [scalar rotation](a2-ray24-compact-direction.md)
gives an effective lower bound on the coefficient height of every
additional projective equation on a fixed quadric.

## A fixed volume and a fixed norm

The index of (1) in the integer triples is $H$ since $R$ is a unit.
Thus the Euclidean covolume in $(a,b,t)$ is $25H/C^2=25/18$.
For every vector,
$$
 9q(v)= A\frac{X^2-dk^2+6G j k}{2H}-5625 j^2.                  \tag{3}
$$
The fraction is integral. Indeed $X-Rk$ is a multiple of $G$
by (1), $H/G\in\mathbb Z$ and $G^2=2h^2 H$. Now expand
$$
 X^2-dk^2+6Gjk=(X-Rk)^2+2k(RX-dk+3G j)+(d-R^2)k^2
$$
and use $2H\mid R^2-d$.

The form $q$ is anisotropic over $\mathbb Q$. In a primitive integral
zero, $13\mid t$. Since $13$ divides $A$ just once, reduction after
division by $13$ gives $31a^2+b^2\equiv0\pmod{13}$. As $-31$ is
a nonsquare there, $13$ divides both remaining entries as well.
Thus every nonzero vector has $\|v\|\ge1/3$. In the displayed metric
the covolume is $25A\sqrt{31}/18$. Consequently these lattices stay
in a compact set and the number of vectors to inspect in
$$
                     \|v\|^2\le2\cdot74^2-D=7688             \tag{4}
$$
is bounded independently of the exponent, by packing balls of radius
$1/6$. This bounds the number of vectors, not the bit cost of reduction.
Condition (2) implies (4). Moreover (3) on this norm forces
$j^2\equiv1\pmod A$ since $D=A+625$. There are eight classes
modulo $A=7\cdot13\cdot29$.

For an original solution take $j=-1$. The
[conic](a2-ray24.md#four-local-sign-choices) gives (1) and $q(v)=-D$.
We have $3\nmid k$ from $3\nmid N$ and the original polynomial
modulo 3. The [sharper bound](a2-ray24.md#opposite-sign-branches-cannot-both-contain-a-solution)
$k<5.49z$ gives
$$
          -74<-25-\frac{5A\cdot5.49}{1488}<t<0.
$$
Conversely, at (2) with the original window $5z<k<174z/31$,
$$
      -50<-74+\frac{5A\cdot5}{1488}
      <25j=t+\frac{5A k}{1488 z}
      <-\sqrt D+\frac{5A\cdot174}{1488\cdot31}<0.
$$
Here $t\le-\sqrt D$ by the norm equation. This forces $j=-1$,
so (3) gives exactly $X^2-dk^2-6Gk=-C^2$.
Also $31\mid X+30zk$ by (1) and $R\equiv z\pmod{31}$.

## Separation on the negative sheet

In fact, for two distinct vectors $v_1,v_2$ as in (2) with $t_i<0$
but **without** the lower bounds on $t_i$, and with both $j_i$
in the same odd class modulo $2A$, we have
$$
              n=\frac9A q(v_1-v_2)\in\mathbb Z,\qquad n\ge32. \tag{5}
$$
Integrality follows from (3) for the difference. Positivity follows
because the map $x\mapsto-\sqrt{D+|x|^2}$ has gradient of norm
strictly less than one on every bounded ball. Apply it with
$x_i=(\sqrt{31A}a_i,\sqrt A b_i)$. When both $t_i\ge-74$,
$$
       n\le\frac9A |x_1-x_2|^2\le\frac{36(74^2-D)}A<31.
$$
Thus (5) proves the theorem.
For the original fixed offset $j_1=j_2=-1$, the
[Pell determinant](a2-ray24-angular-effective.md#uniform-estimate-and-applications)
even forces $n$ to tend effectively to infinity with $E$.

### At 2 and 5

At either prime take the exact local root $\rho^2=d$ lifting $R$
modulo the local part of $H$. At 2 this uses $R^2\equiv d\pmod{2H}$.
For each vector of $L_R$ write
$$
 X=\rho k-3G j/\rho+H l,\qquad l\in\mathbb Z_p .
$$
The parameter $l$ is linear in the three entries. By (3),
$$
 \frac9A q(v)=\rho k l+
   \left(\frac{9h^2}d-\frac{5625}A\right)j^2
       -\frac{3G}{\rho}jl+\frac H2 l^2 .
$$
The terms involving $h^2,G,H/2$ vanish modulo 16 at 2
and modulo 25 at 5, already at $E=3$. At 2, $j_i$ odd gives
$\rho k_i l_i\equiv-9\pmod8$ for each of the two vectors.
At 5 we have $\rho k_i l_i\equiv-9\pmod{25}$. Thus the $k_i$ are
units in both cases. Set $r=k_1/k_2$ and $J=j_1-j_2$. For the
difference we get
$$
 \begin{aligned}
 n&\equiv 9(r+r^{-1}-2)-\frac{5625}A J^2\pmod{16},\\
 n&\equiv 9(r+r^{-1}-2)\pmod{25}.
 \end{aligned}
$$
In the first line $k_1-k_2$ is even so knowing each $l_i$ modulo 8
suffices. Running over units $r$ and even $J$ gives
$$
 n\bmod16\in\{0,4,12\},\qquad
 n\bmod25\in\{0,2,7,12,14,17,22\}.
$$
The only positive possibility below 32 is $12$.

### At 3

Write $K=k_1-k_2$, $Y=X_1-X_2$. By (3) on the individual vectors,
$9\mid X_i^2-dk_i^2+6G j_i k_i$ since $3\nmid 2HA$.
If $3\mid n$, (3) for the difference gives $Y^2\equiv dK^2\pmod3$.
As $d\equiv1\pmod3$ and $k_i$ are units, the signs of
$X_i/k_i$ modulo 3 must agree. Choose the corresponding lift
$\lambda^2\equiv d\pmod9$. Then
$$
              X_i\equiv\lambda k_i-3G j_i/\lambda\pmod9.
$$
Indeed the right side has the required square and sign. Subtracting
gives the same formula for $(Y,K,J)$, hence
$9\mid Y^2-dK^2+6GJK$. Now (3) for the difference gives $9\mid n$,
excluding 12.

## Reproduction

The [checker](../checks/ray24/compact.py) uses PARI only to find
an integral change of basis and checks its determinant. It enumerates
(4) by integer square roots after completing three squares. For
$3\le E\le15$ it also enumerates an enclosing box from the inverse
Gram matrix. Across the 392 branches for $3\le E\le100$, there are
53,736 nonzero vectors in (4), six with $q=-D$ and $t<0$ and none
passing the residue and unit tests for the class $-1$. The verifier
also checks the small residue tables in the proof of (5).

The relaxed test really can have a point. At $E=2047$ take the
fourth root in the checker's enumeration (both local lifts negated).
The two enumerations find the same vector satisfying (2) with
$j\equiv-1\pmod{4A}$ and $k\equiv1\pmod4$. It has
$$
  0.105<a<0.106,\quad -0.118<b<-0.117,\quad
  5.56z<j<5.57z .
$$
These are exact interval checks. In particular $31k>174z$.
The first coordinate restriction cannot simply be dropped.
