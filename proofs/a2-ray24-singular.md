# The remaining projections at rank three

Use the notation of the [integer lift](a2-ray24-intersection.md),
the [finite-place comparison](a2-ray24-kummer.md) and the
[smooth projection](a2-ray24-double-cover.md). This part also assumes
Theorem 10.2 of the spectral height preprint.

**Claim.** If $d=3$ then $H'>z^{1/70000}$. Suppose the contrary and
set $T=H'$, $b=\log(10^5T)$, so $b/l<.000017$ with $l=\log z>4600000$.
Projection to $U$ alone has rank three by the rational root test.
We give details for the two cases left over by the smooth projection.

## A test using three directions

Use projective coordinates on a line over a number field. For a point
$P$ write $\rho_v(P,B)$ for the finite contact of the
[double-cover proof](a2-ray24-double-cover.md#a-four-sheeted-lift-with-three-rational-targets).
Let $B,B_1,B_2$ be distinct. Denote by $t$ the cross ratio sending
$B$ to $1$, $B_1$ to $0$, $B_2$ to infinity, evaluated at $P$.
Suppose the four points are distinct and for $j=1$ or $2$ we have
$$
 \begin{split}
 h(P)&\le .52l/j+10b,\qquad
 h(B)+h(B_1)+h(B_2)\le 60b,\\
 \sum_{v\mid10}n_v\rho_v(P,B)&\ge l/(2j)-60b.
 \end{split}                                                    \tag{1}
$$
If $x^6=t$ belongs to a Galois extension $E$ containing $\mu_6$ with
$$
                        \mathcal D_E\le 340b+1800,              \tag{2}
$$
these conditions give a contradiction.

Indeed the cross-ratio matrix has height at most $121b$ by the
determinant formula. Thus $h(x)\le(.52l/j+140b)/6$. The total
positive contact of $t$ with 1 over 10 is at least $l/(2j)-305b$.
Select a closest sixth root of unity as in the
[rank-two estimate](a2-ray24-kummer.md#1-a-numerical-consequence-of-the-spectral-inequality).
Use order 8, interval $[2/3,4/3)$ and only labels fixing $\mu_6$.
With weights $(\nu_v(x-\zeta_v)-8\log p)_+$ the total flag mass
is $W\ge l/(2j)-310b-25$. The product formula and (1) bound the mass
at every line, including marks, by $h(x)+\log2+3<W/2$.
Equation (10) there applies with the same choices and gives
$$
 .29 W <\left(\frac{1/4+\log(9/8)/2}{3/4}
              -\frac{2\log\sqrt2}{8\cdot3/4}\right)W
          \le h(x)+4\mathcal D_E+10.
$$
The bounds above contradict this for both values of $j$.

## When $z$ is a linear form in $U$

Take a fourth independent coordinate $w$ among the entries of $W$.
By the minors of the lift,
$$
 Dz=F(A),\qquad DW=M(A)+w C .
$$
Here $D>0$, the entries of the constant symmetric matrix $C\ne0$
and all quadratic coefficients are integers of size at most $T$.
The polar equation becomes
$$
 R(A)w=G(A),\qquad R(v)=D[vv^t,C],\qquad
 G(v)=4F(v)^2-D[vv^t,M(v)] .
$$
The nonzero quadratic $R$ cannot vanish at $A$. Cancel the primitive
polynomial gcd in $R,G$ and write the quotient $G/R=J/S$ in reduced
form, retaining rational contents by integral coefficients.
The denominator is a nonzero homogeneous form of degree at most two.
The coefficients of $S,J$ are bounded by $10^4T^2$ by the factor
bound (coefficient norm at most $2^4$ times the Mahler measure).
For $G=0$ use $J=0,S=1$.

If $S$ is constant, $J/S$ is quadratic or zero. Substitution gives
the rank-two graph with a common denominator and coefficients bounded
by $10^6 T^3<z^{1/4000}$. Here and below the graph argument uses
only the coefficient bound, so it applies even if the graph is
obtained by substitution. This contradicts the
[rank-two test](a2-ray24-kummer.md).

Otherwise $0\ne S(A)\mid\operatorname{Res}(S,J)$ by integrality of
$w$, the Sylvester identity and primitivity. The log absolute value
of the resultant is at most $14b$ by the determinant of size at most
six. Choose a root $B$ of $F$ contributing at least $(l-b)/2$ to
the total contact above 10. It cannot be a root of $S$, by the
bound on $S(A)$. If $F S$ has at least three distinct roots, choose
any other two and use (1) with $P=[A_1:A_2]$, $j=1$. The sum of the
root heights is at most $4b$.

For (2), outside primes dividing $6\cdot10D S(A)$, the leading scalar
of $F S$ or the discriminant of its primitive squarefree part, the
four points have distinct reductions. Thus $t$ is a unit and the
splitting field and the sixth roots are unramified. As usual remove
any factor at infinity before computing a univariate discriminant.
The log radical of these primes is at most $60b$ by the coefficient
bounds and the Sylvester determinant. The degree of a Galois field
including all conjugate radicals and $\mu_6$ is at most
$2\cdot24\cdot 6^{24}$, so the different bound gives (2).

If there are just two roots, $S$ is a power of one rational linear
form $r$, and $B$ is the other rational direction. Use primitive
integral forms. We have $\log|r(A)|\le14b$. The quadratic $F$ cannot
contain $r$ since the other factor has value of log size at most
$.52l+4b$. Thus $F$ is a scalar times $m^2$ for a linear form $m$
vanishing at $B$. Hold $r(A)\ne0$ fixed and use $u=m(A)$ as variable.
The formula $w=J(A)/S(A)$ now has constant denominator. Consequently
$\det W-496$ after substitution is a polynomial in $u$ of degree at
most eight with small rational coefficients. For clarity, invert the
two linear forms by their adjugate. Their coefficients are bounded
by $\exp(3b)$, their nonzero determinant by $\exp(7b)$ and the
two affine numerators by $\exp(17b)$. For $W$ clear the denominator
$D S(A)\det(m,r)^4$. Its size and the coefficients of the resulting
numerators are at most $\exp(100b)$. For the determinant equation
the integral coefficient bound is $\exp(210b)$. Since
$\log|m(A)|\ge(l-3b)/2$, the integer root bound forces the polynomial
to be identically zero. But the polar equation holds identically too.
At $u=0$ it makes a nonzero vector isotropic for a real symmetric
matrix of determinant $496>0$. This is impossible.

## When the quartic of the double cover is singular

Now project to $(U,z)$ in full rank and use
$$
 DW=M(A)+z C,\qquad G(v)=[vv^t,C],\qquad H(v)=[vv^t,M(v)],
 \qquad F=G^2+16DH .
$$
Assume the binary quartic $F$ does not have four distinct geometric
zeros. The nonsingular case is handled [separately](a2-ray24-double-cover.md).
If $F$ is zero or a scalar times the square of a quadratic,
$(8Dz-G(A))^2=F(A)$ gives a quadratic formula for $z$ with rational
coefficients. Indeed a nonzero quadratic factor cannot vanish at $A$
by its height, so the leading scalar must be a rational square.
Its integral square root polynomial has coefficient size at most
$100 T$ by the factor bound or the middle coefficient formula.
Substitution again gives a rank-two graph with bounds $10^6T^3$.

The remaining case is
$$
 F=L^2 J,\qquad q^2=J(A),\qquad 8Dz=G(A)+L(A)q ,
$$
where $L$ is a primitive integral linear form and $J$ a squarefree
integral binary quadratic. Indeed the unique repeated root is rational,
$L(A)\ne0$ by the root bound and $q=(8Dz-G(A))/L(A)$ is integral
since its square is. All the coefficients of $L,J$ are at most
$10^4T^2$. On the smooth projective conic $q^2=J(a)$ define
$$
 Z_0=G(a)+L(a)q,\qquad W_0=8D M(a)+C Z_0,\qquad f_0=\det W_0.
$$
At the given integral point the values are $8Dz$, $8D^2 W$ and
$496(8D^2)^2$. Neither $Z_0$ nor $f_0$ vanishes identically.
The identities on the conic include
$$
                        [aa^t,W_0]=Z_0^2/2.                    \tag{3}
$$

**Coordinates and contacts.** Factor $J=l_1 l_2$ over its splitting
field $K$, of degree at most two, assigning the integral leading
scalar to the second factor. Write $M_1$ for their row matrix,
$\Delta=\det M_1$. A parametrization over $K$ is
$$
 a=\operatorname{adj}(M_1)(u^2,v^2)^t,\qquad q=\Delta uv .
$$
At the given point choose $u^2=l_1(A), v^2=l_2(A), uv=q$ in an
extension for evaluating homogeneous forms. Then the displayed
parametrization gives $\Delta(A,q)$ and
$P=[u:v]=[l_1(A):q]$ lies in $K$. Neither linear factor vanishes at
$A$. The inverse and forward coordinate bounds give
$$
                 .23l<h(P)\le .26l+10b .
$$
Indeed $2h(P)=h(M_1 A)$ and $h(M_1)\le4b$ by the factor bound.

Let $Z_*,f_*$ be the pullbacks of $Z_0,f_0$, of degrees four and
eight. Their combined root heights are at most $60b$. Here are
coefficient estimates using affine heights. The factor list of $J$
costs at most $4b$ (the total normalized factor height is at most
$2b$), and $h(\Delta)\le 3b$ by the quadratic discriminant.
The two coordinate polynomials of $a$ and the polynomial for $q$
therefore cost at most $7b$ together. Substituting in $Z_0$ costs
at most $17b$, then in $W_0$ at most $19b$, and in $f_0$ at most
$39b$. These follow by taking maxima at finite places and using
the sums of at most $1000$ products at infinity at each step.
In the $W_0$ estimate the constant coefficient list of $8DM$ and
$C$ costs at most $2b$, with the $8DM$ term using only $14b$ for
the two factors from $a$. Summing the two Mahler measure bounds gives
the stated $60b$.

For contacts use the normalized valuation $d_v$ from
[the rank-two proof](a2-ray24-kummer.md#2-three-marked-directions-on-the-parameter-line).
Since $Z_*(u,v)=8Dz\Delta^2$,
$$
 \sum_{v\mid10}n_v d_v(Z_*,P)\ge l-50b .
$$
The negative valuations of $\Delta$ cost at most $6b$ with their
multiplicity. The positive coefficient minima cost at most $17b$
by the product formula on any one nonzero coefficient. For the
coordinate minima, primitivity gives
$\sum n_v\max(0,\min(\nu_v(u),\nu_v(v)))\le 4b$
by the inverse matrix, using $2\min(\nu_v(u),\nu_v(v))=
\min_i\nu_v((M_1 A)_i)$. For $f_*$ the corresponding sum of
$d_v(f_*,P)$ over 10 is at most $100b$. Indeed its value is
$496(8D^2)^2\Delta^4$, its coefficient denominators cost at most
$39b$ and negative coordinate minima cost at most $2b$ before
multiplicity. Thus some root $B$ of $Z_*$ has contact at least
$(l-50b)/4$ and is not a root of $f_*$.

The support of $Z_* f_*$ contains at least three points. Otherwise
$f_*$ has a single geometric zero, distinct from $B$. On the original
conic that zero, and then $B$, are rational by Galois invariance.
The real conic is a circle topologically, and the sign of the
even-degree $f_0$ is positive on the complement of its unique zero
by its value at the candidate and connectedness. At $B$, (3) gives
an isotropic vector for a real symmetric matrix of positive determinant,
a contradiction. Thus two other roots $B_1,B_2$ give (1) for $j=2$.

**Ramification.** We bound the primes of collision over $\mathbb Q$
before passing to the splitting field of the conic. Write
$\mathrm{Nm}(P)$ for the product of the values of a form on the conic
at $q$ and $-q$, substituting $q^2=J(a)$. The following rational
binary form of degree fourteen controls all the projected directions:
$$
                     B_0=J\,\mathrm{Nm}(Z_0)\,\mathrm{Nm}(f_0).
$$
It is nonzero. In particular $\mathrm{Nm}(Z_0)=-16DH$.
The coefficient bound $|B_0|_\infty\le10^{30}T^{12}$ follows by
expansion. To see the power of $T$, put $V=8D M+C G$ so
$W_0=V+C L q$. Then
$$
 \mathrm{Nm}(f_0)=
 (\det V+\det C\, F)^2-[V,C]^2 F .
$$
The two summands have coefficient bounds $10^{20} T^8$ using
$|V|_\infty\le10T^2$, $|F|_\infty\le80 T^2$.
Use the primitive squarefree part of $B_0(X,1)$, with coefficient
bound $10^{36}T^{12}$ by the factor bound.

Exclude primes dividing $30D$, the original leading scalar of $B_0$
or the discriminant of this squarefree part. Their log radical is at
most $340b$ by the Sylvester determinant of size at most 27, with
the leading scalar also covering content. At every other prime all
projected directions have distinct reductions when distinct, including
the direction at infinity. The conic is smooth and its parameter matrix
invertible with unit determinant. The splitting fields of the projected
directions and of $J$ are unramified. A projected root away from $J=0$
lifts by a square root of a unit in primitive local coordinates, giving
two distinct reductions. Over a root of $J$ the lift is unique.
Thus all distinct directions of $Z_* f_*$ remain distinct and their
fields are unramified. The integral point avoids these directions
on reduction because $Z_0,f_0$ take unit values there. Hence the
cross ratio and every conjugate are units. Taking sixth roots is
unramified as well.

For an explicit degree bound the splitting fields of $Z_* f_*$
and its conjugate over $K$ cost at most $(12!)^2$. The cross ratio
has at most $2\cdot4\cdot11\cdot10$ conjugates, since $P$ belongs
to $K$. With $\mu_6$ the resulting normal extension has degree at
most $4(12!)^2 6^{880}$. The log degree is less than $1800$.
Using the different bound again gives (2), completing the proof.

The [exact checks](../checks/ray24/singular.py) cover the norm
identities, the cofactor substitution, the graph rescaling and
the numerical margins.
