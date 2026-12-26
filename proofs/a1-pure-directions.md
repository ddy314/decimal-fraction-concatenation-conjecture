# A1. Several length parameters in the homogeneous argument

<a id="result"></a>

## 1. Limiting directions in a plane

Use the [pure equal-prefix family](a1-balanced-windows.md#pure).
Let $e+1=a_0+d a$ with $d>0$ and let $j$ or $h=(10^{e+1}+1)/j$
be a fixed rational polynomial in $S=10^a$. This includes **any
fixed bound on the smaller of the divisor and its cofactor**,
by taking finitely many choices. No hypothesis on
$\gcd(j,H-a_3)$ is needed.

Allow $a,g,k$ to vary in any fixed rational affine subspace
of dimension $r=2$ or $3$ in these three coordinates.
Write
$$
 \ell=\lim L/e,\quad \gamma=\lim g/e,\quad
 \kappa=\lim k/e,\quad \mu=\lim\delta/e,\quad
 \iota=\min(\ell+\mu-\gamma,\ell,2\mu).
$$
Take limits along lifts with $e\to\infty$, passing to one
of the three [depth cases](a1.md#a1-k06). The number $\ell$
is fixed by the divisor polynomial. Fix $\eta>0$ and require
$$
 \boxed{\mu+2\gamma+\kappa-\iota\ge\eta.} \tag{1}
$$
Require also $\kappa\ge\eta$, or take $k$ **fixed** in
the given affine subspace.

Then **without (V)** the possible pairs $(\gamma,\kappa)$
lie in a finite union of rational lines for $r=3$, and form
a finite set of rational points for $r=2$. The sets are
ineffective. For $r=2$, at each such direction the lifts with
bounded displacement from it lie on finitely many arithmetic
rays, to which [the one-dimensional test](a1-pure-rays.md#result)
applies. In particular the bounded-displacement part is finite
if $2\gamma<\ell$, if $k$ is fixed, or if $\delta\le g$ and
$2\gamma=\ell$.

Here are two applications.

* When $\delta\le g$, (1) is automatic for sufficiently small
  $\eta$ since $\mu\le\gamma$, $\iota\le2\mu$ and $2\gamma\ge\ell\ge1$.
  One can fix **either** $k$ or the positive difference $2g-L$
  (in the latter case take $\kappa\ge\eta$). Only finitely many
  rational limits of the other free length ratio remain. At
  each such limit the displacement must be unbounded in absolute
  value along any infinite sequence converging to that limit.
* When $\delta>g$, (1) reads $2\gamma+\kappa\ge\ell/2+\eta$.
  For fixed $g$ this gives the same conclusion for $k/e$
  above $1/2+\eta$ for bounded $j$, or above $1+\eta$
  for bounded $h$.

These statements still allow unbounded sublinear errors.
The idea is to work in a box of powers of **all** parameters.
An explicit determinant accounts for the change of coordinates
at the real place. This avoids a freeness assumption on a
multivariate polynomial module.

<a id="parameters"></a>

## 2. The Laurent parameter ring

We can assume both $j,h$ are polynomials, by polynomial
division as in [the one-variable proof](a1-pure-rays.md#result).
The digit length of a positive polynomial at $10^a$ is
eventually its degree times $a$ plus a constant, including
when the leading coefficient is a power of 10. Thus $L$ is
affine and $\ell=1+\deg_S(j)/d$. Fix the formula for $\delta$
and which term realizes $i=\min(n,L,2\delta)$.
After a finite partition into residue classes, all powers in
[(3) of the ray proof](a1-pure-rays.md#equation) are given by
Laurent monomials times rational constants, or Laurent polynomials,
in $r$ parameters
$$
 \mathbf t=(10^{v_1},\ldots,10^{v_r}) .
$$
Indeed choose a lattice basis of the integral points in the
direction space, translating by a fixed solution and taking a
sublattice to clear the possible factor two in $\delta$.
The integers $v_i$ may be negative. They are $O(e)$ by the
[balanced bounds](a1-balanced-windows.md#pure). The normalized
vector $\mathbf v/e$ converges when the ratios do, with
nonzero limit $\mathbf u$. The map from $\mathbf u$ to
$(1/d,\gamma,\kappa)$ is rational linear and injective.

Work in the Laurent polynomial ring over $\mathbb Q$.
The equation for $x=a_1,z=a_3,U=(H-z)/M^2$ is
$$
 q=P^2 j^2 x^2+j^2(Rz+FU-PBx)^2-P^2(2zU+M^2U^2)=0 . \tag{2}
$$
We retain exactly the notation of the ray proof, in particular
$F=RM^2+T$. The conic is nonsingular over the parameter field
by the positive determinant test at lifts. Primitivity follows
since any common nonunit irreducible factor would divide $jR$
by the $z^2$ term and hence divide $2P^2$ by the $zU$ term,
whereas $P$ is a unit.

Give $\mathbf t^\alpha$ weight $\alpha\cdot\mathbf u$.
Write $\deg$ and $\operatorname{ord}$ for largest and smallest
weight in a Laurent polynomial. For leading terms break ties
by lexicographic order. For the moment discard directions
in which two distinct parameter monomials in (2) or its
displayed factors have equal weights. Each such equality
defines a proper rational hyperplane through the origin.
This convention can also be used for any further **finite**
lists of polynomials. The resulting exceptional sets in
$(\gamma,\kappa)$ have exactly the claimed form, since
the slice at first coordinate $1/d$ does not pass through zero.

A monomial has size $10^{e(\alpha\cdot\mathbf u+o(1))}$
and valuation $e(\alpha\cdot\mathbf u+o(1))$ at both 2
and 5. The smallest parameter weight in $q$ is zero.
All constituent powers have nonnegative limiting weights.
If $i=n$ the $x^2$ coefficient has a term of weight zero.
Otherwise $i=L$ in the three cases, and the $z^2$
coefficient does, since both $j,h$ have nonzero constant terms.

The largest parameter weight in $q$ is attained at a
square $C^2$ with $C=x$ or $C=U$. In fact the maximum is
$$
 2\deg j+2\max(\deg(PB),\deg F).
$$
Here $\deg R\le\deg F$ and $PM/(Fj)\ll 10^{-e-g}$,
so the last two terms in (2) cannot increase the maximum
or cancel the leading $U^2$ term. Break ties first by
ordinary variable powers with the chosen $C$ first, then
by parameter exponents. Denote the coefficient of this
square by $q_C$.

### A uniform shear at infinity

Write
$$
 X=1+\gamma,\qquad Z'=\ell+\mu-\gamma,\qquad
 W=\ell-1-\mu-4\gamma-\kappa .
$$
Use $V=U-A_0 x-D_0 z$ as in
[(5)–(7) of the ray proof](a1-pure-rays.md#equation).
The two coefficients can be chosen from a fixed finite
list of Laurent polynomials over the real algebraic numbers
so that
$$
 |x|,|z|,|V|\ \le\ 10^{e(X+o(1))},\
 10^{e(Z'+o(1))},\ 10^{e(W+o(1))}
 \quad\text{respectively},\qquad
 \deg q'_{z^2}\ge 2\deg P-2\mu . \tag{3}
$$
Here $q'$ is (2) in the new coordinates.

Indeed the exact estimate for the tangent in that argument
uses only the digit sizes. For the truncations, after leading
monomials are removed the small quantities in the inversions
are bounded by fixed multiples of $S^{-1}$, $10^{-e}$,
$T/(RM^2)=1/(h10^L)$ and $10^{-e-g}$.
For the square root first divide by $Z$ as there. Its
argument after normalization tends to $1$ when
$k/e\ge\eta/2$, and to $1-10^{-2k}>0$ for fixed $k$.
In the first case $Z^{-2}\le10^{-\eta e}$.
Thus geometric and binomial series give any fixed exponential
accuracy with a fixed number of terms. All other factors
grow at most exponentially with a uniform exponent. We can
retain the asymptotic $`q'_{z^2}\sim P^2/M^2`$, which suffices
for the lower bound in (3). Only the exponents in the
monomials depend on the length data.

<a id="box"></a>

## 3. The change of basis in the interior of a box

Fix $b\ge2$. Take all degree $b$ monomials in $x,z,U$
times $\mathbf t^\alpha$ with $0\le\alpha_i\le N$,
modulo (2). All relations among these monomials are generated
freely by multiples of $q$ by ordinary degree $b-2$ monomials
and by parameter shifts keeping the support in the box.
Indeed a polynomial divisible by $q$ over the parameter
field is divisible in the Laurent ring by primitivity.
Both minimum and maximum exponents in **each** parameter
are additive under multiplication. Thus the allowed shifts
form a translated box with
$N^r+O(N^{r-1})$ lattice points.

At the two finite places delete the term of **least**
parameter weight in each such multiple. At infinity start
by deleting the term of **greatest** parameter weight,
with the tie convention of Section 2. Both choices give
bases over $\mathbb Q$ by triangularity, as the leading terms
of distinct multiples are distinct. At infinity every shift
of the ordinary degree $b$ monomials $e_j$ not divisible
by $C^2$ is present. They number $2b+1$ per shift.
Only $O_b(N^{r-1})$ additional rows are present near the
boundary.

Consider the product of absolute values at the three places
for these bases. We bound its logarithm divided by $e\log 10$
and by $N^r$, taking $e\to\infty$ with $b,N$ fixed.
For ordinary variables use zero weights at finite places
by integrality. At infinity assign size exponents
$X,Z'$ and any fixed sufficiently large upper exponent for
$U$. Denote the resulting weights of the $e_j$ by $\tau_j$.
The bound for the product is
$$
 \sum_j\tau_j-\binom b2\deg q_C+O_b(1/N)+o(1). \tag{4}
$$
Indeed parameter weights on the full list cancel by the
product formula. For each deleted multiple the shift also
cancels, leaving the difference $\deg q_C-0$. The variable
contributions at infinity are just those of the surviving
monomials, including a bounded cost for each boundary row.
One must cancel the shifts before estimating this error,
since the weights of individual shifts can be of order $N$.

### The determinant

Over the parameter field with algebraic coefficients consider
the $2b+1$ columns $f_j$ given by the monomials of degree $b$
in $x,z,V$ not divisible by $z^2$. Let $D$ be their matrix
in the $e_j$. Then
$$
 \det D=\pm(q'_{z^2}/q_C)^{\binom b2}. \tag{5}
$$
Indeed adjoin the products of $q$ with the degree $b-2$
monomials in the respective variables in the full spaces.
Both determinants are triangular in the exponent of the
omitted variable. The shear has determinant one on both
homogeneous spaces, as in [the module computation](a1-pure-rays.md#module).

If $\omega_j$ are the weights of $f_j$ from (3), we can
replace $\sum_j\tau_j$ in (4) by
$$
 \sum_j\omega_j-\deg\det D, \tag{6}
$$
where degrees are extended by subtraction to fractions.
Here is a polynomial elimination argument giving uniform
control even for irrational weights.

Clear the denominators in each column by a Laurent polynomial,
adding its degree to the cost of that column. The sum of
costs minus the degree of the determinant is unchanged.
At each stage work with the remaining rows and columns.
Let $d_j$ be the largest degree among the remaining entries
of column $j$ and $w_j$ its current cost. Choose $j$
minimizing $w_j-d_j$, and a row $l$ with
$`\deg D_{lj}=d_j`$, writing $D$ also for the current matrix.
Replace each remaining column $i\ne j$ by
$$
 D_{lj} f_i-D_{li} f_j .
$$
Its new cost is at most $w_i+d_j$ by the minimizing property.
Use that upper bound as cost. The determinant gains the
factor $`D_{lj}`$ per replacement, so the difference in (6)
is preserved. Set aside row $l$ and column $j$ and continue.
All later columns vanish in the rows already set aside.
At the end the matrix is triangular with diagonal entries
whose degrees sum to its determinant degree.

Let $\mathbf h_j$ denote the leading exponent of the resulting
diagonal entry in column $j$, using weight then lexicographic
order in the parameters. For each index $\alpha$ a sufficiently
large fixed distance from the faces, take the new column
multiplied by $\mathbf t^{\alpha-\mathbf h_j}$. Its support in
the $e_j$ lies in the box. Keep the old rows at the boundary.
To see that these columns give a basis, order first by the pivot rows,
then within one row by the parameter order. Modulo the
boundary rows each diagonal block is triangular with
nonzero diagonal since the leading exponent is now $\alpha$.
The new cost at that index, after removing the shift
$\alpha\cdot\mathbf u$, is $w_j-\mathbf h_j\cdot\mathbf u$.
Summing proves (6), up to $O_b(1/N)$ for the boundary.
All choices have a uniform bound on the width needed at
the faces. For fixed $b$ only finitely many pivots, leading
terms and polynomial operations occur. In particular the
linear forms on the rational vector of original coordinates
are fixed algebraic forms from a finite list.

### Applying the Subspace Theorem

Combine (4)–(6). The new upper bound is
$$
 (X+Z'+W)b^2-
 (2Z'+\deg q'_{z^2})\binom b2+O_b(1/N)+o(1).
$$
Here we used the sum of the weights of all monomials other
than the multiples of $z^2$ as in
[the one-variable argument](a1-pure-rays.md#conclusion).
By (3) the coefficient of $b^2$ in the main term is at most
$-(\mu+2\gamma+\kappa-\iota)\le-\eta$. Choose $b$ and then
$N$ large and fixed. The product is exponentially small
uniformly in the limiting direction satisfying (1).

The rational coordinates have height $`O_{b,N}(e)`$ and
denominators supported at 2 and 5. The vector is nonzero
since the full list includes $x^b$. Clearing powers of 2
and 5 does not change the product. Dividing out integral
content can only decrease it. The
[Subspace Theorem with finite places](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)
now gives a finite list of further homogeneous relations
nonzero modulo $q$, as in
[the two-parameter application](a1-slope-directions.md#bases).
Since $q$ is an irreducible projective conic, we get fixed
polynomial equations for $z/x,U/x$ over the parameter field.
Any exceptional locus from elimination is contained in the
zero set of a nonzero Laurent polynomial. Such a zero requires
a tie in limiting weight between distinct monomials, so we
can add those hyperplanes to the finite list.

<a id="directions"></a>

## 4. Returning to rational directions

Replace the equations by squarefree ones and clear denominators.
For each ratio $v$ let $A$ be the leading coefficient of
its equation with integral Laurent polynomial coefficients.
Use $Av$ as unknown, satisfying a monic equation.
The rational value of $Av$ has denominator supported at
2 and 5. To apply the expansion argument with bounded
denominators, multiply it further by a **fixed monomial**
in the parameters times a fixed constant. Indeed the valuations
of all the Laurent coefficients at both primes are at least
$-C e$ for a fixed $C$. By the monic equation those of
$Av$ are at least $-C e$ too. A sufficiently high power
of $10^{e+1}$ therefore gives an integer $y$ of height $O(e)$.

Add the ties for the leading coefficients and discriminants
of the equations for these integers to the hyperplane list.
Off that list, [the local expansion](a1-slope-directions.md#expansion)
works in all $r$ variables. More explicitly take $r$ independent
integral vectors spanning a cone containing $\mathbf u$ in
its interior, each sufficiently close in direction that all
the indicated leading terms stay unique. Such a cone is
obtained from a small rational simplex about the point on
the slice at $1/d$. Write $\mathbf t$ in inverse monomials
in $\xi_1,\ldots,\xi_r$ using these vectors as columns of
the exponent matrix. The $\xi_i$ are exponentially small
positive rational powers of 10 with logarithms of order $e$.
The leading coefficients and discriminants are monomials
times units at the origin. The punctured polydisc argument
therefore gives, after fixing a branch on a subsequence,
$$
 y=\sum_i c_i \mathbf t^{\alpha_i}+O(10^{-e})
$$
with fixed algebraic coefficients and rational exponents.
As there, the roots are bounded after monomial scaling,
and the factorial cover kills monodromy since loops about
the coordinate axes generate the fundamental group.

Here separation of **all** parameter monomials need not hold.
Pass to a subsequence on which every integral linear combination
of the $v_i$ is either constant or tends to infinity in
absolute value, by diagonal extraction. The constant
combinations form a saturated sublattice. Use an integral
basis extending a basis of that sublattice, fixing also
residues for the fractional powers in the expansions.
The parameters are now constants times Laurent monomials
in divided powers of the remaining parameters. The constants
in the original parameters can be taken positive rational
powers of 10 with **integral** exponents, by writing the
remaining free exponents as multiples of a common denominator
plus fixed residues.

Combine equal monomials in the expansions in these free
parameters. The remaining monomials have pairwise separated
sizes. The second Subspace Theorem step of
[the expansion argument](a1-slope-directions.md#expansion)
gives rational Laurent polynomials for both integers $y$
on a subsequence. In particular $z/x,U/x$ are rational
functions. The equation (2) is an identity by separation.
The rank of this free parameter space is positive since
$e\to\infty$.

In fact its rank is one. Apply
[the real sign argument](a1-pure-torus.md#rank) directly
to this rational identity. On the positive orthant $j$
is positive since it divides $1+10^{e+1}$ as a polynomial
and is positive at the original arguments. The determinant
requires $G(1+10E)\le\sqrt{1+B^2}$. Along every integral
direction keeping $B=10EGZ$ fixed, both $G$ and $GE$
are therefore bounded at both ends. Thus $E,G,Z$ have
proportional characters. Since they recover the free
exponents up to a finite index and constants, the rank
is one. This step uses no height conjecture.

### Uniformity over the remaining rays

It remains to check that these rank-one cases contribute
only finitely many directions. Write
$\mathbf t=\mathbf c w^{\mathbf m}$ on such a ray,
where $\mathbf c$ is a positive rational tuple, and orient
the parameter $w$ toward infinity. The two integers $y$
are Laurent polynomials in $w$. Their monic equations
come from the **same finite list** of equations of Section 3.
They have bounded degree in the unknown and a bounded
number of coefficient terms after the substitution,
uniformly in $\mathbf c,\mathbf m$. Multiply each unknown
by a sufficiently large power of $w$ to clear negative
exponents in the unknown and the monic equation. This
changes no term counts.
[Fuchs–Mantova–Zannier, Theorem 1.1](https://arxiv.org/pdf/1412.4548)
gives a uniform term bound for each resulting polynomial.
Thus both ratios are quotients of Laurent polynomials
of bounded term count.

As in [the DD uniformity argument](dd-slope-directions.md#fewnomials),
clear denominators in (2) with $x=1$ and group terms of
equal exponent. Each of finitely many grouping patterns
gives homogeneous integral linear constraints on $\mathbf m$
and the exponents of the terms of the two quotients.
The projection of the solution space onto $\mathbf m$
has dimension at most one. Otherwise keep the coefficients
of one instance and use an independent projected integral
solution to supply exponents of a second variable.
All coefficient sums still vanish, and the denominators
stay nonzero since setting the second variable to one
recovers the instance. This gives a rational point over
a rank-two torus, already excluded by the sign argument.
There are consequently only finitely many extra directions,
all rational. Together with the marked hyperplanes this
proves Section 1.
