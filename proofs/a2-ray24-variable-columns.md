# Arbitrary precision and size in auxiliary pairs

There is an unconditional limitation on using more two-dimensional
congruence lattices at the Euclidean stop. The precision may vary from
one lattice to another, the two coordinate bounds may be asymmetric,
and the local slopes may have arbitrary higher coefficients, including
corrections after order three. This extends the inequality in the
[two-basis calculation](a2-ray24-joint-contacts.md). That calculation
also classifies the balanced polynomials at its two particular slopes.

## Statement

Work in
$$
 R=\overline{\mathbb Q}[k,z,X]/(X^2-F),\qquad
 F=(A z^2-31)k^2+bz^3 k-c^2 z^4,\qquad
 (A,b,c)=(2639/4,3720,744/5).
$$
Use weight $w$ with $w(k)=w(z)=1$, $w(X)=2$ after reduction to degree
at most one in $X$. At $z=0$ take either branch
$X=\pm sk+O(z^2)$ with $s^2=-31$, leaving $k$ free.

For each $1\le j\le n$ choose $h_j>0$, $-h_j\le g_j\le h_j$ and two
series $r_{j,\pm}(z)\in\overline{\mathbb Q}[[z]]$ with **distinct
nonzero** constant terms. Give a variable $t_j$ weight $g_j$.
For a polynomial $P\in R[t_1,\ldots,t_n]$ write $w_g(P)$ for the
maximum weight of its monomials. Compute $v_\pm(P)$ by substituting
on the two branches
$$
                 t_j=r_{j,\pm}(z)+z^{h_j}V_j,                  \tag{1}
$$
with all errors $V_j$ algebraically independent over the series field.
For nonintegral $h_j$, expand in these variables and take the minimum
of the ordinary orders plus the error weights.

**Theorem.** For every nonzero $P$, writing $m_j=\deg_{t_j}P$,
$$
 \boxed{\quad v_+(P)+v_-(P)
        \ \le\ 2w_g(P)+\sum_j m_j(h_j-g_j).\quad}             \tag{2}
$$
In homogeneous coordinates $t_j=B_j/A_j$ give $(A_j,B_j)$ weights
$((h_j-g_j)/2,(h_j+g_j)/2)$. For a polynomial homogeneous in each
column the right side is simply twice its weight. A missing top
power upon dehomogenizing corresponds to a factor $A_j$. The
factor $A_j$ cannot
increase the left side or decrease the right side.

For example one may take $h_j=4$, $g_j=1$ and either the expansion
of $\pm\sqrt{A z^2-31}$ or just its terms through order two.
Precision four does not require an additional inequality or a
restriction on the degree of the test polynomial.

## Accounting for common factors

Write $K=\mathrm{Frac}(R)$. All three functions $w_g,v_+,v_-$ are
additive on products and extend to fractions. For the weight, the
leading equation for the associated graded ring is integral, since
$Ak^2+bkz-c^2 z^2$ has distinct linear factors. For the local orders
use the free errors in (1).

We will factor polynomials over $K$. Here is the correction needed
to use rational functions as coefficients without assuming unique
factorization over the algebraic closure. For a prime divisor $D$
of the affine surface over a prime $f$ of $\overline{\mathbb Q}[k,z]$
put
$$
 d_D=[\kappa(D):\kappa(f)]\deg f,\qquad
 a_D(P)=\min_{\text{coefficients }u\ne0}\operatorname{ord}_D(u).
$$
The surface is normal. Indeed it is a hypersurface, and the only
possible singular point is the origin. The quadratic in $k$ has
discriminant $4c^2 z^4(816z^2-31)$, whose nonzero roots are simple,
and at a zero of $Az^2-31$ the linear coefficient is nonzero.
The two divisors over $z=0$ have weight $d_D=1$. By the norm formula
for a finite map, for $u\in K^\times$,
$$
         2w(u)=\deg N_{K/\overline{\mathbb Q}(k,z)}(u)
                =\sum_D d_D \operatorname{ord}_D(u).          \tag{3}
$$
Use degree of numerator minus degree of denominator. The first
equality also follows by multiplying by the conjugate under $X\mapsto-X$.
For the second, localize the base at each prime $f$. The valuation of
the norm of an integral element is the length of the cokernel of
multiplication over that discrete valuation ring. Splitting that
length over the primes above $f$ gives the residue degrees in (3).

For polynomials over $K$ we prove the stronger assertion
$$
 v_+(P)+v_-(P)+\sum_{D\nmid z} d_D a_D(P)
       \le 2w_g(P)+\sum_j m_j(h_j-g_j).                       \tag{4}
$$
Both sides add under products, for the common factors by Gauss's
lemma. They agree on scalars in $K^\times$ by (3). When $P$ has
coefficients in $R$ the extra sum is nonnegative. It suffices to
prove (4) for irreducible polynomials over $K$ by induction on the
number of variables actually occurring. In an induction step we may
therefore clear any denominators.

## Removing columns

Suppose first that one variable $t=t_j$ has degree $m\ge2$.
Use the nonzero discriminant $\Delta$ of $P$ in $t$, which is a
polynomial in fewer variables. It is homogeneous of degree $2m-2$
in the coefficients and isobaric of index $m(m-1)$ in the powers
of $t$. Thus, writing $q=2m-2$,
$$
 \begin{aligned}
 v_\pm(\Delta)&\ge qv_\pm(P)-m(m-1)h_j,\\
 w_g(\Delta)&\le qw_g(P)-m(m-1)g_j,\qquad
 a_D(\Delta)\ge q a_D(P).
 \end{aligned}                                                \tag{5}
$$
The first inequality is the discriminant transformation under (1).
Every remaining partial degree is at most $q m_i$. Since $h_i-g_i\ge0$, substitute
(5) in (4) for $\Delta$ and divide by $q$. This gives exactly (4)
for $P$.

If every degree is one and at least two variables remain, write
$$
             P=(1,t_i)\,M\,(1,t_j)^t .
$$
The determinant $\Delta=\det M$ is nonzero, since rank one over
the fraction field of the other variables would factor $P$ by
Gauss's lemma. This time
$$
 \begin{aligned}
 v_\pm(\Delta)&\ge2v_\pm(P)-h_i-h_j,\\
 w_g(\Delta)&\le2w_g(P)-g_i-g_j,\qquad
 a_D(\Delta)\ge2a_D(P).
 \end{aligned}
$$
Indeed the two changes in (1) multiply the determinant by
$z^{h_i+h_j}$. The remaining partial degrees at most double.
Again (4) follows by induction.

## The last linear column

Write $P=A_1+t B_1$, $B_1\ne0$, with weights $g,h$ as above. Use
the derivation
$$
              D_k=2X\partial_k+F_k\partial_X,\qquad
              J=A_1D_k B_1-B_1D_k A_1 .
$$
It raises weight by at most one. At each formal branch it is
$2X$ times differentiation with respect to $k$ and cannot decrease
order. The local slopes are independent of $k$. Thus
$$
  w(J)\le 2w_g(P)-g+1,\qquad
  v_\pm(J)\ge2v_\pm(P)-h.                                   \tag{6}
$$
For the latter, use $J=P D_k B_1-B_1 D_k P$ after substitution,
and $v_\pm(B_1)\ge v_\pm(P)-h$ from the coefficient of the free
error.

If $J=0$, the ratio $A_1/B_1$ belongs to $\overline{\mathbb Q}(z)$.
Indeed the derivation is nonzero on the geometrically integral
generic conic, so its constants are algebraic over
$\overline{\mathbb Q}(z)$ and the latter field is relatively
algebraically closed there. Remove a scalar to take $A_1,B_1$
coprime polynomials in $z$ alone. The extra sum in (4) is now zero.
One of the two orders of $P$ is zero by the distinct constant
terms. If the other is positive, $B_1(0)\ne0$ and that order is at
most $h$. Also $w_g(P)\ge\max(0,g)$ if both coefficients are nonzero.
The single term $t$ satisfies (4) since $h+g\ge0$.

For $J\ne0$ we need to recover the one unit in the first bound of
(6). In fact
$$
        \sum_{D\nmid z}d_D\operatorname{ord}_D(J)
            \ \ge\ 2+2\sum_{D\nmid z}d_D a_D(P).              \tag{7}
$$
To see nonnegativity of each difference, at the generic point of
$D$ divide $A_1,B_1$ by a common local factor of order $a_D(P)$.
The Wronskian scales by its square and the residual Wronskian is
regular. To obtain **two extra units**, use the two points
$$
 z=z_0,\quad 816z_0^2=31,\quad
 k=k_0=-bz_0^3/(2(Az_0^2-31)),\quad X=0 .
$$
These points are smooth on the surface by the simple discriminant
zeros, and $D_k$ vanishes at both. In the local ring at either
point divide by the full common divisor of $A_1,B_1$. This is
possible since the smooth local ring is factorial. The remaining
Wronskian vanishes at the point. Thus the effective divisor in (7)
after subtraction passes through both points, with $z\ne0$.

It cannot have total weighted degree one. Such a divisor would have
to lie over the affine line through the two projected points and
have residue degree one over that line. The line is $k=\lambda z$,
$\lambda=k_0/z_0\ne0$ the same at both points. But
$$
   F(\lambda z,z)=z^2\big((A\lambda^2+b\lambda-c^2)z^2-31\lambda^2\big)
$$
is not a square in $\overline{\mathbb Q}(z)$, having two simple
nonzero roots. This proves (7). Applying (3) to $J$ and using
(6)–(7) gives (4), completing the induction.

## Scope

The proof works with formal congruence information and independent
errors. It does not forbid a further congruence involving those errors,
nor one coming from a larger lattice with three or more coordinates
per column. In particular it cannot decide if the
[intersection bound](a2-ray24-intersection.md) holds.

The [check](../checks/ray24/variable_columns.py) tests the node,
discriminant and determinant identities and exercises the inequality
on finite matrices with varying precisions and weights.
