# Forcing a relation from contact on the two branches

Use the notation of the [power estimate](a2-ray24-spectra-shape-power.md).
We assume the same **conditional** input, Chen's Theorem 2.1 and
the local rules of §3. The rank estimates below are unconditional.
Write
$$
 X^2=F(k,z),\qquad F(K,Z)=(s^2+A Z^2)K^2+B Z^3 K-C^2 Z^4,
$$
where $s^2=-31$, $A=2639/4$, $B=3720$ and $C=744/5$. Assume
$z=10^E$, $L=\log z$, $\gcd(k,z)=1$, $5z<k<6z$ and
$|X|<139z^2$.

**Contact theorem.** Put $\gamma=543/500=1.086$. Fix a positive
integer $\ell$, write $E=\ell n+j$ with $0\le j<\ell$, and put
$T=10^n$. At each of $p=2,5$ suppose there is a polynomial
$f_p$ of bounded degree with algebraic coefficients of bounded
degree and log affine height at most $b\ge1$, in a chosen
embedding into $\mathbb C_p$, such that
$$
              \nu_p(k-f_p(T))\ge \gamma E\log p-O(b).          \tag{1}
$$
Here $\nu_p(p)=\log p$. The two choices can be unrelated. Then
$L=O(b)$ effectively, with constants depending only on $\ell$,
the degree bounds and the constant in (1).

For example take $\ell=1$. The two targets may be arbitrary
$\alpha_p+\beta_p z$ of the indicated heights. A second
formulation below allows an arbitrary polynomial congruence,
charging the multiplicity of the selected root at zero.

The method is to count the independent coefficients on the
surface before approximating $k$. The factor $Z^4$ in a product
of local coordinates and the small degrees on a conic at infinity
both enter this count. Using only the unrestricted two-variable
Taylor count would need $\gamma>9/8$ in the same argument.

## A bound for the initial rows with $K$ free

Give $K,Z$ weight one and $X$ weight two. Let $W_N$ be the span
over $\overline{\mathbb Q}$ of
$$
 K^i Z^j X^e,\qquad i,j\ge0,\quad e=0,1,\quad i+j+2e\le N.
$$
The normal form on $X^2=F$ shows that $D_N=\dim W_N=N^2+N+1$.
Choose a sign $\sigma=\pm s$ and use the branch
$$
 X_\sigma(K,Z)=\sigma K+\frac{A K}{2\sigma}Z^2+
                         \frac B{2\sigma} Z^3+O(Z^4).
$$
All coefficients are Laurent polynomials in $K$. For an integer
$J\ge0$ take the linear map given by this substitution modulo
$Z^J$. Its rank satisfies
$$
 \boxed{\quad R_N(J)\le
   \sum_{i=0}^N\min(J,2(N-i)+1)+\sum_{i=1}^N(J-4i)_+ .\quad} \tag{2}
$$
In particular for $0\le J\le N$ it is at most
$NJ-J^2/8+O(N)$ with an absolute effective error.

For the nonnegative powers of $K$ first use the parameter
$$
 \xi=Z\sqrt{1+(B/A)Z/K-(C^2/A)Z^2/K^2}.
$$
Then $X_\sigma=K Y(\xi)$ with $Y^2=s^2+A\xi^2$ and $Y(0)=\sigma$.
The inverse is $Z=\xi\psi(\xi/K)$ for a power series $\psi$
with constant term one. In either direction the change of
variable preserves the truncation and sends terms of negative
$K$-degree to terms of negative $K$-degree. Thus it preserves the
rank after projecting to the nonnegative powers of $K$.
The coefficient of $K^i$ now lies in
$$
  \langle 1,\xi,\ldots,\xi^{N-i},
      Y,\xi Y,\ldots,\xi^{N-i-1}Y\rangle\pmod{\xi^J}.
$$
Indeed in $K^{i'} Z^j X^e$ the coefficient has $\xi$-power
$j+i'+e-i$ times $Y^e$ if it occurs. This proves the first
sum in (2).

Return to $Z$ for the kernel of the projection. Write
$d=s^2+A Z^2$, $K'=K+BZ^3/(2d)$ and choose the root $\sqrt d$
with constant term $\sigma$. Put
$$
 U=K'+X_\sigma/\sqrt d,\qquad V=K'-X_\sigma/\sqrt d .
$$
Here
$$
                  UV=Z^4\left(C^2/d+B^2 Z^2/(4d^2)\right).
$$
Consequently every input has an expansion over power series
in $Z$ in the list $1,U,\ldots,U^N,V,\ldots,V^N$. As a Laurent
series at $K=\infty$, $U$ starts with $2K$ and $V$ has strictly
negative powers, as is also seen by expanding the square root in
$1/K$. These expansions agree coefficientwise in $Z$ with the
given branch by uniqueness. The nonnegative coefficients of
$1,U,\ldots,U^N$ form an invertible triangular matrix modulo $Z^J$.
On the kernel only $V^i$ can therefore remain. Since $V$ is
divisible by $Z^4$ in the Laurent polynomial series ring, its
$i$-th power contributes at most $(J-4i)_+$ dimensions. This
proves (2).

## Adding the approximation

Transfer the targets to a totally imaginary Galois field
containing their conjugates and $s$. This has bounded degree and
log root discriminant $O(b)$ by the
[bounded constructions](a2-ray24-ramified.md#bounded-constructions).
At every place over $p=2,5$ choose an appropriate conjugate
$f_v$ of the given target. It satisfies (1) since $k,T$ are
rational. We may suppose $n$ exceeds a sufficiently large constant
times $b$, so $f_v(0)$ is nonzero and a local unit. Indeed the
positive powers of $T$ have positive valuation after multiplication
by any of the bounded-height coefficients, and $k$ is a unit.

Fix $N$ large, independently of $b,n$. Use the $\ell D_N$ test
functions
$$
             t^h P(K,Z,X),\qquad 0\le h<\ell,\quad
             Z=10^j t^\ell,\quad P\text{ a basis member of }W_N .
$$
Their evaluations at $t=T$, $K=k$ are integral with archimedean
log size at most $(\ell N+\ell-1)\log T+O_N(1)$. Here and below
the fixed constants may also depend on $\ell$ and the initial
bounds. Locally substitute
$$
       K=f_v(t)+w,\qquad X=X_\sigma(K,10^j t^\ell)
$$
with sign chosen at $v$. Give $t,w$ orders $1,\ell\gamma$
respectively. The coefficient rows at $t^i w^h$ with
$i+\ell\gamma h<q$ approximate the evaluated row to valuation
$q n\log p-O_N(b)$ for any fixed positive integer $q$.

For precision, one can use finite truncations throughout. At
$K=k$ the square root truncated to a sufficient $Z$-order
satisfies the equation to that precision. One factor in the
difference of squares is a unit up to a bounded loss since
$2\sigma k$ has bounded valuation. The sign is thus consistent
at all the required orders. Negative powers of $k$ are expanded
by finite geometric division about $f_v(0)$. Its valuation is zero
and $k-f_v(0)$ has valuation at least $n\log p-O_N(b)$. The
remainder after sufficiently many terms meets the prescribed
precision, and (1) handles terms of high $w$-order.

We describe the ranks with moving coefficients included. Use
the [linear quotients and restart argument](a2-ray24-spectra-shape-power.md#moving-taylor-coefficients)
for all coefficients of the $f_v$ and the inverses of their
constant terms. Treat the inverses as separate variables. Use
only orders through $q_{\max}=\lfloor a\ell N\rfloor$ where
$a=793/500$. The row entries after formal substitution have
some bounded total degree $\delta\ge1$ in these variables.
In the geometric division use the formal inverse in the finite
sum, with the constant term of $f_v$ removed from the increment.
This specializes to the required coefficients without imposing
any multiplication rule on the quotient.

Take a monomial basis through degree $i$ of size $h_i$ in the
quotient, chosen with $h_{i+\delta}\le(1+1/N)h_i$. Such an
$i$ exists by the same growth argument, using steps $\delta$
and a fixed number $M$ of variables. For instance choose $J_0$
with $(1+1/N)^{J_0}>\binom{M+\delta J_0}{M}$ and work through
degree $\delta J_0$. Multiply the test functions by these
monomials. Use the nested row spaces $J_{v,q}$ obtained by reducing
the coefficients **after** multiplication and taking all rows
of order $<q$ for each output monomial. They satisfy the
approximation condition (3) of the fixed-list lemma.

For any integer $0\le J\le q/\ell$ we have
$$
 \dim J_{v,q}\le
       h_i\ell R_N(J)
   + h_{i+\delta}\#\{(l,h)\in\mathbb Z_{\ge0}^2:
                          l\ge\ell J,\ l+\ell\gamma h<q\}.     \tag{3}
$$
Indeed split the branch at $Z^J$ **before** substituting for $K$.
The first part takes values in the fixed row space from (2) in
each of the $\ell$ copies. Every substitution in its Laurent
monomials, and every reduction in the coefficient variables,
retains this row span in each input block. This gives the first
term. The remaining part is divisible by $t^{\ell J}$ and yields
at most the second term. Thus the splitting index can be chosen
separately for each $q$ without changing the nested spaces.

Put $x=q/(\ell N)$ and $y=J/N$. Divide (3) by the dimension
$h_i\ell D_N$. By summing the lattice triangle in (3), the ratio
is at most
$$
              y-y^2/8+(x-y)^2/(2\gamma)+O(1/N)
$$
for $0\le y\le\min(x,1)$. Choose $J$ by rounding down from
$N(x-\gamma)_+/(1-\gamma/4)$, which is at most $N$ since
$x\le a$. The upper bound becomes
$$
       R(x)+O(1/N),\qquad
       R(x)=\frac{x^2-(x-\gamma)_+^2/(1-\gamma/4)}{2\gamma}.
$$
Consequently the mean order divided by $\ell N$, at each place
separately, is bounded below by
$$
 \begin{aligned}
 \int_0^a (1-R(x))\,dx-O(1/N)
   &= a-\frac{a^3-(a-\gamma)^3/(1-\gamma/4)}{6\gamma}
                      -O(1/N)\\
   &=\frac{2185682257}{2185500000}-O(1/N)>1+\frac1{20000}
 \end{aligned}                                                 \tag{4}
$$
for all sufficiently large fixed $N$. The error is effective
by the displayed finite sums, or one may increase $N$ until
(3) certified with (2) gives mean order above $\ell N+\ell$.
The unrestricted Taylor triangle alone gives the best limiting
lower bound $(2/3)\sqrt{2\gamma}$.

The [fixed-list lemma](a2-ray24-spectra-shape-power.md#a-fixed-system-of-local-subspaces)
now gives $L=O(b)$ or a nonzero fixed column vanishing on the
enlarged evaluation row. As in the moving-coefficient lemma,
if all its coefficients vanish on specialization, add a new
linear relation and restart. The finite tree argument is
unchanged. Otherwise normalize a surviving coefficient, average
over conjugates and clear denominators. This produces an
integral relation of log norm $O(b)$ in the test functions.

It is nonzero on the surface after putting $Z=10^jt^\ell$.
The exponents of $t$ distinguish the different residues $h$,
and $1,X$ are independent over $\overline{\mathbb Q}(K,t)$
since $F(K,10^jt^\ell)$ has simple roots in $K$. Multiply the
relation over $t\mapsto\zeta t$, $\zeta^\ell=1$, and reduce
by $X^2=F$. The nonzero result is a relation in $K,Z,X$ after
clearing bounded denominators, still of bounded degree and log
norm $O(b)$. The [power estimate](a2-ray24-spectra-shape-power.md)
gives $L=O(b)$ as claimed.

## A congruence test with multiplicities

At each of $2,5$ let $P_p(K,Z)$ be a polynomial of fixed bounded
degrees with algebraic coefficients of bounded degree and log
affine height at most $b$, with $P_p(K,0)\ne0$. Let $m_p$ be the
maximum multiplicity of a nonzero root of $P_p(K,0)$, taken to
be one if there are no such roots. Then
$$
 \left.
 \begin{aligned}
 \nu_2(P_2(k,z))&\ge\gamma m_2 E\log2-O(b)\\
 \nu_5(P_5(k,z))&\ge\gamma m_5 E\log5-O(b)
 \end{aligned}
 \right\}\quad\Longrightarrow\quad L=O(b).                    \tag{5}
$$
One can even drop the degree bound in $Z$ if the individual
coefficient degrees and heights are bounded as above. Indeed
truncate at any fixed $Z$-order greater than $\gamma m_p$.
The ultrametric inequality controls all omitted terms uniformly,
and only boundedly many coefficients remain.

To prove (5), work separately at either prime, omitting the
subscript. Assume $L$ is sufficiently large relative to $b$.
Choose a bounded nonzero integer $c$ with $P(c,0)\ne0$.
The constant term dominates in $P(c,z)$ and its valuation is
$O(b)$. Subtraction from $P(k,z)$ gives $\nu_p(k-c)=O(b)$.
For $d=\deg_K P$ set
$$
                 H(Y,Z)=Y^d P(c+1/Y,Z).
$$
The leading coefficient $P(c,Z)$ is invertible as a formal
series at zero. Factor $H/P(c,Z)$ into truncated monic linear
factors after $Z=10^j t^\ell$, as in the
[branch construction](a2-ray24-ramified.md#removing-ramification-before-taking-jets).
For repeated factors take the expansions of the distinct roots
and repeat them. Take a common $\ell$ divisible by both factorials
of the $K$-degrees and truncate strictly beyond $\gamma\ell m$
in $t$. The coefficient equations after clearing $P(c,Z)$ give
a choice of polynomial branches of bounded degree and log height
$O(b)$ by bounded elimination. Constant $K$-degree zero is already
impossible by the constant term bound.

At $Y_0=1/(k-c)$, the product of the linear factors at $T$
therefore has valuation at least $\gamma m E\log p-O(b)$.
One factor must have valuation greater than any prescribed fixed
multiple of $b$ when $L/b$ is sufficiently large. Its constant
root $y_*$ is nonzero since $\nu_p(Y_0)=O(b)$. Also $c+1/y_*\ne0$
since $k$ is a unit. All factors with other constant roots have
valuation $O(b)$ by separation of distinct bounded-height algebraic
numbers. There are at most $m$ factors with this constant root,
by the invertible change of coordinate. Thus some branch $g(t)$
satisfies
$$
                 \nu_p(Y_0-g(T))\ge\gamma E\log p-O(b).
$$
Expanding $c+1/g(t)$ to any fixed order greater than $\gamma\ell$
gives (1). This proves (5).

For a test involving $X$, take a polynomial of bounded degrees
with the same coefficient bounds and nonzero normal form. On the
chosen branch divide by the initial power $Z^u$ in its Laurent
expansion in $K$. The order $u$ is bounded since multiplying by
the opposite branch gives a nonzero polynomial of bounded degree.
Clear negative powers of $K$ in a truncation by multiplying by
a power of $K$, a unit at the candidate. If the initial Laurent
coefficient has maximum nonzero-root multiplicity $m$ as above,
it suffices to test the original expression to order
$u+\gamma m$ in units of $E\log p$, up to $O(b)$. For example
$$
  X-\sigma K-\frac{A K}{2\sigma}Z^2-\frac B{2\sigma}Z^3
       =-\left(\frac{C^2}{2\sigma K}
                        +\frac{A^2 K}{8\sigma^3}\right)Z^4+O(Z^5).
$$
The initial coefficient has simple nonzero roots. The compulsory
four orders give no approximation to $k$ by themselves. This
illustrates why the theorem does not exclude a general point.

## Consequences with no bound on a second degree

First, let $P,Q\in\mathbb Z[K,Z]$ have $K$-degree at most $d$,
not both zero, with every coefficient of absolute value at most
$H$. Make no assumption on their degrees in $Z$. Then
$$
       P(k,z)+XQ(k,z)=0\quad\Longrightarrow\quad
                          L\ll_d 1+\log H .                   \tag{6}
$$
Cancel the common initial power of $Z$. At either sign the
coefficient at $Z^0$ after substitution is
$P(K,0)+\sigma K Q(K,0)$. It is nonzero since $\sigma$ is
nonreal, and its degree is at most $d+1$. Use only the terms of
$Z$-order below an integer $r>\gamma(d+1)$. All coefficients
after truncation and clearing Laurent powers have bounded degree
and log height $O_d(1+\log H)$. The discarded terms at the
candidate have valuation at least $r E\log p-O_d(1)$ by
integrality and the branch estimate. This proves (6) by (5).
In fact the very same bound holds if the equality, after
cancelling the initial power, is replaced by divisibility to
order $\gamma(d+1)$ at both decimal primes.

There is also a version in the marked coordinates $x=X/k$,
$y=z/k$. Let
$$
 G(T,Y)=\sum_{j\ge0}G_j(T)Y^j\in\mathbb Z[T,Y],\qquad
 a=\deg_T G\ge1,\quad G_0\ne0,\qquad H=\|G\|_\infty .
$$
For each nonzero $G_j$ put
$G_j=(T^2+31)^{r_j}D_j(T)$ taking out the full power, and set
$$
              u=\min_j(j+2r_j),\qquad
              m=\max(1,\lfloor u/2\rfloor).
$$
In particular $u\le a$. At a solution, the two conditions
$$
       \nu_p(G(x,y))\ge (u+\gamma m) E\log p-O_a(1+\log H)
                    \qquad(p=2,5)                             \tag{7}
$$
imply $L\ll_a 1+\log H$, with the implied constants in the
hypothesis fixed. To see this, use $x^2+31=z^2(A+By-C^2y^2)$.
The coefficient at $Z^u$ on the branch $\sigma$ is
$$
                \sum_{j+2r_j=u} A^{r_j} D_j(\sigma) K^{-j}.
$$
Each displayed coefficient is nonzero by rationality and the
irreducibility of $T^2+31$. The powers are distinct and all
have the same parity. After extracting a monomial the result
is a polynomial in $K^{-2}$ of degree at most $\lfloor u/2\rfloor$.
Hence every nonzero root has multiplicity at most $m$. Truncate
as before at a bounded order greater than $u+\gamma m$ and use
(5). This proves (7). It includes a second proof of the
[conditional power estimate for unrestricted lists](a2-ray24-spectra-shape-compression.md)
by removing any initial power of $Y$ from an exact relation.
The compression theorem also gives an unconditional factor of the
prescribed shape and a numerical result for $a\le3$ on a different
spectral input.

The [checks](../checks/ray24/spectra_agent_shape_contact.py)
cover the initial rank, the two changes of variables, the
multiplicity tests and the rational margin in (4). For $\ell=1$
they also sum the finite rank bounds at $N=100000$, giving a
lower bound above $N+7$ for the mean order. This is a dimension
calculation. It does not compute the constants of the fixed-list
lemma or give a search limit for the ray.
