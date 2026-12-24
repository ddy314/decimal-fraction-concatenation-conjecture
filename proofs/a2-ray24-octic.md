# A second fibre for the intersection estimate

The [weighted quartic test](a2-ray24-weighted.md) uses the decimal
primes. There is another test, at infinity, which can work even when
the binary quartic on the zero fibre is irreducible. The extra
input is the **fixed nonzero value** of a second form. Everything here
is unconditional.

## Two equations of weight four

Give $x,y,Z$ weights $1,1,2$. Let
$$
 P=cZ^2+G Z+H,\qquad Q=dZ^2+N Z+M
$$
be integral forms of weight four, with $c\ne0$, and $P$ irreducible
over $\mathbb Q$. Suppose $A$ is a primitive pair and
$$
 P(A,z)=0,\qquad Q(A,z)=t\ne0,\qquad
 z^{.48}/3\le |A|_\infty\le3z^{.52},\qquad z\ge1
$$
with $z,t$ integers. Let $B$ be an integer with
$$
 B\ge10^{12},\quad 10\|P\|_1\le B,\quad
 100\max(\|Q\|_1,|t|)\le B^2.
$$
Put $a=cM-dH$, $b=cN-dG$. The binary octic to test is
$$
 F=a^2-b(MG-NH).
$$
It is the degree-two homogeneous resultant in $Z$ (pad $Q$ by
leading zero coefficients if necessary). In particular $F$ is nonzero.
Indeed over $\mathbb Q(x,y)$ the irreducible $P$ would otherwise
divide $Q$ and the quotient would be constant, contrary to $t\ne0$.

**Theorem.** Suppose $F$ has two nonconstant coprime factors whose
product is $F$. Retain multiplicities within the factors. Then

| Partition of eight | Upper bound |
|---|---:|
| $1+7$ | $z<B^{1660}$ |
| $2+6$ | $z<B^{560}$ |
| $3+5$ | $z<B^{260}$ |
| $4+4$ | $z<B^{220}$ |

Any one available partition suffices. There is no separability
hypothesis on either factor.

### Choosing the large factor

Write $F=fg$ over the integers. Then
$\|f\|_1\|g\|_1\le 2^8\|F\|_1\le B^6$ by the
Mahler measure bound, also allowing a coordinate factor.
The homogeneous Sylvester matrix is invertible. Its adjugate
expresses its nonzero determinant times either pure seventh power
as a combination of the seven-degree monomial multiples of $f,g$.
Each cofactor is bounded by $B^{42}$ by Hadamard's inequality.
At $A/|A|_\infty$ choose the pure power of modulus one. Thus one
factor, which we now call $g$, of degree $j$, satisfies
$$
                 |g(A)|\ge B^{-43}|A|_\infty^j.               \tag{1}
$$
We can suppose $z\ge B^{160}$ throughout. Neither factor vanishes
at $A$, by the rational root bound $|A|_\infty\le B^6$ in that
case.

In $\mathbb Z[x,y,Z]/(P)$ multiplication by $c^2 Q$ on the span
of $1,Z$ is represented by
$$
        L=\begin{pmatrix} ca & -bH \\ cb & ca-bG\end{pmatrix},
          \qquad \det L=c^2F .
$$
This identity in particular gives
$F(A)=t(2a(A)c-b(A)G(A)-c^2t)$ by taking the norm of $Q-t$
or expanding the resultant. For $j\ge5$, (1) therefore gives
$$
  3^{-j}B^{-43}z^{.48j}\le |F(A)|\le B^7 z^{2.08}.
$$
This is impossible for $z\ge B^{160}$.

### Making a multiple of the large factor

For the other degrees take the following parameters. Put $m=jr-1$,
$k=8r-2$. Here $k$ denotes a dimension, unrelated to the ray variable.

| $j$ | $r$ | $m$ | $k$ | $u$ |
|---:|---:|---:|---:|---:|
| 1 | 4 | 3 | 30 | 394 |
| 2 | 2 | 3 | 14 | 102 |
| 3 | 1 | 2 | 6 | 50 |
| 4 | 1 | 3 | 6 | 28 |

A pair $(T_0,T_1)$ of binary forms of degrees $m,m-2$ represents
$T=T_0+ZT_1$ of weight $m$. It has $2m$ coefficients. We seek
$$
                 L^r\binom{T_0}{T_1}
                    =g^r\binom{U_0}{U_1},                    \tag{2}
$$
with $U_0,U_1$ representing a form of weight $4r-1$, giving $k$
more coefficients. The rank of this system over $\mathbb Q$ is
at most $k+jr$.

To prove the rank assertion, first project modulo the $k$-dimensional
space on the right. Choose a rational change of variables so $g$
does not vanish at $(1,0)$, and put $y=1$. Divisibility by $g^r$
after this change and specialization is equivalent to homogeneous
divisibility in each of the two degrees, by homogenization.
At an irreducible divisor $p$ of $g(x,1)$, put $h=r v_p(g)$.
The two invariant factors of $L^r$ over $\mathbb Q[x]_{(p)}$
have orders $a_1,a_2\ge0$ with $a_1+a_2\ge h$, by its determinant.
The image modulo $p^h$ therefore has dimension
$$
  (\deg p)\big((h-a_1)_++(h-a_2)_+\big)\le h\deg p .
$$
Summing gives the asserted bound, including common zeros of all
entries of $L$. The change of coordinates is used only for rank.

Work in the original coordinates, with integral boxes starting at
zero of side lengths $B^u$ for $T$ and $B^{u-2r}$ for $U$, endpoints
included. The sums of the coefficient norms in each column of $L$
are at most $B^4$. Thus each equation of (2) moved to the left has
at most $15B^{u+4r}$ possible outputs, using $2m\le6$ and
$\|g\|_1\le B^6$. Keep just a maximal independent set of equations.
The ratio of the number of inputs to the number of possible outputs
is at least
$$
 B^{(jr-2)u-4r\cdot jr-6rk}/15^{k+jr}>1 .
$$
Subtract two inputs giving the same outputs. In the resulting
solution $T$ is nonzero because the right side of (2) is injective
in $U$. Its coefficients have modulus at most $B^u$.

### Applying the divisibility

If $T(A,z)=0$, the binary form
$$
             cT_0^2-GT_0T_1+H T_1^2
$$
vanishes at $A$. It is nonzero by irreducibility of $P$ and its
coefficient sum is at most $B^{2u+2}$. Primitivity gives
$z^{.48}\le B^{2u+3}$.

Otherwise (2) evaluated at the point implies
$g(A)^r\mid (c^2 t)^r T(A,z)$. In particular
$$
  3^{-jr}B^{-43r}z^{.48jr}
    \le |(c^2 t)^r T(A,z)|
    \le B^{4r+u+1} z^{.52m}.
$$
The two bounds on $\log_B z$ are at most
$(2u+3)/.48$ and $(47r+u+2)/(.48jr-.52m)$.
They give the stated table. The [integer checks](../checks/ray24/octic.py)
verify the budgets, identities, and sample ranks with repeated factors.

## Applications

For [rank three of the joint count](a2-ray24-intersection.md)
with full projection to $(U,z)$ take $B=10^{12}H'$. With the notation
of the [first fibre](a2-ray24-weighted.md#rank-three-of-the-joint-count)
use
$$
 P=4DZ^2-[vv^t,C]Z-[vv^t,M(v)],\quad
 Q=\det(M(v)+Z C),\quad t=496D^2.
$$
Here $\|Q\|_1\le32(H')^2$. For $K\le z^{.02}$ the size
hypothesis holds. Hence for $E\ge2418706$, irreducible $P$ and
split $F$,
$$
 H'>z^{1/1700},\qquad N<112000 K^2 z^{1-1/1700}R_0^3 .
$$
For a $4+4$ partition the same statements hold with $1/230$.

For [angular planes](a2-ray24-weighted.md#angular-planes) with invertible
first projection use (3) there and take
$$
       Q=|LU+Z C|^2-816 D^2 Z^2,\qquad t=-31D^2 .
$$
Here $|\cdot|^2$ is the sum of two squares and $U=(x^2-y^2,2xy)^t$.
The equation follows from $m^2+n^2=816z^2-31$.
The coefficient bounds there give $\|Q\|_1<10^5(gH)^2$,
so take $B=10^{12}gH$. Thus $gH>z^{1/1700}$ in the same
irreducible and split cases.

**Even degrees in the angular test.** If $L$ is invertible, each
irreducible factor of odd degree in $F$ occurs to even multiplicity.
Indeed, at its projective root over an odd-degree field $K_0$ take a
common root $Z$ of $P,Q$. If $Z=0$, vanishing of $|LU|^2$ in $K_0$
would give $LU=0$ since $i\notin K_0$. This contradicts $U\ne0$.
If $Z\in K_0^\times$, then 816 is a sum of two squares in $K_0$.
Taking the norm down to $\mathbb Q(i)$ from $K_0(i)$ of such a
representation gives a Gaussian rational of norm $816^{[K_0:\mathbb Q]}$.
This is impossible at 3. Thus $P$ has two conjugate roots there
and both are zeros of $Q$.

More precisely $F$ is the norm of $cQ$ in the quadratic algebra
of $P$ over the function field of the direction. At this place,
after choosing a nonvanishing projective coordinate, the reduction
of the monic $P/c$ is irreducible. Divide the two coefficients of
the remainder of $cQ$ by their largest common power of the local
parameter. The reduced remainder is nonzero in the quadratic residue
field, hence its norm is a unit. Restoring that power gives even
order. Consequently a split $F$ here always has a $2+6$ or $4+4$
partition, and $gH>z^{1/570}$.

For example in (3) take
$$
 D=2976,\quad L=\begin{pmatrix}0&1\\13195&0\end{pmatrix},
 \qquad C=(0,37200)^t .
$$
The binary quartic $P(x,y,0)$ is irreducible over $\mathbb Q$,
so $P$ is irreducible as well by weighted homogeneity. Yet the octic
has $y^4$ as an exact factor and admits a $4+4$ partition. The example
illustrates the two tests on forms, without supplying a solution.

These estimates do not address a single irreducible orbit with its
multiplicity in $F$. They also do not control all ranks of the
intersection.
