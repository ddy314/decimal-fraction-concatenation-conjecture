# Uniform polynomial avoidance with multiple roots

The estimate here is **conditional** on [Chen, Theorem 2.1 and the
local rules in §3, v1](https://hexagonmath.org/pdf/2612.02852v1#page=3).
The [posting](https://hexagonmath.org/2612.02852v1) records no human
verification. We give the construction of the flags, including their
stability and dependence on the input, separately. We do not assume
an exceptional-set theorem for surfaces.

Use $z=10^E$, $L=\log z$, and
$$
 F(K,Z)=(2639 Z^2/4-31)K^2+3720 Z^3 K-(744/5)^2 Z^4.
$$
Let $A,B\in\mathbb Z[K,Z]$ be of total degrees at most $d$, not both
zero, and put $b=1+\log(\|A\|_1+\|B\|_1)$. The norm is the sum of
absolute coefficients.

**Claim.** For an integral point with $|k|\le6z$, $|X|\le139z^2$,
$$
 X^2=F(k,z),\qquad A(k,z)+XB(k,z)=0
 \qquad\Longrightarrow\qquad
                 L\le C_d b^2.                              \tag{1}
$$
The constant is effective and uniform for fixed $d$. This includes
[all the remaining bidegrees](a2-ray24.md#shape-of-the-remaining-equations),
without a separability hypothesis on the leading form or the zero
fibre. It also includes polynomials in $X$ after reduction modulo
$X^2-F$, provided the remainder is nonzero. No bound on the number of
exceptional curves is needed to prove (1). **Using** (1) to exclude
a point would require an additional relation with suitable degree and
height, or another way of forcing such a relation. The proof does not
supply one.

## Bounded constructions

Throughout the proof, bounded means bounded effectively in $d$ alone.
Small coefficients are algebraic numbers of bounded degree and absolute
logarithmic height $O_d(b)$. We use bounded lists, so the joint affine
height is also $O_d(b)$. We may perform boundedly many field operations,
take roots of bounded-degree polynomials with small coefficients, or
take polynomial factors normalized to have one specified coefficient
equal to one. The root assertion follows from the local root bounds,
or the Mahler measure bound. Here is a reason for the more general
assertion used for factors and for subspaces below.

A nonempty constructible system over $\overline{\mathbb Q}$ of bounded
size and degree with small coefficients has a solution in small
coefficients. Work in a nonempty disjunct, combine inequations into
$g\ne0$, and project out a variable $y$. For given remaining variables
there is a suitable $y$ exactly when
$$
               g^D\notin (f_1,\ldots,f_s)
                     \subset\overline{\mathbb Q}[y],
$$
where the $f_i$ must vanish and $D\ge1$ bounds their degrees in $y$.
This is the univariate gcd test, including the zero ideal. Membership
is a linear rank test using multipliers of degree at most
$sD+D\deg_y g$ by successive extended gcd computations. Its minors
give a bounded Boolean combination of polynomial tests. Recurse and
lift using a root of one nonzero equation or, in the absence of one,
a nonnegative integer at most $\deg_y g$ avoiding $g=0$.

A normal closure of the resulting coefficient field with $i$ adjoined
has bounded degree and log root discriminant $\mathcal D=O_d(b)$.
Indeed the primitive integral minimal polynomials have coefficient
logarithms $O_d(b)$ and their leading coefficients and discriminants
control the ramified primes. At ramification index $a$ use the
different bound $a-1+a v_p(a)$ as in the
[one-interval proof](a2-ray24-jets.md#one-interval-at-one-label).

## A monic equation with no real branch at zero

The eliminant $A^2-FB^2$ is nonzero since $F$ has distinct roots
over $\overline{\mathbb Q(Z)}$. Clear constant denominators and write
$a(Z)$ for its leading coefficient in $K$. If $a(z)=0$ the elementary
root bound already gives $L=O_d(b)$. This includes the case where
the eliminant is independent of $K$ and vanishes at the point.

For each distinct root $K$ over $\overline{\mathbb Q(Z)}$ take both
points $(K,X)$ with $X^2=F(K,Z)$, counting a repeated point once.
Choose a bounded positive integer $c$ so that $K+cX$ separates this
finite set. Each pair forbids at most one $c$. Both $aK$ and $aX$
are integral over $\mathbb Q[Z]$ by the monic rescaling and the
quadratic formula for $(aX)^2$. Thus the product of
$$
               Y-a(Z)(K+cX)
$$
over the set is monic in $Y$ over $\mathbb Q[Z]$, of bounded degree
and with small coefficients. Equivalently take the squarefree part
in $Y$ of the product of
$(Y-aK)^2-c^2a^2 F(K,Z)$ over all roots with multiplicities. The latter
is computed by a resultant with only bounded degrees and divisions.
The monic factors specialize wherever $a(z)\ne0$, so the equation
holds at $Y=a(z)(k+cX)$ even at collisions.

For all sufficiently small **positive real** $Z$, the specialization
has no real $Y$. The leading quadratic coefficient of $F$ is negative
and its discriminant in $K$ is
$4(744/5)^2 Z^4(816Z^2-31)<0$. A real image would identify two
distinct conjugate points. They stay separated away from the finitely
many zeros of the nonzero discriminant of the monic squarefree product,
the exceptional leading coefficients and the discriminant of the
squarefree eliminant. If the two $X$ values on a branch coincide
identically, we used that point only once.

Denote this equation by $H(Y,Z)=0$, and its $Y$-degree by $D$.
At the candidate $y=a(z)(k+cX)$ is integral and
$\log\max(1,|y|)\le w L+O_d(b)$ for a bounded positive integer $w$.

## Removing ramification before taking jets

Put $\ell=D!$, write $E=n\ell+j$ with $0\le j<\ell$, and put
$T=10^n$, $l=\log T$. The case $n=0$ is immediate. For
$$
 P(Y,t)=H(Y,10^j t^\ell)
$$
take a monic irreducible factor $C\in\mathbb Q[t,Y]$ through $(y,T)$.
It has small coefficients and no real root for small $t>0$.
Its degree in $Y$ cannot be one. Degree two is dealt with below.

Every root of $P$ at $t=0$ has a formal expansion in nonnegative
integral powers of $t$. To recall the argument, a monic polynomial
over $\overline{\mathbb Q}[[Z]]$ with distinct root groups modulo $Z$
splits by coprime lifting, solving by Bézout at each order. In a
group of size $h>1$ with one special root, translate to remove the
coefficient of degree $h-1$. If the remaining lower coefficients
are not all zero, scale the variable by $Z^\rho$, where
$\rho=\min_i\operatorname{ord}_Z(a_i)/i>0$ for $a_i$ the coefficient
at degree $h-i$. Clear denominators by a power substitution and divide
by $Z^{h\rho}$. The new special polynomial has zero trace and a nonzero
lower coefficient, hence at least two groups. Induction gives a
common power substitution. For the least such power the cyclic
substitutions by roots of unity act faithfully on the $D$ roots,
so the power divides $D!$. Multiplication of $t^\ell$ by $10^j$
does not affect the argument.

Set
$$
 a_0=w\ell,\qquad N=3a_0-1,\qquad r=6a_0,\qquad M=rD+1.
$$
Only seek a polynomial identity modulo $t^M$,
$$
          P(Y,t)\equiv\prod_{i=1}^D(Y-f_i(t))\pmod {t^M},
              \qquad \deg f_i<M.                             \tag{2}
$$
Existence follows from the expansions. The constructible system
argument gives small coefficients without bounding analytic
convergence radii. Take a totally imaginary Galois coefficient field
$F_0$ as above. At each place $v$ above $p=2,5$, with
$\nu_v(p)=\log p$, choose one index $i(v)$ for which
$$
          \nu_v(y-f_{i(v)}(T))\ge r n\log p-O_d(b).           \tag{3}
$$
Indeed (2) bounds the valuation of the product from below by
$M n\log p-O_d(b)$. Each individual coefficient loss is $O_d(b)$
because the field degree is bounded. No compatibility between the
choices of indices is required.

## Selecting the test space

Assume $\deg_Y C\ge3$. Consider the $r$-dimensional polynomial space
$$
 \mathcal W=\langle Y^i t^h: 0\le i\le2,\ 0\le h\le N-i a_0\rangle
                      \quad\text{over }\overline{\mathbb Q}.
$$
All monomials have evaluated log size at most $N l+O_d(b)$.
Let $\mathcal W_{v,j}$ impose vanishing through order $j-1$ after
substituting $Y=f_{i(v)}(t)$. Put $\theta_p=\log p/\log 10$,
$n_v=[(F_0)_v:\mathbb Q_p]/[F_0:\mathbb Q]$, and
$$
 m(U)=\sum_{p\mid10}\theta_p\sum_{v\mid p}n_v
             \sum_{j=1}^{r-1}\dim(U\cap\mathcal W_{v,j}).
$$
At each place the codimension at stage $j$ is at most $j$.
Consequently $m(\mathcal W)/r\ge (r-1)/2=N+1/2$.

Among nonzero subspaces maximizing $m(U)/\dim U$ take one of least
dimension $s$. The bounded tables of intersection dimensions give
only finitely many possible slopes. They can be compared exactly
by comparing products of integer powers of 2 and 5 after clearing
denominators. There is an effective positive lower bound depending
only on $d$ on the gap between any two distinct slopes. Prescribing
the table for a maximizer involves just ranks of matrices, so a basis
$u_1,\ldots,u_s$ can be chosen with small coefficients. Enlarge to a
totally imaginary Galois field $F_1$ containing these, and use the same
filtrations at all extensions of each place. Sums of local degrees
preserve every slope. Write $e=[F_1:\mathbb Q]$.

The evaluation row $\lambda=(u_1(y,T),\ldots,u_s(y,T))$ is nonzero
unless $l=O_d(b)$. Indeed for a nonzero $u_i$ normalize one coefficient
to one and take the average of the Galois conjugates. This gives a
nonzero rational polynomial still of $Y$-degree at most two and with
small coefficients, vanishing at our rational pair if $u_i$ does.
Its resultant in $Y$ with $C$ is nonzero by irreducibility and bounds
$T$ by the root estimate. This step is why a factor through the
candidate was selected **after** the power substitution.

## The spectral comparison and the common divisor

At $v$ take as rows the successive Taylor coefficients of the $u_i$
on the chosen branch, keeping each new independent row, up to order
$r-2$. Complete to a basis at order $r-1$. Let $c_{v,i}$ be the
resulting orders in increasing order, with repetitions allowed, and
$B_v$ their mean. We have
$$
 \sum_{p\mid10}\theta_p\sum_{v\mid p} n_v B_v=m(U)/s\ge N+1/2 .
$$
Here and below $n_v$ is taken in the enlarged field. Give the rows
finite weights $(B_v-c_{v,i})n\log p$ and use zero weights elsewhere.
The flags have heights $O_d(b)$ by minors. For any proper nonzero row
subspace with annihilator $U'\subset U$ of dimension $h$, its finite
mass is
$$
                   l\big(m(U')-h m(U)/s\big).
$$
In fact the rank of each restricted row prefix is the dimension of
the prefix minus its intersection dimension with the row subspace.
Summing the successive weights gives the formula. By minimality this
mass is at most $-\eta_d l$ with $\eta_d>0$ effective.

Use the standard Euclidean metrics, and at the identity label only
put $q$ layers of the line of $\lambda$ on
$I=[1-1/(8r),1+1/(8r))$. Write $R_I=\int_I du/u^2$.
The added mass is at most $qR_I/e$, so stability holds if
$\eta_d l\ge qR_I/e$. For $s=1$ there is no stability test.

Let $g_v$ be the minimum valuation of the coordinates of $\lambda$.
For $v\mid10$, in a locally unimodular basis adapted to the row
flag, coordinate $i$ before primitive normalization has valuation at
least $c_{v,i} n\log p-O_d(b)$. Indeed (3) permits substitution of
the polynomial branch to this precision, and every coefficient of
lower order lies in the preceding row span. The
[isolated pivot argument](a2-ray24-jets.md#one-interval-at-one-label)
then gives the following lower bound on each primitive pivot before
frequency discount:
$$
 \begin{aligned}
 &n\log p\min_i\{c_{v,i}+u(B_v-c_{v,i})\}
               -g_v-O_d(b+q)\\
 &\hspace{15mm}\ge n\log p\,(B_v-1/8)-g_v-O_d(b+q).
 \end{aligned}
$$
For the loss one takes the integral part of the valuation in powers
of $p$ after primitive normalization and loses at most $q$ bracket
powers in the first $q$ layers. At the other places the primitive
pivots are nonnegative. On the other side the Euclidean line height
satisfies
$$
          h_2(\lambda)\le N l+O_d(b)-\sum_{v\mid10}n_v g_v.
$$
The negative valuations away from 10 cost at most the joint affine
height of the coefficients, by integrality of $y,T$. In particular
we do not assume a bounded common divisor at 2 and 5.

In Chen (2.6) there are no scalar contacts since the interval ratio
is below two. The finite flag heights contribute $O_d(b l)$ to $\Phi$.
The archimedean form is $O_d(q^2)$ by (2.5) with singleton classes
and envelope $q$ on $I$ at every label. The different term costs
$O_d(q^2 b)$. After division by $qR_I/e$ and cancellation of the
common divisor this gives
$$
                  (3/8) l\le O_d(b l/q)+O_d(q b).
$$
Choose $q=\lceil c_d b\rceil$ with $c_d$ large enough to absorb
the first term. Any failure of stability for this choice already
gives $l=O_d(b)$, and otherwise $l=O_d(b^2)$. These constants are
computable using just the bounded constructions and the stated
spectral formula.

## Quadratic factors after the substitution

Suppose $\deg_Y C=2$. Its discriminant $\Delta(t)$ is negative for
all sufficiently small positive $t$, and $\Delta(T)$ is a rational
square. Unless $l=O_d(b)$ this square is nonzero. At least one
**nonzero** root has odd multiplicity. Otherwise $\Delta$ is a
constant times a power of $t$ times a square over $\mathbb Q[t]$
and cannot change sign on the positive axis away from zeros.

Writing $T=10^\epsilon S^2$ with $\epsilon=0,1$ and $S$ a power of
10, take the squarefree part with its scalar in
$\Delta(10^\epsilon t^2)$, so
$$
 \Delta(10^\epsilon t^2)=f(t)g(t)^2,\qquad
               f(S)\in\mathbb Q^{\times 2}.
$$
The rational polynomial $f$ has small coefficients and at least
two distinct nonzero roots $\alpha,\beta$. In a splitting field
adjoin $a=\sqrt{S-\alpha}$, $b_1=\sqrt{S-\beta}$, and the corresponding
$a_0,b_0$ at $S=0$. Define
$$
 u=\frac{a+b_1}{a-b_1},\qquad u_0=\frac{a_0+b_0}{a_0-b_0}.
$$
All ratios are finite and nonzero. Since $(a+b_1)(a-b_1)=\beta-\alpha$,
$$
 u+u^{-1}=\frac{4S-2\alpha-2\beta}{\beta-\alpha},\qquad
 (u-u_0)(u-u_0^{-1})=\frac{4u S}{\beta-\alpha}.              \tag{4}
$$
Put $l_1=\log S$. All archimedean conjugates of $u$ have modulus
at most $\exp(l_1+O_d(b))$ by (4). Its finite denominator costs
$O_d(b)$ by the same monic quadratic, including the corresponding
bound for $u^{-1}$. Thus $h(u)\le l_1+O_d(b)$. By the product formula
in (4) at the places above 10, one of $u_*=u_0,u_0^{-1}$ satisfies
$$
    \sum_{v\mid10}n_v\nu_v(u/u_*-1)\ge l_1/2-O_d(b).
$$

Take $x^6=u/u_*\ne1$ in a totally imaginary Galois extension
containing all conjugates and $\mu_6$. Its degree is bounded and its
log root discriminant is $O_d(b)$ **even though $u$ can have large
height**. To see this, exclude 2, 3 and the primes in the denominators,
leading coefficient, constant term and discriminant of $f$, clearing
denominators first. Their logarithmic sum is $O_d(b)$. Elsewhere the
splitting field is unramified, the roots are distinct units on
reduction, and at most one $S-\alpha_i$ has positive valuation.
That valuation is even since $f(S)$ is a rational square. Thus the
square roots give unramified extensions, and $a\pm b_1$ are units
by their product. The same holds for all conjugates and at the
specialization zero. Adjoining the sixth roots is unramified there
as well. Use the different bound as before.

For clarity, the last comparison can again be made with Chen (2.6).
Choose at each place above 10 the closest sixth root $\zeta_v$ to $x$,
put $w_v=\max(0,\nu_v(x-\zeta_v)-q\log p)$ and $W=\sum n_v w_v$.
Use the flag $(\zeta_v,1)$ with weights $\pm w_v/2$, completed by
$(1,0)$, and $q=100e$ layers of $(x,1)$ at the identity on
$I=[2/3,4/3)$, with $e$ now the enlarged field degree. By
[factorization of $x^6-1$](a2-ray24-kummer.md#1-a-numerical-consequence-of-the-spectral-inequality),
$$
         W\ge l_1/2-O_d(b),\qquad h(x)\le l_1/6+O_d(b).
$$
On any single flag line the sum of $n_v w_v$ is at most
$h(x)+\log 2$ by the product formula. This gives stability for large
$l_1/b$ since $qR_I/e$ is bounded. The isolated pivots are at least
$w_v\min(u/2,1-u/2)$ at frequency $u$. With
$R_I=3/4$ and $J=1/4+\log(9/8)/2$ the resulting inequality is
$$
         (J-e\log\sqrt2/q) W\le R_I h(x)+O_d(b).
$$
The left coefficient exceeds $.30$, while $R_I/6=1/8$.
Hence $l_1=O_d(b)$, completing (1).

The [checks](../checks/ray24/ramified_jets.py) cover the symbolic
identities, examples of ramified and reducible substitutions, the
dimension calculation and the interval margins. They do not verify
the input preprint or turn the constants into a practical search.
