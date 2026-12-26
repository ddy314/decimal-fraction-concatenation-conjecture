# Rigidity of a simultaneous angular two-descent

The [elliptic points](a2-ray24-angle-joint.md#the-two-points) have
a common feature. Their first coordinates have the shape
$775^2 c^4 B/W^2$ for **one linear form** $W$ on the plane of
directions. Here is a converse using this shape alone. Neither the
second coordinates of the points nor a consistent choice of their
signs needs to be supplied.

## The common square reconstructed from the pencil

Let $P$ be a positive definite rational binary quadratic with square
determinant. All determinants use symmetric matrices, so that the
off-diagonal coefficient is half the mixed coefficient.
Take nonzero rational linear forms $\mu,c$ with
$A=3264P-625\mu^2$ positive definite. Put
$$
 \begin{gathered}
 f=496,\qquad B=P-\mu^2,\quad D=2639c^2+f^2P,\quad
 \Delta=D^2-4f^2c^2 A,\\
 a=-31(PD-2Ac^2),\quad b_0=775^2 c^4 B,\qquad
 \Phi_W=A W^4+a W^2+b_0 .
 \end{gathered}
$$
For a rational linear form $W$ independent of $c$, the following
are equivalent.

1. The binary sextic $\Phi_W$ is a square over $\mathbb Q$.
2. For the **specified** positive number
   $$                   T=\frac{31\cdot3264\det P}{\det A},          \tag{1} $$
   there is a rational linear form $H$ with
   $$
        H^2=T(AT-31P),\qquad W^2=DT+2fc H-31c^2 .                    \tag{2}
   $$

For every direction with $b_0 W\ne0$ and nonsingular elliptic curve
$y^2=x(x^2+ax+A b_0)$, the test that $\Phi_W$ is a square there
is exactly the rational point test at $x=b_0/W^2$. Indeed the
right side at this abscissa is $(b_0/W^3)^2\Phi_W$.
Thus (1) and (2) reconstruct both angular quadrics with $T=t^2$,
$H=tn$ when $T$ is a rational square.

**Proof.** Set $U_0=W^2+31c^2$, $M_0=D U_0-62 f^2 c^2 P$.
We use
$$
 \begin{aligned}
 M_0^2-4f^2 c^2\Phi_W &= \Delta U_0^2,\\
 \Delta T^2-2 M_0 T+U_0^2
                   &=(U_0-DT)^2-4 f^2 c^2 T(AT-31P).        \tag{3}
 \end{aligned}
$$
Both follow by expansion, using $Ac^2-PD+f^2P^2=625 c^2 B$.
The first line does not require either of the angle equations.

If $\Phi_W=G^2$, the factors $M_0\pm 2fc G$ are homogeneous
quartics. The form $U_0$ is irreducible over $\mathbb Q$, with
determinant 31 times a nonzero rational square. In particular
$U_0$ cannot divide $P$. Thus it cannot divide $M_0$ either.
Its whole square must divide one of the factors. Neither factor
vanishes identically since $\Delta$ is nonzero at $c=0$.
The two factors are therefore $U_0^2/T$ and $\Delta T$ in some
order, for a nonzero rational constant $T$. Taking their sum gives
the vanishing of the second line of (3). Consequently
$H=(U_0-DT)/(2fc)$ has polynomial square, hence is itself a linear
polynomial by unique factorization.

Now $\det(AT-31P)=0$. The roots are $31/3264$ and the value in
(1), by the rank-one difference defining $A$ and the product of
the roots. The first would give $H^2=-625 T^2\mu^2$, impossible.
Conversely (2) and (3) give the square
$$
              \Phi_W=\left(\frac{M_0-\Delta T}{2fc}\right)^2.
$$
The rational function inside the square is again a polynomial.
This proves the equivalence. If $W$ is a nonzero multiple of $c$,
then $\Phi_W/c^2$ is strictly negative at $c=0$, excluding such a
square outright.

## Recovering the conic without a prescribed hypotenuse

The following specialization starts before testing the Gaussian
product. Put $z=10^E$, $t=z/2$, $h=25t$, $C=6ft^2/5$,
$S=3264t^2-31$, $d=S-h^2$. In Cartesian coordinates $p,q$ assume
$$
 \begin{gathered}
 P=p^2+q^2,\quad h\mu=Mp+Nq,\quad c=5(Vp+Uq)/(6t),\\
 M,N,U,V\in\mathbb Z,\qquad M^2+N^2=S,\qquad
                    5z< k_0=\sqrt{U^2+V^2}<6z .
 \end{gathered}
$$
There is **no** assumption that $k_0$ is integral or that the two
pairs satisfy a common product equation.

**Theorem.** For any nonzero rational linear form $W$ the square
condition on $\Phi_W$ holds if and only if $k_0$ is integral and
for one $\epsilon=\pm1$ we have
$$
       \epsilon(M+iN)(U+iV)=C-h k_0+iX,\qquad
              W=\pm125\,(Up-Vq+\epsilon k_0\mu)/6 .          \tag{4}
$$
The sign $\epsilon$ is unique because $C-h k_0>0$.
In particular $X=\epsilon(MV+NU)$ satisfies the original conic. The other
integrality tests, coprimalities and real windows still apply.

To see this, $\det A=3264\cdot31/t^2$ so (1) gives $T=t^2$.
By (2) write $H=t n$ with $n=\pm(Np-Mq)$.
Perform the real orthogonal change to axes
$(U,-V)/k_0,(V,U)/k_0$. Write $c=l y$, $n=\alpha x+\beta y$
in these coordinates. Thus $l=5 k_0/(6t)$ and
$\alpha^2+\beta^2=S$. The second equation becomes
$$
 W^2=f^2t^2 x^2+2fl t\alpha xy+
             (f^2t^2+2fl t\beta+d l^2)y^2 .
$$
After a sign change $W=ft x+l\alpha y$. The last coefficient
therefore forces
$$
                 (\beta+C/k_0)^2=h^2 .
$$
Since $h+C/k_0>\sqrt S$, the negative choice of the square root
is impossible. Write $n=\epsilon(Np-Mq)$, $\epsilon=\pm1$.
Then $\epsilon(MU-NV)=C-hk_0$ and $k_0$ is rational, hence integral.
In these axes $Up-Vq=k_0x$ and
$\epsilon h\mu=((C-hk_0)x+X y)/k_0$. Using
$\alpha=X/k_0$ gives precisely (4). Reversing the coefficient
comparison proves the converse. The sign of the Gaussian pair
is needed since all the input forms depend only on $\mu^2$.

In particular for the data of an actual solution in their original
orientation, the only two nonzero linear forms are $Z,-Z$. This
assertion assumes no regularity of the square roots as functions
of the direction.

## A linear number of probes

For the integer data of the preceding theorem assume $E\ge2418706$
and put $L=\log z$. Let $e_1,e_2$ be any two independent integer
vectors of lengths at most $260z$. In particular both angular
reduced bases are allowed. Let $W$ be any nonzero rational linear
form whose values on $e_1,e_2$ have a common positive denominator
and two numerators all at most $z^{10}$ in absolute value.
No prior knowledge of the form is required.

If $\Phi_W$ is a rational square on more than three quarters of
$$
          e_2+j e_1,\qquad 1\le j\le \lceil10^6 L\rceil,      \tag{5}
$$
then (4) holds. The implication holds simultaneously for all the
indicated $W$. In particular an alternative linear denominator
has to fail on at least a quarter of the probes. The form in (4)
and its negative pass **all** probes and satisfy the height bound.
The assertion refers to $\Phi_W$ itself, so zero values and
directions of bad reduction need no convention about elliptic curves.

**Proof.** Write $q_0$ for the common denominator. The polynomial
$$
            F(j)=(6th q_0)^6\Phi_W(e_2+j e_1)
$$
is integral of degree at most six and coefficient sum below
$z^{125}$. In fact $6th q_0<z^{13}$ and the linear inputs
$p,q,c,\mu,W$ have coefficient sums below $3z^{10}$. Only $W$
requires that last exponent, the others have sums below $10^5z$.
In the sextic $W$ occurs to degree at most four. If $F$ is a
constant times a rational square, even one nonzero square value
suffices. This applies also to the polynomial of degree zero,
with the identically zero case immediate. Homogenizing back to
degree six preserves the square property in this case.

Suppose otherwise. As in the
[uniform residue sieve](a2-ray24-angle-joint.md#an-elementary-uniform-sieve-for-a-fixed-square-class),
take $H_0$ to be the product of the distinct primitive irreducible
factors. Its coefficient sum is below $z^{900}$ since
$125+6\cdot126<900$. The primes of the leading coefficient of
$F$ and $\operatorname{Res}(H_0,H_0')$ have product below
$z^{12000}$ using the determinant of size at most 11.

There is a prime outside this product in $(10^6,Y]$ with
$Y=\lfloor10^5L\rfloor$. Indeed the logarithm of the least common
multiple up to $Y$ is at least $(Y-1)\log2-\log(Y+1)$.
The central binomial coefficient of order $2\lfloor Y/2\rfloor$
divides that multiple by counting carries, and is at least
$2^{Y-1}/(Y+1)$. Higher powers contribute at most $\sqrt Y\log Y$.
Thus $\sum_{p\le Y}\log p>.6Y$, whereas the primes to be discarded
cost at most $12000L+10^6\log(10^6)$. For the first inequality
use $Y>5\cdot10^{11}$ and $\log 2>.69$.

At such a prime at most $.61p$ residue classes can give square
values by the elementary polynomial estimate in the linked sieve.
For $J_0=\lceil10^6 L\rceil$, at most $.61(J_0+p)<.75J_0$ indices
can pass. This contradiction proves (5).

The reconstruction recognizes a single linear form from simultaneous
tests, up to the inevitable sign. On the three-dimensional
[fourth-precision data](a2-ray24-fourth-root.md#the-exact-test)
one must still impose the rank-one condition giving $\mu^2$.
The rigidity result does not prove that the actual form $Z$ fails,
since an actual solution supplies its compatible family identically.

[Verifier](../checks/ray24/angle_agent_joint_rigidity.py)
