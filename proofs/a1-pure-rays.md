# A1. An unconditional argument on arithmetic rays

<a id="result"></a>

## 1. The statement

Consider the [pure equal-prefix family](a1-balanced-windows.md#pure)
with $e\ge1$. Let $e,g,k,\delta,L$ be fixed integral affine
functions of an integer $a$ tending to infinity, with $e$
of positive slope. Suppose $j$ is given by a fixed rational
polynomial in $s=10^a$. This includes each fixed $j$.
One can also prescribe $h=(10^{e+1}+1)/j$ by a fixed polynomial
instead of $j$. Indeed a rational function of $s$ taking integral
values for infinitely many $a$ must be a polynomial, by division
and the bounded denominator of the polynomial part.

Write
$$
 \ell=\lim L/e,\quad \gamma=\lim g/e,\quad
 \kappa=\lim k/e,\quad \mu=\lim\delta/e,\quad
 \iota=\min(\ell+\mu-\gamma,\ell,2\mu).
$$
Under the strict inequality
$$
 \boxed{\mu+2\gamma+\kappa>\iota} \tag{1}
$$
the following conclusions hold **without (V)**. After discarding
finitely many exceptions any lifts on this ray have
$$
 \begin{gathered}
 2\gamma\ge\ell,\qquad \kappa>0,\qquad \ell<2,\\
 \xi=(e+1+g+k)/(1+\gamma+\kappa),\qquad
 g+\min(0,e+1-\xi)<\gamma\xi,\quad
 \ell\xi<L+(2-\ell)\min(0,e+1-\xi),\\
 L-\ell(e+1)\notin\{0,1,2\}
    \quad\Longrightarrow\quad j\equiv3\bmod4,\quad e\ \text{even}.
 \end{gathered} \tag{2}
$$
In particular the ray gives only finitely many lifts if any
of these conditions fails throughout.

* For $\delta\le g$, (1) is automatic since $2g>L$ and
  $\iota\le 2\mu$. Here one needs $2\gamma>\ell$ by the
  [comparison including the constant term](a1-pure-norm.md#comparison).
  In particular **bounded positive $2g-L$ gives finiteness**
  on each such ray.
* For $\delta>g$ one has $L=2\delta$, so (1) reads
  $2\gamma+\kappa>\mu$. This gives finiteness if $\gamma<\mu$.
  For the fixed difference $\delta=g+1$, only
  $L-\ell(e+1)\in\{0,1\}$ can remain by (2) and
  [the local condition](a1.md#a1-k05). Indeed $\ell=2\gamma$ here and if
  $R=L-\ell(e+1)=2$ in the notation of the
  [balanced-point test](a1-pure-norm.md#comparison), the
  constant coefficient $1-j_0/50$ of the determinant would
  then be negative since $j_0\ge(1-o(1))10^R$ by the leading
  term at the original argument. The [first displacement and
  short divisor test](a1-pure-next.md#result) together with the
  [binomial argument](a1-pure-binomial.md#finish) excludes
  $\ell=1$ and $R=1$ in this regime.

In all applications one can take finitely many rays and finitely
many divisor polynomials. The proof allows all three numerators
to vary, with no primitivity assumption on their triple. See also the
[extension with several free parameters](a1-pure-directions.md#result).
We first
obtain algebraicity of the **projective** point, using a linear
approximation on the conic at infinity. The conclusion is
ineffective.

<a id="equation"></a>

## 2. A primitive equation and an approximation

Suppose there are infinitely many lifts. All comparisons of
affine exponents stabilize, so we can fix the regime. We use
[the elementary pure conic equations](a1-pure-torus.md#statement)
and their notation, with $z=a_3$. Thus
$$
 \begin{gathered}
 E=10^e,\quad M=10^\delta,\quad G=10^g,\quad Z=10^k,
 \quad jh=10E+1,\quad B=10EGZ,\\
 n=L+\delta-g,\qquad i=\min(n,L,2\delta),\\
 P=10^{n-i},\qquad R=h10^{L-i},\qquad T=10^{2\delta-i},
 \qquad F=RM^2+T,\\
 x=a_1,\qquad y=a_2,\qquad U=(H-z)/M^2\in\mathbb Z,\\
 P(Bx+y)=Rz+FU,\qquad j^2(x^2+y^2)=2zU+M^2U^2 .
 \end{gathered} \tag{3}
$$
All parameters in the first three lines are polynomials in $s$.
In particular $j,h$ both have nonzero constant term.
Use **degrees divided by the slope of $e$** in Sections 2 and 4.
For an evaluated quantity $v$ we call $b$ a size exponent if
$|v|\ll 10^{be}$. Parameter degrees give such exponents.
The degrees and actual sizes used below are
$$
 \begin{array}{c|cccccc}
    & j & R & F & P & B & M\\ \hline
 \deg &\ell-1&2-\iota&2-\iota+2\mu&\ell+\mu-\gamma-\iota
       &1+\gamma+\kappa&\mu
 \end{array}
$$
and $x\asymp10^{Xe}$, $y\asymp10^{Ye}$, $z\asymp10^{Z' e}$,
where
$$
 X=1+\gamma,\qquad Y=1+\gamma+\kappa,\qquad
 Z'=\ell+\mu-\gamma .
$$
These follow from the digit intervals and the
[bounds on $r_1$](a1-balanced-windows.md#pure). In particular
$1\le\ell\le2$.

Eliminating $y$ in (3) gives the ternary quadratic
$$
 q=P^2 j^2 x^2+j^2(Rz+FU-PBx)^2-P^2(2zU+M^2 U^2)=0 . \tag{4}
$$
Its coefficients have no common polynomial factor. At $s=0$
either $P$ is nonzero, giving a nonzero $x^2$ coefficient
since $B(0)=0$, or $R$ is nonzero, giving a nonzero $z^2$
coefficient. Away from zero the $z^2$ coefficient could only
vanish at $jR=0$, where the $zU$ coefficient is $-2P^2\ne0$.
The conic is nonsingular over $\mathbb Q(s)$ by
[the determinant in (3)](a1-pure-torus.md#statement)
and its positivity on the sequence. The change between
$(x,y,U)$ and $(x,z,U)$ is invertible over this field.

### A linear approximation with a quadratic error

We claim there are fixed Laurent polynomials $A_0,D_0$
with real algebraic coefficients such that
$$
 V=U-A_0x-D_0z,\qquad
 |V|\ll 10^{W e},\qquad W=\ell-1-\mu-4\gamma-\kappa . \tag{5}
$$
To see this express $H=M^2U+z$ by (3). Then
$$
 (\alpha x+\beta y+\sigma z)^2=x^2+y^2+z^2/(Mj)^2,
 \qquad
 \alpha=\frac{PM B}{Fj},\quad
 \beta=\frac{PM}{Fj},\quad \sigma=\frac{T}{FMj}.
$$
We have $\alpha/Z\to1$, $\beta\ll10^{-(1+\gamma)e}$
and $\sigma\ll10^{-(1+\mu+\ell)e}$. In fact
$\alpha/Z=(10E)/(10E+1)\cdot RM^2/F$.
At $z=0$ use the positive root for $y$ and its first
derivative with respect to $z$,
$$
 f=\frac{\alpha\beta+\sqrt{\alpha^2+\beta^2-1}}{1-\beta^2},
 \qquad
 d_0=\sigma\frac{\beta+\alpha/\sqrt{\alpha^2+\beta^2-1}}
                 {1-\beta^2}.
$$
The square root is comparable to $Z$ also when $k$ is
constant, since then $Z\ge10$. We have
$$
 y=fx+d_0z+O\left(\frac{z^2}{(Mj)^2 y}\right).
$$
Indeed substitution of $fx+d_0 z$ cancels the constant
and linear terms in $z$, leaving $O(z^2/(Mj)^2)$ since
$d_0=O(\sigma)$. The difference quotient in $y$, up to
sign, is
$$
 (1-\beta^2)(y+fx+d_0z)-2\beta(\alpha x+\sigma z)
 \gg y
$$
by the displayed sizes, positivity and $fx\asymp y$.

Consequently we can use the linear coefficients
$$
 \frac{P(B+f)}F,\qquad \frac{P d_0-R}F \tag{6}
$$
for $U$, with error $O(Pz^2/(F(Mj)^2 y))$. Its exponent is
precisely $W$. Both functions (6) have convergent Laurent
expansions at infinity with algebraic coefficients and
integral powers. For the square root factor out $Z$ first
and expand at a positive nonzero constant. Truncate far
enough for both errors, after multiplication by $x,z$, to
be bounded by $10^{W e}$. This gives (5).

In (4) after substituting $U=V+A_0 x+D_0z$ the coefficient
of $z^2$ has degree
$$
 H_0=2\deg P-2\mu . \tag{7}
$$
For the exact second coefficient $D=(P d_0-R)/F$ in (6)
it equals $P^2(j^2 d_0^2-2D-M^2 D^2)$. As $D\sim-1/M^2$
and $Mj d_0=o(1)$, this is asymptotic to $P^2/M^2$.
Take the truncation in (5) sufficiently far to retain this
leading term.

<a id="module"></a>

## 3. Comparing two bases of the homogeneous quotient

Here use ordinary degrees in $s$. We give the details since
the approximation in (5) may use negative powers of $s$.

Fix an integer $b\ge2$ and consider the module over
$\mathbb Q[s]$ of homogeneous polynomials of degree $b$
in $x,z,U$ modulo (4). It is free of rank $2b+1$.
Indeed the kernel is the product of $q$ with the homogeneous
part of degree $b-2$. Primitivity shows the quotient has no
torsion by Gauss's lemma, and $\mathbb Q[s]$ is a principal
ideal domain. Take a module basis $e_j$ with polynomial
representatives. We will use the following two bases after
extending to the rational function field.

* At 2 and 5 take all ordinary monomials of degree $b$
  except those divisible by $x^2$ or, if the $x^2$
  coefficient in $q$ vanishes at zero, except those divisible
  by $z^2$ instead. Denote the matrix of the selected columns
  in the basis $e_j$ by $D_p$.
* At infinity take the monomials of degree $b$ in $x,z,V$
  not divisible by $z^2$, using (5). Write $`D_\infty`$ for
  their matrix with Laurent polynomial entries.

These matrices satisfy
$$
 \det D_p(0)\ne0,\qquad
 \deg_s\det D_\infty=\binom b2 \deg_s(q'_{z^2}), \tag{8}
$$
where $`q'_{z^2}`$ denotes the coefficient in (7) in the
new coordinates. To verify this adjoin to the chosen columns
the products of $q$ with all monomials of degree $b-2$
in the same coordinates before passing to the quotient.
The determinant in the full monomial space is, up to sign,
the omitted square coefficient to the power $\binom b2$,
by triangularity in the exponent of that variable.
The unipotent shear in (5) has determinant one on both
homogeneous spaces. Finally the lifts of $e_j$ together with
$q$ times the original degree $b-2$ basis form a basis over
$\mathbb Q[s]$, so using it costs only a nonzero constant
in the determinant. This proves (8).

We record explicitly how to charge these determinants in
a Subspace Theorem application. For large fixed $N$ take the
coordinate vector
$$
 s^i e_j(x,z,U),\qquad 0\le i\le N .
$$
Its entries have bounded denominator and logarithmic height
$`O_{N,b}(\log s)`$ by (3). At the finite places take the
shifts by $s^i$ of the $D_p$ columns for $i\le N-c_0$,
with fixed $c_0$ at least the maximum degree of the entries,
and the original coordinates at larger $i$. This gives a
basis by triangularity from the constant coefficient upwards.
Each shifted column has valuation at least $i v_p(s)-O(1)$
since the ordinary monomials are integral.

At infinity let $\omega_j$ be upper exponents in powers of
$s$ for the numerical values of the $`D_\infty`$ columns.
The product of a basis of fixed linear forms at infinity
can be bounded by
$$
 O_{N,b}(1)\,
 s^{(2b+1)\sum_{i=0}^N i+
 (N+1)(\sum_j\omega_j-\deg_s\det D_\infty)+O_b(1)} . \tag{9}
$$
Here the error in the exponent is independent of $N$.
To prove it, let $d_j$ be the largest exponent of $s$
in a column, and take its leading coefficient vector.
While these leading vectors are dependent, choose a relation
and among its participating columns choose $j$ maximizing
$\omega_j-d_j$. Subtract a linear combination of the other
participating columns multiplied by $s^{d_j-d_i}$, canceling
the leading vector of column $j$. Its value is still
$O(s^{\omega_j})$ by the maximizing choice, and its degree
strictly decreases. Its replacement is nonzero since the
determinant is unchanged. The sum of the degrees is bounded
below by the degree of that determinant, so this stops with
independent leading vectors and $`\sum_j d_j=\deg_s\det D_\infty`$.

For each $i$ from a sufficiently large fixed index through
$N$, take the columns so obtained multiplied by $s^{i-d_j}$.
They involve only the original coordinates of indices $0$
through $i$, with independent leading blocks at $i$. Use the
original coordinates in the fixed initial range. This gives a
basis by triangularity from the highest degree downwards and
proves (9). The Laurent polynomials encode fixed linear forms
on the vector of shifts. In particular the coefficients in
the theorem are fixed algebraic numbers.

<a id="conclusion"></a>

## 4. The net saving and the rational point

Return to exponents normalized by $e$, dividing ordinary
degrees by the slope of $e$ as in Section 2. Give $x,z,V$
weights $X,Z',W$. The sum of weights of all degree $b$
monomials is $(X+Z'+W)\binom{b+2}{3}$. Removing the multiples
of $z^2$ subtracts
$$
 (X+Z'+W)\binom b3+2Z'\binom b2 .
$$
Thus by (7)–(9) the exponent per shift in the product over
infinity, 2 and 5, after the powers of $s$ cancel, is at most
$$
 (X+Z'+W)b^2-(2Z'+H_0)\binom b2
$$
up to an error tending to zero as $N$ increases. The sign for
large $b$ is negative since
$$
 2Z'+H_0-2(X+Z'+W)
    =2(\mu+2\gamma+\kappa-\iota)>0 .
$$
Choose $b$ and then $N$ large and fixed. The product is
exponentially small in $e$. The ordinary
[Subspace Theorem with finite places](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)
now supplies a further homogeneous relation on an infinite
subsequence, by the same bounded-denominator argument as in
[the monomial proof](a1-slope-directions.md#bases). The vector
is nonzero since $x\ne0$ and its $b$-th power belongs to the
module. The relation is nonzero modulo (4) by freeness over
$\mathbb Q[s]$.

The irreducible projective conic now intersects this further
relation in a zero-dimensional scheme over $\mathbb Q(s)$.
In particular each of $z/x,U/x$ satisfies a fixed polynomial
equation, after a subsequence and discarding finitely many
specializations. For either ratio $v$, clear denominators
and let $A(s)$ be its leading coefficient in an integral
polynomial equation. The rational number $A(s)v$ is integral
on the sequence by the corresponding monic equation. It has
logarithmic height $O(\log s)$.

Apply the [one-variable expansion and Subspace Theorem
argument](a1-slope-directions.md#expansion) to these two
integer values. It gives rational functions for the two ratios
in a divided power of $s$, after restricting the original
exponent to a residue class. This use of a leading coefficient
avoids assuming bounded denominators for the ratios themselves.
The conic and word are now identities with a rational projective
point.

Use [the sign obstruction](a1-pure-torus.md#rank) directly
on these identities. If $2\gamma<\ell$ then (3) in
[the norm argument](a1-pure-norm.md#norm) is negative near
zero, since $j(0)>0$. If $\kappa=0$ then $\gamma>0$ and
the limit of $y/x$ at infinity would have rational square
$10^{2k}-1$, impossible modulo 4. Finally the
[real and dyadic comparison](a1-pure-norm.md#comparison)
applies verbatim to this one-variable identity. It proves
the remaining conditions in (2). All uses of the other
notes after the Subspace Theorem step concern the polynomial
identities alone.
