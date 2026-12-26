# Why the 480 quaternion templates suffice

This gives a class-by-class proof of coverage for the
[table](../checks/ray24/lift_constants.csv) in [A2-G25](a2-ray24.md#a2-g25).
The narrow class of the real norm is relevant. The
[checker](../checks/ray24/digit_agent_quaternion_templates.py)
certifies the two class groups used below and verifies every row.

Let $s^2=-31$, $r^2=51$, $K=\mathbb Q(s)$, $F=\mathbb Q(r)$,
$L=KF$. The involutions $\sigma,\tau$ negate $s,r$, respectively.
Use
$$
 A=2639/4,\quad d_\pm=1860\pm(2976/5)r,\quad
 L_\pm=Ak+d_\pm z,\qquad
 H_0=Ak^2+3720zk-(744z/5)^2.
$$
Then $X^2+31k^2=z^2H_0$ and $L_+L_-=A H_0$.
At a legal point both $L_\pm$ are positive by $k>5z$.

Write $e=2E\bmod 3$, $d_0=[e>0]$. At 2 and 5 choose the deep
prime of $X-sk$. Write
$$
 \pi_2=(1+\epsilon_2s)/2,\quad \pi_5=1+2\epsilon_5s,\qquad
 \gamma=\pi_2^{\lfloor(2E-3)/3\rfloor}\pi_5^{\lfloor2E/3\rfloor},
$$
with each sign chosen so its factor vanishes at the deep prime.
The table flags are $h_p=(1+\epsilon_p)/2$. Indeed each $\pi_p$
has absolute norm $p^3$ and is a unit at the opposite prime.
Since $(X,k)=1$, both are odd and units at 5, the two orders of
$X-sk$ at 2 are $1,2E-3$ and at 5 are $0,2E$. This uses
$v_2(H_0)=-2$, $v_5(H_0)=0$.

**Proposition.** For the resulting triple $(e,h_2,h_5)$ at least
one of its 40 rows supplies $f=f_0+f_1 r$, $t=t_0+t_1 s$ and
$u\in\mathcal O_L$ satisfying
$$
             u u^\sigma=f L_+,\qquad
             u u^\tau=t(X-sk)/\gamma.                        \tag{1}
$$
There are ten possible correction ideals per triple.
For one solution the class selects a single correction ideal. The two
possible unit parities and signs in the table cover its generators.
The values of $|u|$ in all embeddings are $O(\sqrt z)$ uniformly
since the table is finite and $L_\pm=O(z)$.

## Two relative ideal norms

Put
$$
 A_0=20 L_+=13195 k+(37200+11904r)z,\quad
 B_0=(X-sk)/\gamma,\qquad I=(A_0,B_0)\subset\mathcal O_L .
$$
Both generators are integral. Their quadratic field norms are
$263900 H_0$ and $2^{e+3}5^e H_0$, respectively. Denote by
$\mathfrak p_p$ the deep prime of $K$ and by $\bar{\mathfrak p}_p$
its conjugate. We claim
$$
 \begin{aligned}
   N_{L/F}(I)&=(A_0)/C_F,& C_F&=(5^{1-d_0}(25+8r)),\\
   N_{L/K}(I)&=(B_0)/C_K,& C_K&=\mathfrak p_2^e\bar{\mathfrak p}_2
                                    \mathfrak p_5^{e-2d_0}.
 \end{aligned}                                               \tag{2}
$$

At 2, $A_0$ is a unit and the orders of $B_0$ are $e,1$.
At 5, $A_0$ has order one at each prime of $F$, whereas
$B_0$ has orders $e,0$. All four primes of $L$ at 5 have degree
one. Consequently $I$ has order $d_0$ on the two primes over
$\mathfrak p_5$ and zero on the others.

At 3 and 31, $H_0$ is a unit because $k$ is a unit and
$3720,744$ vanish there. At 17 a common divisor of $H_0$ and
17 would give order exactly one, since the ramified prime of
$F$ has order one on $A_0-A_0^\tau=23808rz$. But 17 is inert
in $K$, so the order of $N_{K/\mathbb Q}(B_0)$ must be even.

At all remaining primes the conjugates of $A_0$ are coprime
by their difference, and so are those of $B_0$ by $(X,k)=1$.
Thus a prime dividing $H_0$ splits in both quadratic fields,
and exactly one of the four primes of $L$ lies over the two
chosen sides. The order of $I$ there is the order of $H_0$.
The excess in $N_{F/\mathbb Q}(A_0)$ consists of one power
at each of $7,13,29$. The primes of $F$ are the ones where
$r\equiv3,5,15$ respectively, by the coefficient of $z$ in
$A_0$. Their product is $(25+8r)$, whose generator has norm
$-2639$. This proves (2).

## Correction ideals and the two unit choices

Let $P_5$ be the prime of $L$ at $s=2,r=1$ modulo 5, and $P_2$
the prime with $(s-1)/2=0$ modulo 2. The checker uses the
presentation $x=s+r$, $x^4-40x^2+6724=0$, and certifies with
PARI's `bnfcertify` that $|\mathrm{Cl}(L)|=120$ and
$|\mathrm{Cl}(K)|=3$. The 120 classes
$$
                   J=P_5^a P_2^b,\quad 0\le a<60,\quad b=0,1
$$
are distinct by principal ideal reduction. In particular exactly
one makes $I J$ principal.

For this choice $N_{L/F}(J)/C_F$ must have a totally positive
generator by (2), because $A_0$ is totally positive and
$u u^\sigma$ is totally positive for any generator $u$ of $IJ$.
The primes below $P_2,P_5$ in $F$ are $(7+r)$ and the prime
$P$ at $r=1$ modulo 5. We have $P^2=(22+3r)$. No element of
$\mathcal O_F=\mathbb Z[r]$ has norm $5$ or $-5$, by reduction
modulo 3 and 17, respectively. Thus $a$ is even. The norm of
$7+r$ is $-2$ and that of $25+8r$ is negative. There is no
unit of norm $-1$ modulo 3, so $b=1$.

On the imaginary side $N_{L/K}(J)/C_K$ must be principal.
The prime below $P_5$ generates $\mathrm{Cl}(K)$, as checked by
ideal reduction. Therefore for $b=1$ the congruence for $a$
selects one residue modulo 3. Together with evenness, this
leaves precisely ten choices of $a$ per triple.

Now $f$ in (1) must generate $20 N_{L/F}(J)/C_F$. One positive
choice is
$$
       f_*=
       \frac{20(233+31r)}{2639\cdot 5^{1-d_0}}(22+3r)^{a/2},
$$
using $(7+r)/(25+8r)=(233+31r)/2639$. All totally positive
units of $F$ are powers of $50+7r$. Indeed this is the smallest
one above one by testing the coefficients of $r$ from one
through six in the Pell equation. Multiplying $u$ by this unit
changes $f$ by its square and preserves $t$. The ideal of $t$
is $N_{L/K}(J)/C_K$, whose generators differ by sign.
For each of the 120 admissible triples and correction ideals
the checker verifies both parities of $f/f_*$ and both signs
of the generator $t$. These four possibilities exhaust (1)
after multiplication by a real unit.

Finally $N_F(f)=2^{e+3}5^e N_K(t)/A$.
Consequently $v_{13}(N_F(f))$ is odd since 13 is inert in $K$.
This also proves directly that the coefficient of $r$ in
$(v v^\sigma)/f$ cannot vanish for any nonzero $v\in L$.
Otherwise that quotient is rational, giving
$N_K(v v^\tau)=N_F(f)\cdot(\text{rational})^2$, a contradiction.
This is the anisotropy used for the short-vector argument.
