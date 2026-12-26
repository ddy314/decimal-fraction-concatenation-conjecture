# An imaginary quadratic bound for the original first square

Let $z=10^E$, $E\ge3$, $P\ge1$, $T=\sqrt P$, $L=\log(200T)$.
Suppose
$$
     n^2+31P=A(z/2)^2,\qquad 0<A\le3264P,\qquad n,A\in\mathbb Z .
                                                                    \tag{1}
$$
This includes every angular direction, with $A=3264P-625\mu^2$.
Put $B=31P$, $\omega=\sqrt{-B}$, $K=\mathbb Q(\omega)$.

**Theorem.** If $E\ge100L$, both 2 and 5 split in $K$.
For each choose the prime $\mathfrak p_p$ where $n+\omega$ has
the higher order. Let $c$ be the order of the class of
$\mathfrak p_2\mathfrak p_5$ in the ideal class group of $K$.
Then
$$
              \boxed{E<400000\,c\log(200T).}                  \tag{2}
$$
In particular this gives an effective power bound for $T$ on
every fixed square class of $P$. The same holds for varying
fields with bounded order of the indicated product. Even when
$E<100L$, (2) holds with $c$ replaced by the class number.

The [real quadratic bound](a2-ray24-angular-effective.md) instead
uses the regulator of $\mathbb Q(\sqrt A)$. Neither field need be
fixed in (2). The cost is linear in the ideal class order, even
when that order exceeds $\log T$.

## The two supported places

Assume $E\ge100L$. Write $t=z/2$. For $p=2,5$,
$2v_p(t)>v_p(B)$, so $2v_p(n)=v_p(B)$. The ratio
$-B/n^2=1-A t^2/n^2$ is a square in $\mathbb Q_p$, since its
difference from one has order greater than two. The two embeddings
give different orders for $n+\omega$. Indeed the product of
$n+\omega,n-\omega$ is $At^2$ and the sum is $2n$.
The lower order is exactly $v_p(2n)$.

Consider
$$
       \gamma=\frac{n+\omega}{2\omega},\qquad
       (\delta)=(\mathfrak p_2\mathfrak p_5)^c .
$$
The orders of $\gamma$ at the chosen primes are
$$
 j_p=2E+v_p(A)-v_p(B)-4\,{\bf1}_{p=2},\qquad
                  E<j_p<3E .
$$
At each opposite prime $\gamma$ is a unit. In particular at the
opposite prime over 5, with $v(5)=1$, both $\gamma,\delta$ are
units and
$$
                      v(\gamma-1)=j_5>1.98 E.                 \tag{3}
$$
Here $\log A,\log B<2L$. We also have $|\delta|=10^{c/2}$.

If the two numbers are multiplicatively dependent, the ideal of
$\gamma$ must be $(\mathfrak p_2\mathfrak p_5)^j$ with $j=j_2=j_5$.
Thus $c\mid j$ and $\gamma/\delta^{j/c}$ is an imaginary quadratic
unit, a root of unity of order dividing four since it embeds into
$\mathbb Q_5$. By the binomial formula
$$
 v(\gamma-1)\le v(\delta^4-1)+v_5(j/c)
       \le \log_5(4\cdot10^{4c})+\log_5(3E).
$$
The norm bound used here follows from $|\delta|=10^{c/2}$.
This contradicts (3) if $E\ge400000cL$.

## Reducing before taking logarithms

For all integers $a,b$ the absolute logarithmic height satisfies
$$
       2h(\gamma^a\delta^b)
          \le |2Ea+cb|\log10+8L|a| .                         \tag{4}
$$
In an imaginary quadratic field twice the height is the larger
of the logarithmic norms of the coprime numerator and denominator
ideals. Bound it by the sum of absolute orders times the logarithms
of prime ideal norms. At the two chosen places the error beyond the
first term of (4) costs at most $\log(16AB)|a|$. Away from 2 and 5
the numerator and denominator in $\gamma$ cost at most
$\log(AB)|a|$ by their norms. Both coefficients are below $4L$.

Take a Gauss-reduced basis of the real lattice
$$
          (8La,(2Ea+cb)\log10),\qquad (a,b)\in\mathbb Z^2 ,
$$
of area $\mathcal D=8Lc\log10$. Let the lengths be $H_1\le H_2$
and let $\eta_i=\gamma^{a_i}\delta^{b_i}$ for the two rows. Then
$$
 H_i\ge\log10,\qquad H_1H_2\le2\mathcal D/\sqrt3,\qquad
 h(\eta_i)\le H_i/\sqrt2 .
$$
Write $\gamma=\eta_1^{m_1}\eta_2^{m_2}$. Its lattice vector has
length below $5E$. Thus $|m_i|\le5E H_{3-i}/\mathcal D$.
If an exponent vanishes, the other is $\pm1$, so one length is
at least $2E\log10$. This already contradicts the product bound
when $E\ge400000cL$.

In the independent case use the
[two-logarithm inequality in the real quadratic calculation](a2-ray24-angular-effective.md#a-regulator-bound-with-a-reduced-pair-of-logarithms)
at the split prime over 5 with degree parameter 2 and residue
degree one. The two generators still generate $K$ since $\delta$
is supported on just one side of each split prime. Use logarithmic
height parameters $h_i=H_i/\sqrt2$, both above $\log(5)/2$.
By inversion of units the valuation of the difference of the
two powers is (3). For $x=E/(cL)$ we have
$$
        b'=\frac{|m_1|}{2h_2}+\frac{|m_2|}{2h_1}
                \le 5\sqrt2\,E/\mathcal D < x,\qquad
        h_1 h_2\le\mathcal D/\sqrt3 <11cL .
$$
Consequently
$$
          1.98x < 3190\max(\log x+1,5\log5,5)^2 .
$$
At $400000$ the maximum is below 14, and the right side divided
by $x$ decreases thereafter. This proves (2).

In particular the theorem would force a large order for any
sequence of angular directions with $\log T=o(E)$. It does not
bound that order for directions of the natural size $\sqrt z$.
The [check](../checks/ray24/angle_agent_basis_class.py) verifies
the constants and local order formulas.
