# An effective shape theorem for a single relation

An elementary height comparison makes the
[exceptional shape](a2-ray24.md#shape-of-the-remaining-equations)
necessary at a single point, with an explicit size threshold. The
argument includes irreducible equations of arbitrarily high degree
in the second variable. The threshold for a primitive irreducible
polynomial does not depend on that degree.

Use $x=X/k$, $y=z/k$, $L=\log z$ and
$$
 p(Y)=65975+372000Y-2214144Y^2,\quad j(Y)=Y^2p(Y),\quad
                 100(x^2+31)=k^2 j(y).
$$
The [integer conditions](a2-ray24.md#joint-count) give $5z<k<6z$,
$119z^2<|X|<139z^2$ and the primitive pairs $(X,k),(z,k)$.
All coefficient norms in this note are sums of absolute values.

**Theorem.** Let $F(T,Y)$ be primitive irreducible over $\mathbb Q$
with integer coefficients, $\deg_T F=a\ge1$ and $H=\|F\|_1$.
Put
$$
 s=2a^2-a,\quad R=4s(s+1),\qquad
 B=2\log H+a\log(3000000(a+1)).
$$
If $F(x,y)=0$ and
$$
                       L>(a(R+4)+3s)B,                       \tag{1}
$$
then $a=2m$ is even, $\deg_Y F=\deg F=4m$ and
$$
 F(T,Y)=\sum_{i=0}^m (T^2+31)^i j(Y)^{m-i}
                         \big(A_i(Y)+T B_i(Y)\big),           \tag{2}
$$
where $\deg A_i\le2i$, $\deg B_i\le2i-1$, $B_m=0$ and
$A_0$ is a nonzero constant. The coefficient polynomials in (2)
are rational. In particular (1) excludes every odd first degree
unconditionally.

The comparison is short because only three heights are needed.
The first fixes the minimum degree in $Y$. The second uses a
generic linear projection to control total degree. The third is a
norm in $T$ that records all three finite fibres of $j$ at once.

## An elementary height comparison

Let $P(U,V)$ be integral and irreducible over $\mathbb Q$, of
positive degrees $(M,n)$, with $\log\|P\|_1\le B$. At a rational
point $(u,v)$ on it, write $h$ for logarithmic projective height.
For integers $r\ge M$, $t\ge0$ assume
$$
 M(t+1)>rn,\qquad D=(r-M)(t+1),\qquad
                    C=(D+1)B+\log(D+1).
$$
At least one of the following two bounds holds.
$$
 \begin{aligned}
 h(u)&\le n C+t B,\\
 (r-M+1)h(u)&\le t h(v)+C .                                  \tag{3}
 \end{aligned}
$$

Indeed take an integral polynomial $Q$ of bidegree at most
$(r-1,t-n)$ such that
$$
                         PQ=A+U^r A',
$$
where both $A,A'$ have bidegree at most $(M-1,t)$. The
$r(t+1-n)$ unknown coefficients exceed the $D$ homogeneous
conditions cancelling the middle powers. A nonzero solution has
$\|Q\|_1\le(D+1)\exp(DB)$. Select a maximal independent set of
columns in the system and one more, and use signed minors on
independent rows. Every row has sum norm at most $\|P\|_1$.
This bound also works at rank zero and does not depend on the
total number of columns.

Both parts are nonzero. Otherwise $P$ divides the remaining part
since it is prime to $U$, contrary to its $U$-degree. If $A'(u,v)=0$
then $\mathrm{Res}_V(P,A')$ is nonzero, vanishes at $u$, and has
log coefficient norm at most $nC+tB$ by multiplying the row sum
norms in the Sylvester determinant. The rational root bound gives
the first inequality. Otherwise evaluate $[A:A']$ on primitive
pairs, homogenizing both entries to $(M-1,t)$. Its height is
$r h(u)$ and is bounded by $(M-1)h(u)+t h(v)+C$, proving (3).

In all applications $t\le2s$, $D\le R$ and $\log(R+1)\le B$,
the latter following from $R+1\le25a^4$.
Hence $C\le(D+2)B$. For $n\le a$ the first alternative contradicts
(1) whenever $h(u)\ge L$. For $n\le2a$ it still does so when
$D\le R/2$.

## Two degree comparisons

Write $b=\deg_Y F$. For $b=0$ the rational root bound gives
$2L\le h(x)\le\log H$, impossible. If $1\le b<2a$, take
$P=F$, $(u,v)=(x,y)$ and
$$
 q=\left\lfloor\frac{a(b-1)}{2a-b}\right\rfloor+1,\qquad
                  r=q+a,\qquad t=2q .
$$
Then $q\le2a(a-1)+1\le s$, $M(t+1)>rn$ and
$D=q(2q+1)\le R/2$. Since $h(x)\ge2L$ and $h(y)\le L+2$,
the second inequality of (3) would give $2L\le4q+C$,
again contradicting (1). Thus $b\ge2a$.

For later use, suppose $h(u)\ge L$, $h(v)\le cL+B$ for $c=2$
or $4$, $n\le a$, and $M>cn$. Set
$$
       t=\left\lfloor\frac{M(n-1)}{M-cn}\right\rfloor+1,\qquad
                        r=ct+M .                             \tag{4}
$$
If $t\le s$, then $M(t+1)>rn$, $D=ct(t+1)\le R$. The second
inequality of (3) gives $L\le tB+C$, impossible. In particular
$t\le s$ always holds when $c=2$, since
$M/(M-2n)\le 2n+1$.

Choose $1\le\lambda\le a+1$ integral with the top homogeneous
part of $F$ nonzero at $(-\lambda,1)$. Then
$$
 P(U,V)=F(V-\lambda U,U),\qquad (u,v)=(y,x+\lambda y)
$$
has $M=\deg F$, $n=a$ and log norm at most
$\log H+a\log(a+2)\le B$. Irreducibility is preserved by the
linear substitution. The common denominator $k$ gives
$h(v)\le2L+\log(139+\lambda)\le2L+B$. By (4) we have
$\deg F\le2a$, proving $b=\deg F=2a$.

## A norm with controlled content

Write $F(T,Y)=F_0(T^2+31,Y)+T F_1(T^2+31,Y)$.
Choose an integer $1\le\lambda\le2a+1$ such that
$H_0(Y)=1+\lambda Y^4$ shares no root with the leading
$T$-coefficient of $F$. This is possible by degree. Use
$$
         u=y,\qquad v=(x^2+31)H_0(y)/j(y)
                 =\frac{k^4+\lambda z^4}{100 k^2}.
$$
Thus $h(v)\le4L+\log(3600+2a+1)\le4L+B$. Put $Z=Vj/H_0$ and
$$
 G(Y,V)=H_0^a\big(F_0(Z,Y)^2+(31-Z)F_1(Z,Y)^2\big).
$$
This polynomial has $V$-degree $a$ and $Y$-degree $2b+4a=8a$.
For the latter compare leading powers at $Y=\infty$ before
multiplying by $H_0^a$. Substitution of the nonconstant linear
polynomial $Z(\infty)=-2214144V/\lambda$ into the norm of the
nonzero leading $Y$-coefficient cannot give the zero polynomial.
The same calculation, or expansion of $F(T,Y)F(-T,Y)$ before
substitution, gives
$$
         \|G\|_1\le H^2\big(32\|H_0\|_1+\|j\|_1\big)^a\le e^B .
$$

Any nonconstant content in $Y$ divides a power of $j$. At a root
of $H_0$ only the highest power of $Z$ survives after clearing
denominators, with nonzero coefficient by choice of $\lambda$.
At every other point off $j=0$, $Z$ is a nonconstant linear
polynomial in $V$ and $F(T,Y)$ specializes to a nonzero polynomial
in $T$, by primitivity in $\mathbb Q[Y]$.

Let $\beta$ be a root of $j$ of multiplicity $e$. All three
such numbers are real and $H_0(\beta)>0$. The exact order of
the content there is
$$
 c_\beta=2\min_{\substack{i\ge0\\l\in\{0,1\}}}
          \big(\operatorname{ord}_\beta [Z^i]F_l(Z,Y)+ie\big).
                                                              \tag{5}
$$
Indeed the smallest-order terms of each $F_l$ survive as a
nonzero polynomial in $V$ when that part is present. The two
leading squares cannot cancel, since their relative factor is
$31$ at the real point. Some coefficient in the minimum has
order zero before substitution, so $c_\beta\le 2e\lfloor a/2\rfloor$.
In particular $C_0=\sum_\beta c_\beta\le4a$ is even.

Over $\mathbb Q(Y)$ the primitive part of $G$ is irreducible or
the square of an irreducible polynomial, up to scalar. Indeed the
conjugates of a root of $F$ form a single orbit. Passing to its
square has fibres of size one, or size two if $F$ is even in $T$.
The exceptional polynomial $T$ cannot vanish at the point. The
affine change from the square to $V$ preserves those multiplicities.
Thus the primitive irreducible equation $P$ of $(u,v)$ obtained
from $G$ has
$$
           M=(8a-C_0)/f,\qquad n=a/f,\qquad f=1\text{ or }2.
$$
It has log coefficient norm at most $B$. In the even case one can
start directly with $H_0^{a/2}F_0(Z,Y)$, satisfying the same
norm bound. In either case dividing out the content does not
increase the norm. Indeed $p$ is primitive irreducible, and
$\|pQ\|_1\ge(2214144-372000-65975)\|Q\|_1$ by the triangle
inequality. Powers of $Y$ have no effect.

If $C_0<4a$ then $M>4n$ and
$$
               M/(M-4n)=1+4a/(4a-C_0)\le2a+1 .
$$
Thus (4) with $c=4$ gives $t\le(2a+1)(a-1)+1=s$ and a
contradiction. Consequently $C_0=4a$ and each inequality
$c_\beta\le ea$ is an equality. In particular $a=2m$. Equation
(5) now forces $j^{m-i}$ to divide each coefficient $[Z^i]F_l$.
Before division its degree in $Y$ is at most $4m-2i-l$ by total
degree. After division the degree is at most $2i-l$. This proves
(2), including $B_m=0$ by first degree and $A_0\ne0$ since
$T^2+31$ does not divide $F$.

## A conditional consequence in first degrees up to three

Use here only the additional input of the
[quadratic exclusion](a2-ray24-spectra-both-overlap.md).
For any primitive irreducible $F$ with $1\le a\le3$ and
$F(x,y)=0$ we have
$$
                         L<15100(40+2\log H).                 \tag{6}
$$
Indeed the right side exceeds the threshold in (1) for each such
$a$. Thus a violation of (6) requires $a=2$ and $b=4$, when the
quadratic exclusion applies with $W\le36H$ and
$\log(10^9\,2^{16}W^2)<40+2\log H$.
For a general nonzero integral equation with first degree at most
three and second degree at most $d$, replace $H$ on the right
by $2^{3+d}\|F\|_1$. Apply the result to an irreducible factor
vanishing at the point, using the coefficient bound from
multivariate Mahler measure. This bound follows by applying the
one-variable coefficient estimates successively and using
multiplicativity and the lower bound one for nonzero integral
polynomials. A factor in $Y$ alone is handled by $h(y)\ge L$
and the rational root bound.

The [verifier](../checks/ray24/spectra_agent_both_shape.py)
checks the dimension identities, the norm specialization and the
small-degree margins. The theorem gives no reason that a putative
solution must admit a relation of the indicated height. At degree four,
the eleven-coefficient family in the
[quartic sieve](a2-ray24.md#quartic-sieve) is still possible.
