# Interpolation between the Gaussian and decimal factors

Write $\Theta=x_0+s x_1$, $g=y_0+i y_1$, $s^2=-31$ in the
[common lift](a2-ray24-digit-biquaternion.md). Thus
$$
     k=g\bar g,\qquad z=q\Theta\bar\Theta,\qquad
     V=c_0z^2-h_0zk+iX=\sigma_G g^2 .
$$
Here $q\in\{1,10,100\}$ and bars on $\Theta,g$ denote their
quadratic conjugates. The four rational coordinates
$P=(x_0,x_1,y_0,y_1)$ have fixed denominators and size
$O(\sqrt z)$. The two Gaussian coordinates are primitive
since a common prime would divide $k$ and $X$.

The following results concern individual solutions, with no
plane hypothesis. All implied constants are effective.

**Theorem.** Let $B\ge2$. Each of the following conditions
implies $E\ll 1+\log B$, with dependence also on $m$ in the
last condition.

1. Two independent rational homogeneous linear equations of
   integral coefficient height at most $B$ hold on $P$.
2. There are linear forms $a,b$ on $P$ over $K(i)$ with
   rational power-basis coefficients of numerator and denominator
   at most $B$ in absolute value such that
   $$
                      \Theta^2=g a(P)+\bar g b(P).            \tag{1}
   $$
   In particular this excludes all small quadratic presentations
   of the decimal rotation in the ideal of the two Gaussian
   coordinates, even using mixed terms.
3. The projective point $[P]$ is the image of a rational
   parameter under four binary integral forms of the same
   degree $m\ge1$, coefficient height at most $B$, without a
   common geometric projective zero.

The third part includes every rational line with small Plücker
height, and smooth rational points of curves with a given
birational parametrization. It makes no demand on the
normalization of a relation in $X/k,z/k$.

## Two independent powers

In this proof a small coefficient is an element of $K(i)$ of
absolute logarithmic height $O_m(1+\log B)$. All lists and degrees
are bounded in terms of $m$ alone. In particular a common
denominator of a list of small coefficients is polynomial in $B$
with degree bounded in terms of $m$.

We use repeatedly that every nonzero polynomial of bounded
degree with small coefficients vanishing at
$(\Theta,\bar\Theta)$ gives the claimed bound. Take the
coefficient norm down to $K$ after clearing denominators.
Cancel common powers of the second variable and specialize it
to zero. The resulting nonzero polynomial evaluated at $\Theta$
has order at least $E-2$ at the unit place above 5. Multiply
by its transform under $t\mapsto-t$ and use the
[power estimate (5)](a2-ray24-compact-direction.md#the-direction-at-the-unit-place).
The same holds in the rational coordinates $x_0,x_1$ by an
invertible linear change.

## Interpolation at the two Gaussian factors

Put
$$
         R=\frac{\Theta^2(X+sk)}{z^2}
                       =\frac{X+sk}{q^2\bar\Theta^2}.         \tag{2}
$$
Then $R\in K$ has bounded denominator and size $O(z)$.
Indeed $X+sk$ has order at least $2E-3$ where $\bar\Theta$
vanishes. At the primes over $k$, the ideals of $g,\bar g$
are coprime, because $k$ is odd and $y_0,y_1$ are coprime.
At these primes (2) gives
$$
            R\equiv i c_0\Theta^2\bmod g,\qquad
            R\equiv-i c_0\Theta^2\bmod \bar g .                \tag{3}
$$
Here $z$ is a unit, and the two congruences follow from $V$
and its Gaussian conjugate. In particular, given (1), take
$$
             R_0=i c_0(\bar g b(P)-g a(P)).
$$
Then
$$
                           R=R_0+\eta k                       \tag{4}
$$
for a small coefficient $\eta$. The two congruences bound
the denominator of $\eta$ by the common denominator and fixed
factors, including at ramified primes by working with ideals.
At every archimedean embedding the numerator is bounded by
$B^{O(1)}z$, while $k>5z$. Thus the multiplier has small
height. A bounded coefficient cost for interpolation **at
the actual point** suffices in this argument.

## The missing degree-two term

Assume (1). Regard its difference $F=\Theta^2-g a-\bar g b$
as a homogeneous polynomial over $K(i)$ in the four rational
coordinates. It vanishes at $P$, as does its complex conjugate
$F^*$. The two are coprime. Any common homogeneous factor of
positive degree would restrict on $y_0=y_1=0$ to a common
factor of $(x_0+s x_1)^2$ and $(x_0-s x_1)^2$, or vanish
identically on that plane, which is also impossible.
In particular $F=F^*=0$ is a cone of dimension two.

Equations (2) and (4) express
$$
          X=q^2\bar\Theta^2(R_0+\eta k)-s k .                 \tag{5}
$$
Subtract its complex conjugate with the rational coordinates
fixed. The resulting polynomial vanishing at $P$ has degree-two
part $-2s k$ and degree-four remaining part. It cannot vanish
identically on a geometric component of the cone meeting
$k\ne0$. Indeed scaling a point on a cone separates these
two degrees. Equivalently, all geometric components of a
homogeneous ideal are stable under nonzero scalar multiplication.
So the three equations on $k\ne0$ cut out a set of dimension
at most one.

It follows that $x_0,x_1$ satisfy a nonzero polynomial with
small coefficients. For explicit uniformity add the equation
$k t=1$ and eliminate the other variables in a fixed lexicographic
order. In a fixed number of variables and degrees the necessary
arithmetic operations are bounded independently of the
coefficients. One elementary justification uses Buchberger's
algorithm with fixed selection rules. For each arithmetic
operation retain both possible branches of a zero test. This
finitely branching tree has bounded depth. Along any infinite
branch reduction within a single division cannot continue
indefinitely because leading monomials strictly decrease. An
infinite sequence of new remainders is also impossible because
their leading monomials strictly enlarge the monomial ideal.
Between additions there are only finitely many pairs. This
argument works even for formal zero tests if every retained
term is treated as nonzero until combined again and leading
terms in a division are cancelled by construction. Equivalently
one can discard inconsistent branches by testing the finitely
many polynomial equalities and inequations over the algebraic
closure at each node. The resulting finite tree is computable.
The elimination theorem and elementary height inequalities
give the claimed bounds. The two-power estimate proves part 2.

For part 1, the line cut out by the two rows projects in rank
two onto each coordinate pair, unless a small rational linear
equation holds on one of the pairs. The latter case follows
from the power estimate or primitivity and $k>5z$. In rank two
express $\Theta$ as a small linear combination of $g,\bar g$
by Cramer's rule and apply part 2.

## All rational parametrizations

Write the four forms as $L_0,L_1,M_0,M_1$. Take the parameter
$(a_1,b_1)$ primitive integral, put $M=\max(|a_1|,|b_1|)$,
and write $P=\lambda(L_0,L_1,M_0,M_1)(a_1,b_1)$ with
$\lambda\in\mathbb Q^\times$. Then $\lambda$ is small and
$$
                        M^{2m}=z B^{O_m(1)}                  \tag{6}
$$
with the estimate in both directions. In fact the degree
$2m-1$ monomial multiples of the four forms span that degree
since two generic combinations have no common zero. A nonzero
maximal minor and its adjugate bound the gcd of the four
values by $B^{O_m(1)}$ and the maximum of their absolute values
below by $M^m/B^{O_m(1)}$. Use fixed denominators and the
primitivity of the Gaussian pair to bound both the denominator
and numerator of $\lambda$.

Set $Z=L_0+sL_1$ and $G=M_0+iM_1$. Let $D_1$ be the primitive
rational common factor of $M_0,M_1$, with integral coefficients.
It has coefficients polynomial in $B$ by the Mahler measure
bound. At the parameter, $D_1(a_1,b_1)$ is a nonzero integer
of size at most $B^{O_m(1)}$ by Gauss's lemma and primitivity.
The two binary forms $G_1=G/D_1,\bar G_1=\bar G/D_1$ are
coprime. If one original coordinate is identically zero the
Gaussian direction is constant and the assertion follows
directly. Otherwise choose a binary form $P_0$ of degree $2m$
with small coefficients satisfying
$$
     P_0\equiv i c_0 Z^2\bmod G_1,\qquad
     P_0\equiv-i c_0 Z^2\bmod\bar G_1 .                       \tag{7}
$$
Indeed the two forms generate every homogeneous form in degree
at least $2\deg G_1-1$ by the binary resultant. Use a maximal
minor to bound the coefficients, taking $P_0=0$ when both
forms are constant.

In (4) use $R_0=\lambda^2 P_0(a_1,b_1)$. Congruences (7)
give the required local divisibilities (3) after multiplying by
a small common denominator, also absorbing the value of $D_1$
and the numerator and denominator of $\lambda$. The size bound
follows from (6). Thus (4) still holds with small $\eta$.

Now (5) and its complex conjugate give a nonzero polynomial
in the two parameter variables. Its degree-$2m$ part is
$-2s\lambda^2(M_0^2+M_1^2)$ and the remaining terms have
degree $4m$. It has small coefficients. Adjoin
$x_j=\lambda L_j$ for $j=0,1$ and eliminate the parameters
as above. The image has dimension at most one, so a nonzero
small polynomial in $x_0,x_1$ results. The two-power estimate
finishes the proof.

## Any two coprime quadrics, including the genus-one case

**Theorem.** If $P$ lies on two coprime homogeneous integral
quadrics $F_1,F_2$ of coefficient height at most $B\ge2$, then
$$
                       E\ll 1+\log B .
$$
No assumption on geometric irreducibility, singularities or
a parametrization is needed. In particular this applies to
smooth intersections of two quadrics of genus one. It also
applies to a linear equation and a quadric not divisible by it,
by squaring the linear equation.

It suffices to obtain one identity
$$
       D=A_1\Theta^2+A_2\bar\Theta^2=g a(P)+\bar g b(P),       \tag{8}
$$
where $A_1,A_2$ are small and not both zero, $a,b$ are linear
with small coefficients, and the point is on a cone of
dimension at most two given by small equations. The cone
can be the original intersection throughout.

To see this, take $R_*=A_1 R+A_2 R^\sigma$ with $\sigma$
fixing $i$. Both terms have the same signs in (3) with the
appropriate square in place of $\Theta^2$. Interpolation
therefore gives
$$
      R_*=Q(P),\qquad Q=i c_0(\bar g b-g a)+\eta k
$$
with small $\eta$. Write $D'=A_1\Theta^2-A_2\bar\Theta^2$.
Now $D X=z^2 Q-s k D'$. If $A_1 A_2=0$, the degree-two
argument of (5) applies after exchanging conjugates if needed.
Otherwise substitute in the original conic to get
$$
 (z^2 Q-s k D')^2+31k^2D^2
          -z^2 D^2(A k^2+3720zk-c_0^2 z^2)=0.                \tag{9}
$$
The lowest homogeneous term, of degree eight, is
$$
      31k^2(D^2-(D')^2)=124A_1 A_2 k^2\Theta^2\bar\Theta^2 .
$$
It is nonzero wherever $kz\ne0$. As in (5), the new equation
reduces the dimension on the open set containing the candidate
to at most one. Project to the decimal coordinates and apply
the two-power estimate. This proves the sufficiency claim.

Restrict $F_1,F_2$ to $y_0=y_1=0$. If their restrictions span
two dimensions, cancel the coefficient of $\Theta\bar\Theta$
in a nonzero linear combination of them. The remaining
restriction gives the left side of (8). All discarded terms
are in $(g,\bar g)$ and give its right side upon evaluation.
The coefficients are small by linear algebra.

Otherwise some nonzero small combination is identically
$g a+\bar g b$ with linear forms $a,b$ over $\mathbb Q(i)$.
It vanishes at $P$, so
$$
                   a(P)=\lambda\bar g,\qquad b(P)=-\lambda g .
$$
The Gaussian number $\lambda$ has small height since $g,\bar g$
are coprime, both have modulus $\sqrt k$, and both linear forms
have size $B^{O(1)}\sqrt z$ with controlled denominators.
At least one of the last two linear equations is nonzero as a
polynomial, as otherwise $g a+\bar g b$ was the zero polynomial.
Take a nonzero rational component $L$ of it. If $L$ only uses
the Gaussian coordinates, primitivity proves the result.
Otherwise the restrictions of $x_0 L,x_1 L$ are independent.
Use these two equations to construct (8), retaining the original
two coprime quadrics to bound the dimension of the cone. This
completes the proof.

This result does not force the existence of two sufficiently
small independent equations. A single arbitrary quadric still
leaves a surface in projective space.

## One quadric through the entire decimal line

If a single nonzero quadric $F$ vanishes identically on the
line $g=\bar g=0$ and does not factor into rational linear
forms, its height alone gives the same bound. Indeed write
$F=y_0 L_0+y_1 L_1$ with rational integral linear forms.
Primitivity gives $L_0(P)=\lambda y_1$ and
$L_1(P)=-\lambda y_0$ with bounded denominator. Also
$|\lambda|\ll B$ since the larger Gaussian coordinate is
$\gg\sqrt z$. The two linear equations are independent.
Otherwise $L_0-\lambda y_1$ and $L_1+\lambda y_0$ would be
multiples of one rational linear form, giving a factorization
of $F$. Apply part 1 of the theorem.

In particular for every nonzero integral $2\times2$ matrix $M$
of height at most $B$,
$$
          (x_0,x_1)M(y_0,y_1)^t=0\quad\Longrightarrow\quad
                            E\ll1+\log B .
$$
Full rank gives an irreducible bilinear form. In rank one a
linear equation on one of the two individual pairs holds,
which has already been treated. This is a single-equation
bound for **any** bilinear relation between the decimal and
Gaussian directions.
