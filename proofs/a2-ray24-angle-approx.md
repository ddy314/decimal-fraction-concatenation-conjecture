# Cancelling the cubic correction at two different scales

Let $z=10^E$, $E\ge2418706$, $d=2639z^2/4-31$,
$H=30752z^4/25$, $m=248z/125$. Use any
[fourth-precision root](a2-ray24-fourth-root.md) $R$ and take
$$
  (r,b)\ne(0,0),\qquad r+Rb\equiv0\pmod H,\qquad
  3b\equiv Ru\pmod m .
$$
Only the separate signs at 2 and 5 matter. Pair them with their
simultaneous negatives. Write
$$
       M=\max(1, |r|/z^2, |b|/z, |u|).
$$
For each pair use $s^2=-31$, choosing the embeddings at 2 and 5
so that $s$ is the leading term of $R$. Choose the signs in
$\pi=(1\pm s)(1\pm2s)/2$ so that $\pi$ has order 3 in each
of these embeddings. Let $\kappa=3$ if $\pi$ is the cube
in the [rotation calculation](a2-ray24-gram-congruences.md#heights-and-precision),
and $\kappa=1$ otherwise.

**Theorem.** Suppose $E_2>E_1=E$ in the same pair of signs, and
choose any such vector at each exponent. Then
$$
   \boxed{\quad 10^8\,10^{2(E_2-E_1)} M_1 M_2
                       >\exp(\kappa E/60000).\quad}           \tag{1}
$$
At a single exponent $u=0$ implies
$10^8 M>\exp(\kappa E/60000)$. Neither statement assumes
a point on the conic.

At a legal point take $u=(rk+bX)/G$ on any nonzero vector,
where $G=620z^3$. The
[metric bound](a2-ray24-fourth-sieve.md)
gives $M\le V/z^2$, with $V^2=r^2+d b^2$. In particular in the
interval
$$
             e\le E\le (1+1/600000)e,\qquad e\ge2418706,       \tag{2}
$$
at most one exponent per pair of signs can have a legal point
with
$$
     V_1/z^2\le 10^{-4}\exp\big((\kappa/120000-
                            (\log 10)/600000)e\big),          \tag{3}
$$
where $V_1$ is the shortest length on that branch.
Indeed two occurrences would contradict (1). The coefficient of
$e$ in (3) is positive for both pairs. This gives effective power
growth outside a set with an explicit multiplicative gap. It
leaves a possible first exceptional exponent on either pair.

For the angular lattice of determinant $75z$ the same statement
holds with $108T_1$ in place of $V_1/z^2$. Three times any
angular vector belongs to the fourth-precision image, and the
[distortion estimate](a2-ray24-fourth-root.md#gaussian-image)
gives $V_1/z^2\le108T_1$.

## A linear estimate using both full orders

At the chosen places let $x+s y$ have order at least $2E$
at both 2 and 5, with rational integers $x,y$ not both zero.
For any
$$
                B\ge\max(100|x+s y|/z,\ 12|y|,\ 100)
$$
in complex absolute value, we claim
$$
                         \kappa E<60000\log B.                \tag{4}
$$
In fact write $E=3n+t$, $0\le t\le2$, $q=10^t$ and
$\alpha=\pi^{2n}$. The element
$\xi=(x+s y)/\alpha$ is integral, with $|\xi|\le B$ since
$|\alpha|=z/q$. On the unit side of $\pi$ at 5 we have
$$
                 \alpha\xi\equiv2s y\bmod 5^{2(E-t)}
$$
by conjugation. If $y=0$, then $z^2\mid x$ and (4) follows
immediately. Otherwise $\beta=2s y/\xi$ has absolute logarithmic
height at most $\log B$ by the integral numerator and denominator.
The norm bound on the order of $\xi$ gives
$$
       v_5(\alpha-\beta)\ge 2(E-t)-2\log_5 B>2E-3\log B .
$$

Assume $x_0=\kappa E/\log B\ge60000$. As in the
[two-logarithm estimate](a2-ray24-gram-congruences.md#two-logarithms),
write $\alpha=\theta^N$ where $\theta^\kappa=\pi$,
$N=2n\kappa$, $h(\theta)=3\log(10)/(2\kappa)$.
The height of $\alpha$ exceeds $\log B$. Both $\theta,\beta$
are units at our chosen place over 5. In the dependent case
$\beta^3=\pm\theta^a$ with $|a|<3\log B$, by taking orders at
the other prime over 5. The binomial valuation formula gives
$$
       v_5(\theta^N-\beta)
       \le v_5(\theta^4-1)+v_5(3N-a)<18+\log_5(13E),
$$
a contradiction. In the independent case apply the same
Bugeaud–Laurent inequality as in the cited calculation with
degree two, residue degree one and logarithmic height parameters
$3.454/\kappa,\log B$. Now
$b'=N/(2\log B)+\kappa/(2\cdot3.454)<0.334x_0$.
As $1920\cdot3.454/(\log5)^4<990$, we obtain
$$
    2x_0-3\kappa<990\max(\log(0.334x_0)+0.877,5\log5,5)^2 .
$$
At $60000$ the maximum is below $10.8$, and the right side
divided by $x_0$ decreases thereafter. This proves (4).

## A correction in the real coordinate

Write the local lift as $\rho^2=d$, $\rho\equiv R\bmod H$.
It satisfies
$$
 \rho-s=\frac{2639 z^2}{8s}-\frac{(\rho-s)^2}{2s},\qquad
 v_2(\rho-s)\ge2E-3,\quad v_5(\rho-s)\ge2E .
$$
Consequently, in the specified embeddings,
$$
 \begin{aligned}
 v_p(3b-su)&\ge E+\delta_p,\qquad
                         (\delta_2,\delta_5)=(3,-3),\\
 v_p\big(r+s b+(2639/(8s))z^2 b\big)&\ge4E-\epsilon_p,\qquad
                         (\epsilon_2,\epsilon_5)=(7,2).
 \end{aligned}                                               \tag{5}
$$
The factor $2^{4E+5}$ of $H$ permits the extra precision at 2
in the root lift. The second line loses seven bits in the
quadratic remainder. In particular
$$
      L=24(r+s b)+2639 z^2 u,\qquad
                  v_p(125 L)\ge3E .                           \tag{6}
$$
Indeed the difference from 24 times the second expression of
(5) is $-2639z^2(3b-su)/s$. The term in $z^2u$ is rational,
so the imaginary coefficient of $L$ is still only $24b$.
For $u=0$ the first line gives $z\mid125 b$ and (6) then
gives $z\mid125r$. Apply (4) to $125(r+s b)/z$.

For two scales put $w=10^{E_2-E_1}$. If needed replace
$(r_2,b_2,u_2)$ by $(r_2,-b_2,u_2)$ and reverse both local
signs of its root. This retains (5) with the common $s$.
Use (6) with $z_1=z$, $z_2=wz$, and form
$$
                  x+s y=\frac{125}{z}(u_2 L_1-u_1 L_2).
$$
The first line of (5) gives $z\mid125(b_1u_2-b_2u_1)$,
so $y$ is integral. Equation (6) proves the same for $x$,
and gives both orders $2E$. Further,
$$
       |x+s y|\le702000 z w^2 M_1M_2,\qquad
                      |y|\le6000 w M_1 M_2 .
$$
Thus (4) with $B=10^8 w^2 M_1 M_2$ proves (1) unless this
element vanishes.

In that case we may suppose $u_1u_2\ne0$ by the single-exponent
case. We have
$$
 b_1u_2=b_2u_1,\qquad
 24(r_1u_2-r_2u_1)=2639(w^2-1)z^2 u_1u_2 .
$$
Taking the same combination of the second lines of (5) gives
$$
 v_p\left(\frac{2639(w^2-1)z^2 u_2}{24s}(s u_1-3b_1)\right)
                          \ge4E-\epsilon_p .
$$
Since $w^2-1$ is a unit at both primes, the nonzero element
$400u_2(s u_1-3b_1)$ has both orders at least $2E$.
The same $B$ works in (4), proving (1) also in this case.
This is the only step where the full fourth order is needed.

The [checker](../checks/ray24/angle_agent_approx.py) verifies
the algebra, numerical margins and the congruences on lifted
branches at both decimal primes.
