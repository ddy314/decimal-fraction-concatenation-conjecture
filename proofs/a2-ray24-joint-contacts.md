# Simultaneous contact with two independent lattice bases

There is an exact degree bound for polynomials using both the
[Gaussian reconstruction and the cubic-precision congruence](a2-ray24.md).
It also determines the entire equality case. The proof works over
a field of characteristic zero and uses no height conjecture.

Write
$$
 s^2=-31,\quad A=2639/4,\quad b=3720,\quad c=744/5,\quad
 d=s^2+A z^2,\qquad
 X^2=d k^2+bz^3 k-c^2z^4.
$$
Use $R=\overline{\mathbb Q}[z,k,X]$ modulo this equation.
Adjoin independent indeterminates $t,u$. Give $z,k,t,u$ weight one
and $X$ weight two. For a nonzero element $F$ use its weighted
degree $W$ in normal form, linear in $X$. Put $m=\deg_t F$,
$n=\deg_u F$. Define $v_+,v_-$ as orders in $z$ after the following
substitutions for $\sigma=s,-s$, with $k,V,W'$ algebraically
independent:
$$
 \begin{aligned}
 X&=\sigma k+\frac{A k}{2\sigma}z^2+
                     \frac{b}{2\sigma}z^3+O(z^4),\\
 t&=\sigma+z^2 V,\qquad
 u=\sigma+\frac{A}{2\sigma}z^2+z^3 W'.
 \end{aligned}                                                  \tag{1}
$$
The first expansion continues by the equation for $X$.
Orders add on products. So does the weight, since
$X^2-z^2(Ak^2+bkz-c^2z^2)$ is irreducible, by the two simple roots
of the binary quadratic. In particular the original surface is
integral.

**Theorem.** The two orders satisfy
$$
                  v_+(F)+v_-(F)\le 2W+m+2n .                 \tag{2}
$$
If *both* orders are at least $W+m/2+n$, then $m$ is even and
$$
 F=\lambda z^a P^{m/2}D^n,\qquad
 P=k t^2-2Xt+d k+bz^3,\quad D=ku-X,\quad
 a=W-3m/2-2n\ge0,                                             \tag{3}
$$
for a nonzero constant $\lambda$. Conversely all these examples
give equality at both signs. Indeed $kP=(kt-X)^2+c^2z^4$ and the
orders of $P,D$ are four and three, respectively. Their weights
are three and two.

## The variable at precision two

First omit $u$. We prove that
$$
              v_++v_->2W\quad\Longrightarrow\quad P\mid F.   \tag{4}
$$
On each of the two graphs $X=kt+e z^2$, $e=ic,-ic$, substitute
$$
  H=t^2-d,\qquad
  k=\frac{z^2(bz-2et)}{H},\qquad X=kt+e z^2.
$$
Choose $N$ at least the largest exponent sum in $k,X$ in $F$.
After multiplication by $H^N$ this gives a polynomial $G_e(z,t)$
of total degree at most $W+2N$. Indeed the two numerators have
degrees at most three and four. At $t=\sigma+z^2 V$, $H$ has
order two, and $k$ has leading value $-2e\sigma/(2\sigma V-A)$.
This is a nonzero transcendental element, so the substitution
preserves the chosen formal branch and cannot lower its order.
Thus the two orders of $G_e$ are at least $v_++2N,v_-+2N$.

For any nonzero $G(z,t)$ of degree at most $M$ these two orders sum
to at most $2M$. Take a nonzero term $z^j G_j(t)$ in its expansion
in $z$. At either sign the order of $G$ is at most
$j+2\operatorname{ord}_{t=\sigma}G_j$. The coefficient proving
this contains a power of $V$ which no other $z$-index can supply
at that order. The sum of the multiplicities is at most $M-j$.
Consequently the strict hypothesis in (4) makes *both* $G_e$
identically zero.

Over the fraction field of $R$ the two graphs give the two
distinct roots of $P$ in $t$. The substitutions above are birational
to the surface, with inverse $t=(X-ez^2)/k$. Thus $P\mid F$ after
inverting $k$, by monic division. Modulo $k$, $X^2=-c^2z^4$ makes
$X$ a non-zero-divisor, and $P=-2Xt+bz^3$ has non-zero-divisor
leading coefficient. Therefore all powers of $k$ can be cancelled
from the divisibility. This proves (4).

Repeated division proves (2) when $n=0$. For balanced equality,
if $m>0$ the division is forced and preserves equality. At $m=0$
write $F=U+X V_0$. The two signs and the fact that $X$ is a unit
in the formal series field force $z^W\mid U,V_0$. Weight then
leaves just a constant times $z^W$. This proves (3) when $n=0$.

## Introducing precision three

For $n>0$ put
$$
             R_0=k^n F(t,X/k),\qquad
             R_1=k^{n-1}(\partial_u F)(t,X/k).
$$
Here $k,z,X$ stay unchanged. The weight bounds are $W+n,W+n-2$,
respectively, and both $t$-degrees are at most $m$.
Since $X/k$ has the expansion for $u$ in (1), $R_0$ has at least
the two prescribed orders, and $R_1$ loses at most three at
each sign. Differentiation in $u$ is $z^{-3}$ times differentiation
in the free error variable.

If $R_0\ne0$, the case without $u$ proves (2). If $R_0=0$, divide
by $D$, first after inverting $k$ and then over $R$, using
$D\bmod k=-X$ as before. This preserves the gap in (2), so induction
proves (2) in general.

It remains to show that balanced equality *forces* $R_0=0$.
Suppose otherwise. By (2) the integer $m$ must be even, say $m=2j$,
and all upper bounds on the weight and $t$-degree of $R_0$ are
attained. The case already proved gives
$$
 R_0=\lambda z^{W+n-3j}P^j,\qquad
 XR_1\equiv n R_0\pmod k.                                    \tag{5}
$$
The congruence follows by keeping the term of degree $n$ in $u$.
In particular $R_1\ne0$. For $j=0$, $R_1$ has no $t$ and has
orders at least $(W+n-2)-1$. Its $X$ coefficient vanishes by the
two signs and the weight bound. Now (5) is impossible in the
free module with basis $1,X$ over the polynomial ring in $z$
modulo $k$.

For $j\ge1$ the two orders of $R_1$ are at least $W+n-2+j-1$.
Apply (4) successively $j-1$ times. The quotient
$B=R_1/P^{j-1}$ has $t$-degree at most two, weight at most
$M=W+n-3j+1$, and both orders at least $M$. Cancel $P^{j-1}$
modulo $k$ to obtain
$$
               XB\equiv n\lambda z^{M-1}P\pmod k .            \tag{6}
$$
In particular the quadratic coefficient of $B$ is zero modulo $k$.

Take the odd part of $B$ for $(X,t)\mapsto(-X,-t)$. It still has
both orders at least $M$ and has the form
$$
                   XU+tV_0+X t^2 J
$$
with coefficients in $\overline{\mathbb Q}[k,z]$.
The coefficient of the square of the free error in (1) gives
$z^{M-4}\mid J$ if $M\ge4$. Its degree is at most $M-4$,
so $J$ is zero by its vanishing modulo $k$. For $M<4$ it was
zero already. The linear error coefficient now forces $V_0$ to
have order at least $M-2$ and hence $U$ too. By the weights,
$U$ is a scalar multiple of $z^{M-2}$ (zero if $M<2$).
Using $X=\sigma k+O(z^2)$ gives $V_0=-kU$ since
$\deg V_0\le M-1$. But the coefficient of $t$ free of $X$ in
$B$ modulo $k$ must be $-2n\lambda z^{M-1}$ by (6).
This contradiction completes the induction for (3).

The inequality itself extends to [arbitrary precisions and size
exponents](a2-ray24-variable-columns.md), even with different
higher terms at the two signs. The extra information in (3) is the
classification of equality for (1).

## Several columns and the integer meaning

Homogenize $t=B_2/A_2$, $u=B_3/A_3$ separately. The column
weights for $(A_2,B_2)$ are $(1/2,3/2)$ and for $(A_3,B_3)$
they are $(1,2)$. Their additional weight is $m/2+n$.
At the two finite branches allow each first entry to be an
independent unit and impose the corresponding expansion (1) on
the ratio. The homogeneous weight $w$ then satisfies
$v_++v_-\le2w$.

For **any number of columns** of either kind, in polynomials
homogeneous separately in each column, the same inequality holds.
Every polynomial with both orders at least $w$ belongs to the
algebra generated by
* $z$ and determinants of two columns of the same kind,
* the homogeneous form of $P$ on columns of kind two and its
  symmetric polarizations,
* the homogeneous form of $D$ on columns of kind three.

To see this, identify two columns of the same kind. This cannot
increase weight or decrease either order if the restriction is
nonzero. For the equality assertion lift the restricted polynomial
by polarization, taking the coefficient of the required bidegree
on a linear combination of the columns and dividing by the
corresponding binomial coefficient. One can retain the required
multidegrees and weight bound in the lift by using the homogeneous
products from (3) and repeating this procedure. Polarization
preserves the local order since the two error terms still combine
to give a free error of the required order. Subtract the lift.
A polynomial restricting to zero is divisible by the determinant
of the two columns by separate homogeneity. This holds over $R$
by ordinary division with a unit leading coefficient in a monomial
order on the column variables. That determinant has both orders
equal to its weight, two or three. Divide it out and induct on
total column degree, with the number of positive-degree columns
as tie breaker. For the strict inequality test the restricted
polynomial must already vanish, so no lift is needed.

The two column sizes occur together for a hypothetical solution.
For kind two use the [two independent Gaussian columns](a2-ray24-returns.md#removing-all-repetitions-under-the-solution-hypothesis)
at the exact centre. For kind three choose $r=X/k$ modulo $z^3$
using the local units. Then $(k,X)$ lies in the lattice
$B\equiv r A\pmod{z^3}$ of determinant $z^3$. It is primitive,
and completing it to a basis and reducing the other column gives
$|A|\le k/2$, $B=(AX\pm z^3)/k=O(z^2)$. The local expansion
of $r$ agrees with (1) to order three up to bounded losses at
2 and 5 by the [square identity](a2-ray24.md#six-frame).
The homogeneous generators evaluate on the indicated columns as
$$
 k B_2^2-2X A_2 B_2+(d k+bz^3)A_2^2,\qquad kB_3-XA_3.
$$
For example the first is divisible by $z^4$ up to bounded factors,
by multiplying by $k$ and completing the square. The second is
divisible by $z^3$. The result describes exactly the balanced
polynomial identities for these two generic local expansions.
It does not bound the additional contact of a polynomial at one
particular integer tuple or the number of common residues.

The [checker](../checks/ray24/joint_contacts.py) verifies the graph
identities and computes the kernels of 260 truncated contact matrices
modulo a prime. Those finite computations are independent checks of
the formulas, separate from the proof in arbitrary degree.
