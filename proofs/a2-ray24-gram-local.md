# A single congruence on the rotation at both decimal primes

Use the [rotated integral entries](a2-ray24-gram-elimination.md#eliminating-the-trace)
$g=6400(D,M,F)$ of a solution, with $E=3n+t\ge 4$, $q=10^t$,
$0\le t\le2$, $z=10^E$. Work at the places over 2 and 5 where
$\pi=(1+u s)(1+2v s)/2$ is a unit, with $s^2=-31$,
$u,v\in\{1,-1\}$ and $W=\pi^{4n}$. Suppose
$$
                 z\mid a g_1+b g_2+c g_3 .                      \tag{1}
$$
We give three tests valid in every coefficient range. They concern one
row on the rotation, in contrast with the [test using two rows at
5](a2-ray24-gram-congruences.md). The original solution itself gives a
row with large moving coefficients by the trace identity. Existence
of a small row is an additional condition.

## Allowable discriminants

For a primitive row $(a,b,c)$ and $E\ge40$, put
$D_0=b^2-4ac$. Then $D_0\ne0$. Define $e_2,e_5$ by
$$
\begin{array}{c|ccc}
 t&0&1&2\\ \hline
 e_2&11&9&5\\
 e_5&1&1&3
\end{array}
$$
The following conditions are necessary.

* $v_2(D_0)$ is even and at most $2e_2+2$, or equals $2e_2+3$.
  The signed odd part is $1\bmod4$. If $v_2(D_0)\le 2e_2-2$
  it is $1\bmod 8$.
* If $v_5(D_0)<2e_5$, the order is even and the unit part
  is a square modulo 5.

Thus for example any primitive row with $v_2(D_0)\ge26$
is excluded simultaneously on all signs and remainders $t$.

## A square test and a bounded list of residues

For any integer row off the trace direction $(1,0,31)$, put
$$
\begin{aligned}
 B_\pm&=31a-c\mp s b,& B_h&=2(31a+c),\\
 L&=1600\cdot2639q^2,& B_0&=-6400\cdot124,&
 \mathcal C&=124(6400\cdot744q^2/5)^2,\\
 U_p&= B_h L/W + B_+ B_0/W^2 + B_-L^2/B_0,&
 V_p&= B_-\mathcal C/B_0 .
\end{aligned}
$$
The subscript specifies the chosen local embedding, with
$v_p(p)=1$. In particular $V_p\ne0$. Write
$$
 w_p=v_p(B_-),\quad d_p=v_p(V_p),\qquad
 d_2=14+4t+w_2,\quad d_5=4t+w_5 ,
$$
and
$$
             m_2=E+2-d_2,\qquad m_5=E-d_5 .
$$
If $m_2\ge3$ and $m_5\ge1$, (1) is equivalent at a solution to
the following conditions on $k$ at both primes:
$$
       v_p(U_p)=d_p,\qquad k^2\equiv V_p/U_p\pmod{p^{m_p}}.     \tag{2}
$$
In particular $V_2/U_2$ must be $1\bmod8$ and $V_5/U_5$ a
nonzero square modulo 5. These local tests are sufficient for
the existence of a unit $k\equiv1\pmod4$ satisfying (2), without
the other equations of the ray. For the actual equation use
$k\equiv1\pmod4$ from Gaussian descent.

All such integers occupy two residue classes modulo
$$
       M=2^{m_2-1}5^{m_5},\qquad
       z/M=2^{13}10^{4t}2^{w_2}5^{w_5}
       \le 2^{13}10^{4t}\big((31a-c)^2+31 b^2\big).             \tag{3}
$$
Indeed a square unit modulo $2^m$, $m\ge3$, has four roots.
Exactly two are $1\bmod4$, and those differ by $2^{m-1}$.
At 5 there are two simple lifts. Combine by CRT.
The product of the two prime powers of $B_-$ divides its
rational norm. The number of integers to check in the original
interval $5.39z<k<5.49z$ is thus at most $2\lceil z/(10M)\rceil$,
independent of $E$ for a fixed row. Integrality, sign, coprimality
and the other real conditions still have to be tested.

**Periodicity.** For fixed signs, $t$ and row, the condition on
$E$ that (2) admit such a unit is periodic in $n$ as soon as
$m_2\ge3,m_5\ge1$. One period is
$$
   2^{d_2-1-\min(7+2t,10)}5^{\max(0,d_5-2)} .                 \tag{4}
$$
This applies only to local solvability, not to the individual
residues modulo the increasing $M$. In fact $U_p$ is needed
only modulo $2^{d_2+3}$ or $5^{d_5+1}$. The two varying terms
each have valuations at least $\min(7+2t,10)$ or $2$, respectively.
The multiplicative increments $\pi^4$ are $1\bmod16$ at 2 and
$1\bmod5$ at 5, so the binomial formula gives (4). In the trace
direction use $g_1+31g_3$ directly. It has orders $6+2t,2+2t$.


## Precision and normalization

Put $h=g_1+31g_3$, $\delta_\pm=g_1-31g_3\pm2s g_2$.
The rotation gives
$$
 h=Lk+6400\cdot3720 q^2 z,\qquad
 W\delta_+=z^2h/q^2+6400(-62k+2sX),\qquad
 \delta_+\delta_-=h^2-\mathcal C.
$$
Here $X-sk$ has orders at least $2E-3,2E$, respectively. In
particular $h/(Lk)$ and $W\delta_+/(B_0 k)$ are both
$1\bmod p^E$ at the two primes. For the second ratio the loss
at 2 is at most four from $2E$, which is why we assumed $E\ge4$.
The exact orders are
$$
\begin{array}{c|cccc}
    &h&\delta_+&\mathcal C&\delta_-\\ \hline
 2&6+2t&10&24+4t&2+4t\\
 5&2+2t&2&2+4t&4t
\end{array}                                                     \tag{5}
$$
since the terms of $h^2-\mathcal C$ have unequal orders at either
prime. Consequently in the third term below we may use
$\delta_-\equiv (L^2 k^2-\mathcal C) W/(B_0 k)$ to the full
relative precision $p^E$. We have
$$
 \begin{split}
 124(a g_1+b g_2+c g_3)&= B_h h+B_+ \delta_+ + B_- \delta_-,\\
 124(a g_1+b g_2+c g_3) k/W
     &\equiv U_p k^2-V_p\pmod{p^{E+v_p(124)}} .
 \end{split}
$$
The minimum order of the three substituted terms is at least
$v_p(124)$ by (5). As both $k$ and $W$ are units, this proves
the equivalence in (2), including its extra two bits at 2.

For the discriminant test the primitive normalization is important.
Write $l_p=v_p(g_3)$. Then
$$
\begin{array}{c|ccc}
 t&0&1&2\\ \hline
 l_2&0&4&10\\
 l_5&0&2&2
\end{array}
\qquad
         v_p(g_1),v_p(g_2)\ge l_p .
$$
Use $124g_3=2h-\delta_+-\delta_-$ and (5), and the corresponding
formulas for $4g_1,4s g_2$. Except at $p=2,t=2$, the unique
dominant term for $g_3$ is one of the two $\delta$ terms.
In that last case, modulo 8 after division by $2^{10}$, we get
$h/2^{10}\equiv-k$, $\delta_+/2^{10}\equiv k$ since $W\equiv1$,
and $\delta_-/2^{10}\equiv k$ by the determinant. The combination
for $124g_3$ after division is $4\bmod8$, giving the table.

Set $x=g_2/g_3$ and $y=(6400\cdot744 q^2/5)/g_3$.
Then $x$ is integral locally, $v_p(y)=e_p$ and
$g_1/g_3=x^2+y^2$. If $p\mid a$, then $b$ is a unit by (1) and
primitivity, so $D_0$ is a square unit locally. If $p\nmid a$,
$$
          D_0\equiv(2ax+b)^2+(2ay)^2
                    \pmod{p^{E-l_p+v_p(4)}} .                \tag{6}
$$
At 5 an order below $2e_5$ can come only from the first square.
At 2 the second term has order $2e_2+2$. For two unequal square
orders the smaller is the order of the sum, and the odd part is
$1\bmod4$. If their orders differ by at least four, the odd part
is $1\bmod8$. At equal orders the sum gains exactly one bit and
the odd part is $1\bmod4$. For $E\ge40$ the precision in (6)
suffices even at order $2e_2+3$. This proves the discriminant
conditions.

The [checker](../checks/ray24/gram_local.py) tests (2) against the
unreduced formulas on lifted local conic points, checks (3) and (4)
and exercises the discriminant cases. These are local tests. They
do not imply that an exponent surviving (4) has an integer solution.

## How many exponents can pass?

There is a uniform restriction on the period, independent of the row
height. For fixed signs, $t$ and non-trace row, the admissible $n$
from the square test lie in **at most two residue classes** modulo
$16$ if $u=v$, or modulo $8$ if $u=-v$. This bounds the fraction
passing in complete periods by $1/8$ or $1/4$, respectively. A single
enlarged period can be taken if necessary.

Indeed at 2 set $r=B_0/L$, $\gamma=\mathcal C/L^2$. Here
$v_2(\gamma)=12$. Condition (2) implies
$$
      v_2(G(W))\ge15,\qquad
 G(T)=(1-\gamma)T^2+(B_h/B_-)rT+(B_+/B_-)r^2.
$$
To see this multiply $U_2/V_2-1$ by $\gamma W^2$.
The coefficients may have denominators, but the leading one is a unit.
For three distinct values $W_i$ satisfying the bound, interpolation
of the leading coefficient gives
$$
       1-\gamma=\sum_i\frac{G(W_i)}{\prod_{j\ne i}(W_i-W_j)} .
$$
We have $v_2(\pi^4-1)=4$ for $u=v$ and $5$ otherwise, by reducing
$s\equiv 17u\pmod{32}$ in the unit embedding and checking $\pi$ modulo
16. The binomial formula now gives
$v_2(W_i-W_j)=v_2(\pi^4-1)+v_2(n_i-n_j)$.
Three distinct residue classes as above would make every difference
have order at most seven. All three summands would then have positive
order, a contradiction.

For an example showing that this test permits infinite progressions,
take $(u,v)=(1,-1)$, $t=1$ and $(a,b,c)=(56,-61,-157)$. Then
$d_2=21,d_5=4$, so (4) gives period $51200$. The checker tests
$2048$ residues at 2 and $25$ at 5. Only $35,1059$ pass at 2
and all pass at 5. The condition in the indicated range is exactly
$n\equiv35\pmod{1024}$. This asserts neither a lift to the global
Gram matrix nor a conic point.
