# A specialization test of degree at most five

Fix any exponent $E\ge54000$ and any of the four local sign choices.
Write
$$
 n=90,\qquad E=nb+c,\quad 0\le c<n,\qquad
 B=10^b,\quad w=10^c,\quad z=wB^n.
$$
We construct an integer matrix with **138 rows and 156 columns**.
Its kernel contains at least 13 linearly independent integral columns
of Euclidean length at most $B^{47/2}$. Any 13 such columns give
a nonzero polynomial $G$ of degree at most five. A solution on this
branch forces
$$
                         G(B)=0.                              \tag{1}
$$
Both the matrix and $G$ depend on the exponent. The degree bound does
not bound the number of exceptional exponents. The use of (1) is to
separate two issues in a polynomial approximation argument. Independence
over the rational function field holds uniformly, while independence
after evaluation can fail only at a common root of very low degree.
A [larger family of columns](a2-ray24-digit-plane.md) gives a
simple linear factor or no root. This uses the separation of
independent vectors in the fourth-precision lattice and allows
rational lifts of short dual rows.

## Digits and gaps

Let $s^2=-31$ at 2 and 5 with the specified signs and set
$$
              F=(248-2639 z^2)s^{-1}\pmod{B^{4n}}.
$$
Choose $f(T)\in\mathbb Z[T]$ of degree below $4n$ such that
$$
 f(B)\equiv F\pmod{B^{4n}},\quad
 f(T)\equiv T^{60}+T^{210}\pmod3,\quad |f_i|\le3B/2.      \tag{2}
$$
To do so, start with a representative of $F$. At step $i$ choose
the digit in $[-3B/2,3B/2)$ equal to the current integer modulo $B$
and to the prescribed coefficient modulo 3. Subtract it and divide
by $B$. This works because $B\equiv1\pmod3$.

For $24\le r\le29$ let $K_r$ consist of polynomials $p$ of degree
below $2n-r$ such that the coefficients of $fp$ vanish in
$$
                 [n-r,n)\quad\text{and}\quad[3n-r,4n).        \tag{3}
$$
Use the coefficient vectors with the usual Euclidean norm. The
constraint row for index $j$ has entries $f_{j-i}$ for
$0\le i<2n-r$, with negative indices giving zero. Attach the column
$$
 v(p)=(p,L,H)^t,\qquad L=fp\bmod T^n,\quad H=fp\bmod T^{4n},
$$
where remainders have degree below their respective moduli. By (3),
$\deg L<n-r$ and $\deg H<3n-r$. Hereafter the matrix in the
test is the one for $r=24$.

### How many small columns are guaranteed?

Modulo 3 the two blocks of rows select exactly the coordinates
$$
             [30-r,30)\quad\text{and}\quad[60-r,150).
$$
Indeed just the first term of (2) contributes in the lower interval
and just the second in the upper. Thus all $n+2r$ rows are independent,
and $\dim_{\mathbb Q}K_r=n-3r$ after scalar extension.

The integral kernel at $r=24$ has rank 18 and covolume at most
$(2B\sqrt{156})^{138}$ in its real span. This is Hadamard's bound
on the row lattice. Saturating the rows can only decrease their
covolume, and complementary primitive integral lattices have equal
covolume by taking the Hodge dual of their primitive Plücker vectors.
Minkowski's second theorem, using the cube of side $2/\sqrt{18}$
inside the unit ball, bounds the product of the 18 Euclidean minima by
$$
             18^9(2B\sqrt{156})^{138}< B^{141}.
$$
All minima are at least one. Six minima larger than $B^{47/2}$
would contradict this inequality. This proves the assertion about 13
columns. No reduction algorithm is assumed to attain the minima.

## The common factor

For any three columns the determinant of the $v(p)$ is divisible by
$T^{5n}$. Subtract $f$ times the first row from each of the other
two and take out $T^n$ and $T^{4n}$. At $r=29$ the degree of the
determinant is at most
$$
           (2n-30)+(n-30)+(3n-30)=5n.
$$
Moreover there is a triple giving a **nonzero** determinant.
Modulo 3 take $1,T^{30},T^{150}$ for $p$. These are exactly the
free coordinates at $r=29$ and their determinant is $\pm T^{5n}$.
Lift the three vectors to the integral kernel by the adjugate of
the pivot matrix, multiplying each free vector by its determinant,
a unit modulo 3. Denote the resulting three-column matrix by $A(T)$.
Then
$$
              \det A(T)=aT^{5n},\qquad a\in\mathbb Z\setminus\{0\}.
$$
In particular the full kernel specializes onto all three directions
over $\mathbb Q$ at every nonzero rational argument.

Multiplying each column of $A$ by $1,T,\ldots,T^5$ gives 18 columns
of $K_{24}$. Indeed the gaps ensure the truncations commute with
these shifts. The columns are independent over $\mathbb Q$ since
$A$ is invertible over $\mathbb Q(T)$. They therefore span $K_{24}$
over $\mathbb Q$.

Now take any 13 or more independent short columns as above. Define
$G(T)$ as the monic gcd over $\mathbb Q[T]$ of
$$
       T^{-5n}\det\big(v(p_i),v(p_j),v(p_k)\big)              \tag{4}
$$
over triples of distinct columns. Write each $v(p_i)=A(T) u_i(T)$.
Then $u_i\in\mathbb Q[T]^3$ has degree at most five. The $u_i$ have
rank three over $\mathbb Q(T)$, since otherwise projection to at most
two coordinates would be injective on their span, of rational dimension
at most $2\cdot6=12$. In particular (4) is nonzero for some triple.

Put $M=\mathbb Q[T]^3/\sum_i\mathbb Q[T]u_i$. By Smith normal form,
$\dim_{\mathbb Q} M=\deg G$, since (4) differs from a minor of the
$u_i$ only by the constant $a$. The image in $M$ of the columns of
degree at most five has dimension at most $18-13=5$. Filter these
images by degree, starting with zero at degree $-1$. Whenever two
consecutive images agree, the earlier image is stable under $T$ and
contains all the constant generators, so it equals $M$. There are
six steps through degree five. At least one must be an equality,
proving $\deg G\le5$. More generally $d\ge13$ independent columns
give $\deg G\le18-d$.

## Why a solution forces the root

The [deep congruence](a2-ray24-diagonal.md#quantitative-implication-for-a-solution)
and $60\cdot248=14880$ give
$$
         B^{4n}\mid400\big(8X+(k-60z^3)F\big).
$$
For $P=p(B)$, $L_0=L(B)$ and $H_0=H(B)$, we have $H_0\equiv FP$
modulo $B^{4n}$ and $L_0\equiv FP$ modulo $B^n$. Hence
$$
            B^{4n}\mid400(8XP-60z^3L_0+kH_0).                \tag{5}
$$
For a short column the geometric series bound gives
$$
 |P|\le B^{2n-1/2},\quad |L_0|\le4\cdot156 B^{n-1/2},\quad
 |H_0|\le4\cdot156 B^{3n-1/2}.
$$
For the latter two bounds use $|[T^j]fp|\le 156\cdot 2B\cdot B^{47/2}$.
Using $|X|<139z^2$, $0<k<6z$, the absolute value on the right of
(5), divided by $B^{4n}$, is at most
$$
      400\big(1112+4\cdot156(60+6)\big)10^{267}B^{-1/2}<1
$$
because $b\ge600$. So every short column at $B$ is annihilated by
the same nonzero row $(8X,-60z^3,k)$. This proves (1).
In fact if the evaluated rank is $j$ then $(T-B)^{3-j}$ divides
$G$, by constant row operations on each determinant.

## Reproduction and a control case

The [checker](../checks/ray24/digit_gap.py) verifies the pivot sets,
determinant, margins and digit reconstruction for both extreme
remainders at $b=600$. It also uses PARI to propose integer columns
at $B=10$, $z=10^{90}$. At this small radix the uniform margins
are inapplicable, so the checker tests the two gaps, independence
and the strict bound in (5) directly, using the whole real box.

For the branch with $s\equiv1\pmod4$, $s\equiv2\pmod5$, the
checker finds 18 independent columns and $G=1$. For a control, set
$$
 k_*=543z/100+1,\qquad X_*=(sk_*\bmod z^2)-133z^2,\qquad
 F_*\equiv -8X_*/(k_*-60z^3)\pmod{z^4}.
$$
The denominator is a unit. Here $F_*\equiv F\pmod{z^2}$ since
$248/s=-8s$, but the full residues differ. The control gives 17
independent columns and $G=T-10$. Finally $F=0$ gives 16 columns
and $G=(T-10)^2$. Neither control is a solution. The first shows
why a proof using only the quadratic precision of the slope and
the two separate real bounds cannot rule out the exceptional root.
