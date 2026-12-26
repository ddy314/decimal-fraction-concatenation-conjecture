# A projective direction for the first point

Let $z=10^E$, $E=3n+t\ge3$, $0\le t\le2$, $q=10^t$ and put
$$
 s^2=-31,\qquad A=2639,\quad a=A/4,\quad b=3720,\quad c=744/5.
$$
At a [legal solution](a2-ray24.md#1-integer-recovery-first-pair-tests-and-the-finite-certificate)
choose $\pi=(1+u s)(1+2v s)/2$ as in the
[rotation](a2-ray24-rotated-gram.md), with $u,v\in\{1,-1\}$.
The high orders of $X+s k$ are on the sides where $\pi$ vanishes.
Write $r=3$ when $u=-v$ and $r=1$ otherwise.

We use a rotation of the **scalar** $X+s k$. Put
$$
 \alpha=\pi^{2n},\qquad
 B=U+sV=16(X+s k)/\alpha,\qquad K=qk,\qquad Z=qz,\qquad
 Y=(U,V,K)^t .
$$
The four coordinates are rational integers, of absolute value
at most $2300 Z$. Indeed $\alpha\bar\alpha=(z/q)^2$ and the
high orders at 2 and 5 are at least $2E-3,2E$. Thus $B/2$ is
integral over $\mathbb Z$, which suffices by the integral basis
$1,(1+s)/2$. The size follows from $|X|<139z^2$ and $k<6z$.
The norm equation becomes the fixed projective quadric
$$
 Q(U,V,K,Z)=U^2+31V^2-256(aK^2+bKZ-c^2Z^2)=0.               \tag{1}
$$
It is the quadratic form of the [compact search](a2-ray24-compact.md)
in rotated coordinates, after completing the square in $K,Z$.
Write $Q_0=Q(U,V,K,0)$.

**Single point.** Let $P$ be homogeneous with integer coefficients
of absolute sum $H$, of degree $d\ge1$, and put
$$
                     C_m=154000 m^4(1+\log m)^2.
$$
The following two implications are unconditional.
$$
 \begin{aligned}
 P(Y)\equiv0\pmod{5^{E-j}},\quad Q_0\nmid P
   &\quad\Longrightarrow\quad rE<C_{2d}(22d+j+\log H),\\
 P(Y,Z)=0,\quad Q\nmid P
   &\quad\Longrightarrow\quad rE<C_{2d}(42d+\log H).
 \end{aligned}                                                \tag{2}
$$
In the first line $P$ uses three coordinates and $0\le j\le E$.
Divisibility of polynomials here is over $\mathbb Q$.
In the second line $P$ uses all four coordinates. In particular,
at any fixed degree every further projective equation through the
point has height growing at least as a fixed power of $z$, with
explicit constants. For a linear equation the coefficient on $Z$
can be left completely unrestricted by using the first line.
Unlike the [Gram congruence](a2-ray24-gram-congruences.md), a
single row at 5 suffices without a discriminant condition.

**Two exponents.** Suppose $E_2>E_1$ are solution exponents in
one [pair of sign branches](a2-ray24-digit-window.md).
If necessary negate $X_2$ before defining $Y_2$, so the same
$\pi$ works at both exponents. For every nonzero integral
$3\times3$ matrix $M$ of absolute entry sum $H$,
$$
  Y_1^t M Y_2=0
  \quad\Longrightarrow\quad
  \boxed{r E_1<C_4\left(44+2(E_2-E_1)\log10+\log H\right).}  \tag{3}
$$
This includes nonsymmetric and singular matrices. The algebraic
part of the proof leaves one possible form up to scaling. Its
nonvanishing uses the real bounds for the original solution.

These tests concern auxiliary relations in the displayed coordinates.
They do not assert that such a relation with sufficiently small
coefficients must exist. In particular a bound on a single rotated
congruence does not directly bound the [joint count](a2-ray24-intersection.md)
on the two unrotated matrices.

## The direction at the unit place

Work at the place over 5 where $\pi$ is a unit, with $v_5(5)=1$.
Use the vector polynomial
$$
 f(T)=\big(s(496-A T^2),\ 496+A T^2,\ 31T\big)^t .
$$
Then
$$
              31\alpha Y\equiv k f(q\alpha)\pmod{5^E}.         \tag{4}
$$
Indeed $X\equiv s k\bmod 5^{2E}$ and $5\nmid k$, so that
$\alpha B\equiv32s k$ and $B$ is a unit. Since $B\bar B$
equals $256q^2(ak^2+bkz-c^2z^2)$, we have
$\bar B\equiv 5278q^2\alpha k/s\bmod 5^E$.
Here $v_5(c^2z^2)=2E-2\ge E$. Taking the sum and difference proves (4).

Over $\mathbb Q(s)$ the projective image of $f$ is dense on $Q_0=0$.
Indeed $f$ has coordinates
$$
   (U+sV,U-sV,K)=(992s,-2AsT^2,31T),
$$
an invertible linear recombination of $1,T,T^2$. It follows that
a homogeneous polynomial restricts to zero identically precisely
when divisible by $Q_0$. This works over $\mathbb Q$ too, by
division by the monic polynomial in $U$.

We will use the [polynomial power estimate (3)](a2-ray24-gram-elimination.md#a-polynomial-at-a-power)
also for $\alpha=\pi^{2n}$ in place of $\pi^{4n}$.
In that proof replace $N=4nr$ by $2nr$. The height of the power
is now $(E-t)\log 10$, still greater than the root height in the
contradiction range. In the dependent case $3a' N-|b'|>0$
for the relative degree $a'\ge1$ and $|b'|<3\mathcal B$, since
$rE\ge C_m\mathcal B$. All upper bounds on $N$ are unchanged.
Thus for a nonzero polynomial $G$ over $\mathcal O_{\mathbb Q(s)}$
of degree at most $m\ge1$, with coefficient sum at most $H_G$
in complex modulus,
$$
 v_5(G(\alpha))\ge E-j
     \quad\Longrightarrow\quad rE<C_m(m+j+\log H_G).            \tag{5}
$$

For the congruence in (2) take $G(T)=P(f(qT))$. This is nonzero,
of degree at most $2d$, and the coefficient sum of each input
polynomial is at most $6(496+2639\cdot100^2)<e^{20}$. Apply
(4) and (5), using that $31\alpha$ and $k$ are units.

For an exact relation reduce all powers $U^i$, $i\ge2$, using
(1). Multiply the result by $25^d$ to clear denominators.
The new polynomial has coefficient sum at most $H e^{20d}$,
since a replacement of $25U^2$ costs at most
$25(31+64A+256b+256c^2)<e^{20}$ in absolute sum.
Remove the greatest common power of $Z$ and set $Z=0$ in the
remaining polynomial. The result is nonzero and has $U$-degree
at most one. It cannot be divisible by $Q_0$. It vanishes on $Y$
modulo $5^E$ by exactness before specialization and $Z\ne0$.
Use the first proof with degree bound $d$, which also handles a
constant specialization. This proves the other assertion of (2).

## The one rational bilinear exception

Put $w=z_2/z_1$, $\lambda=q_2\alpha_2/(q_1\alpha_1)$,
so $\lambda\bar\lambda=w^2>1$. By (4) the polynomial
$$
            G(T)=f(q_1T)^t M f(q_2\pi^{2(n_2-n_1)}T)
$$
has valuation at least $E_1$ at $T=\alpha_1$. Its degree is at
most four and its coefficient sum is at most $H e^{40} w^2$,
using $|q_2\pi^{2(n_2-n_1)}|=q_1 w$. Thus (5) proves (3)
unless $G$ is identically zero.

Suppose it is zero and let $G_0(x,y)=f(x)^t M f(y)$.
Since the three coordinate polynomials are independent, $G_0$
is nonzero. It is divisible by $y-\lambda x$. Put $d_0=496/A$.
Conjugating coefficients gives
$$
                  \bar f(x)=(x^2/d_0) f(d_0/x).
$$
Since $M$ is rational this forces the second factor
$y-x/\bar\lambda$ in $G_0$. The factors are distinct. Their product
has degree two in each variable, exhausting the allowed bidegree.
Consequently $G_0$ and $M$ are unique up to a scalar.
In the coordinates $B_i=U_i+sV_i$, $K_i=q_i k_i$ the exceptional
form is
$$
 \lambda \bar B_1 B_2+\bar\lambda B_1 \bar B_2
                  -64 A(1+w^2)K_1K_2.                       \tag{6}
$$
It has rational coefficients, and substituting $f(x),f(\lambda x)$
shows that it vanishes on the required graph.

Now suppose (6) were zero on the two actual points. Since
$\alpha_1\bar\alpha_1=z_1^2/q_1^2$, this says
$$
        2(X_1X_2+31k_1k_2)=a(z_1^2+z_2^2) k_1 k_2 .
$$
After division by $z_1z_2 k_1 k_2$, the left side is less than
$1569$ using $|X_i|<139z_i^2$, $k_i>5z_i$.
The right side is $a(w+1/w)>6500$ since $w\ge10$. This proves
(3) for either sign of $X_2$.

## Consequence for a three-coordinate count

Even without a solution, for any of the four choices of $\pi$
let $y=f(q\alpha)/(31\alpha)$ modulo $5^E$, using the unit place.
Then $y$ has at least one unit entry. In the congruence lattice
$$
                \mathcal R=\{m\in\mathbb Z^3:m^t y=0\bmod 5^E\}
$$
every nonzero vector satisfies
$$
                  |m|_1>\exp(rE/C_2-22).                      \tag{7}
$$
This follows directly from (5) with $f(qT)$ and no $k$.
For $0<\epsilon<1/2$ count those $h\bmod 5^E$ with
$\|hy/5^E\|_{\mathbb R^3/\mathbb Z^3,\infty}\le\epsilon$.
If $\eta=6\sqrt3\exp(22-rE/C_2)<\epsilon$, the count lies between
$$
         5^E(2\epsilon-2\eta)^3
                  \quad\text{and}\quad 5^E(2\epsilon+2\eta)^3. \tag{8}
$$
Indeed $\mathcal R^*=\mathbb Z^3+\mathbb Z y/5^E$ by index.
For Euclidean minima the product $\lambda_1(\mathcal R)
\lambda_3(\mathcal R^*)$ is at most $(6/\pi)^2<4$, by Minkowski's
second theorem applied twice and integral pairing at opposite
indices. Three independent vectors in the dual then have length
less than $4\sqrt3\exp(22-rE/C_2)$. Rounding their coordinates
in a real expansion gives covering radius at most $\eta$.
Use equal-volume nearest-point cells to compare the centred
cube with its enlargement and contraction. The original cube
represents each counted residue just once.
By (4) the count is the same for $Y$ at any legal point.
The available scale in (8) is much larger than the radius of the
six-coordinate intersection problem.

The [checker](../checks/ray24/compact_direction.py) verifies the
norm and projective identities, the bidegree calculation, the
exceptional form and numerical bounds. It also checks (4) directly
on local branches, including all three remainders of $E$ modulo three.
