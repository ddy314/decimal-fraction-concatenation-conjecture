# Fixed polynomial quotients on the simultaneous lifts

The [projection equations](a2-ray24-digit-synchrony.md) give
finite quotients if one extra coincidence is known. We examine
whether a finite quotient can instead be extracted from the two
lift identities and the generic decimal orders alone. In this
calculation the real weight and the two decimal orders allow
arbitrary polynomial cancellations on the common lift, in every
degree. Even separating the powers of 2 and 5 is allowed.

**Result.** A nonzero expression of the class below whose two
decimal divisibilities pay for its real weight is a constant
times a Laurent monomial in $2^E,5^E$. Without separating the
primes, it is a constant times a power of $z$. In particular
fixed bilinear and quadratic polynomials in the lifts cannot
produce a new finite quotient by this test without an extra
constraint.

The orders here are formal orders with independent unit
parameters. This result does not apply to additional
cancellation at a particular integer point, to an extra
equation on a projection, or to coefficients chosen from the
changing residue digits.

## The base and the three independent parameters

Work over $\Omega=\overline{\mathbb Q}$ and let $K_0$ be the
function field of
$$
       X^2=(Az^2-31)k^2+2c_0h_0 z^3 k-c_0^2 z^4 .
$$
Use all constants and signs from the
[common lift](a2-ray24-digit-biquaternion.md).
Write $V=c_0z^2-h_0zk+iX$, $\bar V=c_0z^2-h_0zk-iX$.
Over $K_0$ take independent nonzero parameters $\Theta,g,v$.
Their other coordinates and those of $u$ are Laurent monomials
times rational functions on the base. Explicitly,
$$
 \begin{gathered}
 \bar\Theta=z/(q\Theta),\qquad \bar g=k/g,\qquad
 v^\tau=V/(\mu g^2v),\qquad
 v^\iota=\ell_+/(\nu^\tau v^\tau),\qquad
 v^{\tau\iota}=\ell_-/(\nu v),\\
 u^\tau=\frac{V+\ell_- k/(s/i)}{e\Theta g v}.                 \tag{1}
 \end{gathered}
$$
Recover the remaining $u$ coordinates by applying $\tau,\sigma$
and their product to the last formula. Here $\sigma$ exchanges
$\Theta,\bar\Theta$, fixes $g$ and acts on $v$ as $\tau$.
The involution $\tau$ fixes $\Theta,g$. These operations act on
the constants as in the common lift.

These parameters actually give the generic algebraic lifts.
For example multiplying the last expression by its $\tau$
transform gives $u u^\tau=t(X-sk)/(\gamma_0\Theta^2)$ by
the two products of the common lift. For $u u^\sigma$ the
numerator is
$$
       (V+\ell_+ k/(s/i))(V-\ell_- k/(s/i))
                        =2zV(c_0 z-H_-k).
$$
The denominator is $2 b^\tau z V/q$, with
$b=-qH_+/(A f^\tau)$, giving $fL_+$. The defining equation
of the second lift follows by multiplying it by $u^\tau$
and using these two norms. The formulas also apply at every
legal point. The rotated quantity $H_0$ of
[the mixed forms](a2-ray24-digit-synchrony-linear.md) is
included by its formula (2).

## Real and finite orders

Use the base weight $w(k)=w(z)=1$, $w(X)=2$, reducing
polynomials to degree at most one in $X$ and taking differences
on fractions. For a prime divisor $D$ of the affine base above
a prime $f_D$ of $\Omega[k,z]$, put
$d_D=[\kappa(D):\kappa(f_D)]\deg f_D$. As in the
[divisor calculation](a2-ray24-variable-columns.md#accounting-for-common-factors),
$$
                  2w(F)=\sum_D d_D\operatorname{ord}_D(F),
                         \qquad F\in K_0^\times .             \tag{2}
$$
Indeed the leading quadratic in $X$ is irreducible over
$\Omega(k,z)$, so the degree of the norm is $2w(F)$. Its
divisor on the affine plane gives the sum. The surface is
normal since the only possible singular point is the origin.

Assign weight $1/2$ to each of $\Theta,g,v$. Use the formal
divisors in the table, all affine prime divisors of multiplicity
one and $d_D=1$.
$$
 \begin{array}{c|c}
 \Theta& Z_+:\ z=0,\ X=sk\\
 g& K_+:\ k=0,\ X=i c_0 z^2\\
 v& S_+:\ \ell_-=0,\ V=0 .
 \end{array}                                                  \tag{3}
$$
All unspecified orders are zero. Write $Z_-$ for $z=0,X=-sk$.
These conventions make (2) true for each monomial with a
nonzero coefficient in $K_0$. The other coordinates in (1)
also have nonnegative orders. In fact
$$
 \operatorname{div}(V)=2 K_+ + S_+ + S_-,
       \qquad S_-:\ \ell_+=0,\ V=0
$$
by $V\bar V=S k^2$ and the two distinct roots of $S$.
The divisors of $v^\tau,v^\iota,v^{\tau\iota}$ are therefore
the other three components at the two roots. The numerator
for $u^\tau$ vanishes along $Z_+,K_+,S_+$, as required.
The conjugate formulas permute the components accordingly.
For $H_0$ use $c_0 z^2+i(X-sk)=V+(h_0 z+s/i)k$ at $K_+$
and $\operatorname{ord}_{Z_+}(X-sk)=2$. This proves the same
integrality for that coordinate.

Allow a finite Laurent sum with coefficients in $K_0$.
Collect equal monomials **before** computing any weights.
The real weight is the maximum and each divisor order the
minimum over its nonzero terms. These are the orders with
independent leading unit parameters. We require nonnegative
order at every affine divisor away from $z=0$. All polynomials
in the specified lifts meet this requirement, as do their
quotients by powers of $z$.

## Classification of equality

For one term $M=F\Theta^a g^b v^c$, (2) gives
$$
    2w(M)-\operatorname{ord}_{Z_+}(M)-
            \operatorname{ord}_{Z_-}(M)
                  =\sum_{D\nmid z} d_D\operatorname{ord}_D(M)
                  \ge0 .                                     \tag{4}
$$
In the equality case $F$ has no divisor away from
$Z_+,Z_-,K_+,S_+$ and has orders $-b,-c$ at the last two.
On the smooth projective generic conic over $\Omega(z)$
the only possible affine divisor of $F$ is thus $-b[K_+]$.
The two points at infinity are conjugate over this field, as
$Az^2-31$ is nonsquare in $\Omega(z)$. They must have equal
orders, hence $b$ is even. On that conic $V$ has a double
zero at $K_+$ and a simple pole at each infinity. Therefore
$$
                         F=V^{-b/2} C(z)
$$
for a rational function $C$. Indeed their quotient after
matching divisors is constant on the geometrically integral
projective conic.

At $\ell_+=0$ compare the orders on the two components
$V=0$ and $\bar V=0$. Both orders of $F$ must be zero, while
those of $C(z)$ are equal. Thus $b=0$. Now compare the two
components at $\ell_-=0$ to obtain $c=0$. Since $C(z)$ can
only have a finite zero or pole at zero, $F$ is a constant
times $z^n$ with $n\in\mathbb Z$.

In particular
$$
             \min(\operatorname{ord}_{Z_+} P,
                         \operatorname{ord}_{Z_-}P)\le w(P)
$$
for every nonzero sum. For equality every term must achieve
equality in (4), have both orders equal, and have weight
$w(P)$. The difference of the two orders on $z^n\Theta^a$
is $a$, so only a single power of $z$ remains. Outside this
case the gap is at least $1/2$ by the weight lattice.

## Separate decimal powers

Adjoin a parameter $Z_2$, put $Z_5=z/Z_2$ and replace $\Theta$
by $\Theta_2\Theta_5$. At a candidate these are
$Z_p=p^E$, $\Theta_p=\pi_p^{\lfloor E/3\rfloor}$, with
$\bar\Theta_p=Z_p/(p^{E\bmod3}\Theta_p)$.
Take $\alpha_p=\log p/\log10$ and assign weights
$\alpha_2,\alpha_2/2,\alpha_5/2$ to the three new independent
parameters $Z_2,\Theta_2,\Theta_5$. Allow their Laurent powers.
At each $p$ take the same two base orders at $Z_\pm$. Give
$Z_2$ order $[p=2]$ on both sides, and $\Theta_r$ order
$[p=r]$ on the plus side and zero on the minus side.
They have zero orders away from $z=0$. Denote the resulting
two minima on the Laurent sum by $v_{p,\pm}$.

For any term $M$, replacing the two orders subtracted in (4)
by $\sum_p\alpha_p(v_{p,+}(M)+v_{p,-}(M))$ gives the same
identity. Consequently
$$
                   \sum_p\alpha_p\min(v_{p,+} P,v_{p,-}P)
                                         \le w(P).
$$
For equality the previous conic argument first removes $g,v$.
Equal orders at each prime separately remove both
$\Theta_2,\Theta_5$. Every remaining term is proportional to
$Z_2^a Z_5^b$. Equal real weights force equal exponent pairs
by unique factorization. This proves the separate-prime claim.

This classification concerns scalar polynomial quotients obtained
from the generic divisibilities. It imposes no restriction on
an additional rank drop at the evaluated point.
