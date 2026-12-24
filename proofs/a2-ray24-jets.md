# Nonsplit simple zero fibres by local expansions

This result is **conditional** on Theorem 2.1 and the local rules of
Wenxuan Chen, [*Spectral height inequalities in arbitrary rank*, v1, §§2–3](https://hexagonmath.org/pdf/2612.02852v1#page=3).
The [posting](https://hexagonmath.org/2612.02852v1) reports no human
verification. The construction of the flags and the stability argument
below are independent of that inequality.

Let $H(K,Z)$ be integral of total degree $d\ge4$, with $P(K)=H(K,0)$
irreducible over $\mathbb Q$ of degree $d$. Put
$$
 b=d+\log\|H\|_1,\quad z=10^E,\quad L=\log z,\quad
 F=\text{the splitting field of }P\text{ with }i=\sqrt{-1}
 \text{ adjoined},\quad e=[F:\mathbb Q].
$$
Use the sum of absolute coefficients. For an integer $k$,
$$
 H(k,z)=0,\quad |k|\le 6z
 \qquad\Longrightarrow\qquad
 \boxed{L\le400000\, e d b^2}.                                \tag{1}
$$
In particular $e\le2d!$. The approximation spaces have dimension at most
six even for unbounded $d$. The argument uses the *first three*
coefficients after the constant term in a formal branch, without computing
any exceptional spaces. See the [split-fibre argument](a2-ray24-fibres.md)
for a different, unconditional estimate linear in $b$ when there are two
coprime groups.

## Four sets of flags

At a root $\alpha$ write
$$
 K(Z)=\alpha+\beta Z+\gamma Z^2+\delta Z^3+O(Z^4),\qquad
 H(K(Z),Z)=0.
$$
All coefficients are in $\mathbb Q(\alpha)$ and all branches are
conjugate. Test whether $\beta=u+v\alpha$ for rational $u,v$. In that
case use $D=1+vZ$, $Q=K-uZ$. The following table gives the evaluated
row $Y$, the growth exponent $h$, the ordered integers $c_i$, and
their mean $B$.

| Condition | $Y$ | $h$ | $c$ | $B$ |
|---|---|---:|---|---:|
| $\beta$ nonaffine, $\gamma\ne0$ | $(1,K,K^2,Z,ZK,Z^2)$ | 2 | $(0,1,2,3,4,4)$ | $7/3$ |
| $\beta$ nonaffine, $\gamma=0$ | $(1,K,Z)$ | 1 | $(0,1,3)$ | $4/3$ |
| $\beta$ affine, $\gamma\ne0$ | $(D^2,DQ,Q^2,Z^2)$ | 2 | $(0,2,3,4)$ | $9/4$ |
| $\beta$ affine, $\gamma=0$ | $(D,Q)$ | 1 | $(0,3)$ | $3/2$ |

The listed flag rows $T_j$ have index $j$ equal to their order.
Complete to any full flag at the last order. In the first case take
$$
 \begin{aligned}
 T_0&=(1,\alpha,\alpha^2,0,0,0),\\
 T_1&=(0,\beta,2\alpha\beta,1,\alpha,0),\\
 T_2&=(0,\gamma,2\alpha\gamma+\beta^2,0,\beta,1),\\
 T_3&=(0,\delta,2\alpha\delta+2\beta\gamma,0,\gamma,0).
 \end{aligned}
$$
They are independent by the first, fourth, sixth and fifth columns.
In the second case take $T_0=(1,\alpha,0)$, $T_1=(0,\beta,1)$.
In the third take
$$
 T_0=(1,\alpha,\alpha^2,0),\quad T_2=(0,\gamma,2\alpha\gamma,1),
 \quad T_3=(0,1,2\alpha,0).
$$
Indeed on the branch the row is
$D^2 T_0+Z^2 T_2+(\delta+v\gamma)Z^3 T_3+O(Z^4)$.
The last case only uses $T_0=(1,\alpha)$.

## Stability over the rationals

Let $r$ denote the row length. For a rational $t$-dimensional
space $W$ of columns restrict the flag rows to $W$ in order.
Let $m(W)$ be the sum of the orders at the $t$ jumps in rank.
All proper nonzero $W$ satisfy
$$
                 m(W)<Bt.                                    \tag{2}
$$
The actual gaps are at least $1/4$. These statements concern ordinary
rational subspaces, with the ranks computed over $F$.

In the first case regard $W$ as a space of quadratic polynomials.
Write $r_j$ for the rank of the first $j$ rows for $j=1,2,3$.
The kernel on rational columns of $T_0$ is
$U=Z\langle1,K,Z\rangle$, since $\deg\alpha\ge4$.
On $U$ the rational kernel of $T_1$ is the line of $Z^2$.
On any rational plane in $U$, the rows $T_1,T_2$ have rank two.
Indeed this is immediate for a plane containing $Z^2$. Otherwise
a basis is $Z(1+aZ),Z(K+bZ)$ and dependence gives
$\beta=a\alpha-b$.

If $W$ projects onto all three coefficients at $Z=0$, then
$r_2=2$. Otherwise the lifts of $1,K,K^2$ with respective linear
coefficients $a+bK,c+d'K,f+gK$ in $Z$ give
$$
 \beta=b\alpha^2+(a-d')\alpha-c,\qquad
 b\alpha^3+(a-2d')\alpha^2+(g-2c)\alpha+f=0.
$$
This forces $b=0$ and contradicts nonaffinity.

These observations give the table below. The last column uses
$m(W)=4t-r_1-r_2-r_3-r_4$, where $r_4\ge r_3$.
For a rational line at least one of the first three restrictions
is nonzero.

| $t$ | Condition | Lower bounds on $(r_1,r_2,r_3,r_4)$ | Upper bound on $m$ |
|---:|---|---|---:|
| 1 | any | $(0,0,1,1)$ | 2 |
| 2 | inside $U$ | $(0,1,2,2)$ | 3 |
| 2 | otherwise | $(1,1,1,1)$ | 4 |
| 3 | $U$ | $(0,1,2,3)$ | 6 |
| 3 | otherwise | $(1,1,2,2)$ | 6 |
| 4 | any | $(1,2,2,2)$ | 9 |
| 5 | any | $(1,2,3,3)$ | 11 |

For the row $W=U$ use $\gamma\ne0$ in $T_3$. For the other
three-spaces use either full projection or a nonzero member of $U$.
At dimension four a deficient projection leaves at least a plane
in $U$. At dimension five such a plane is automatic.

In the second case every rational line has order at most one and
every rational plane has the first two jumps at orders zero and one.
For the latter assertion, a plane containing $Z$ is immediate, and
otherwise use the lifts $1+aZ,K+bZ$. In the third case the rational
kernel of $T_0$ is only the last coordinate. For $t=1,2$ the upper
bounds are $2,4$. For $t=3$ the first two ranks are one and two.
Indeed if the last coordinate is absent as a direction in $W$,
the space is a graph with last entries $a,b',c'$ over the first
three coordinates. Dependence gives $\gamma=a\alpha-b'$ and
$a\alpha^2-2b'\alpha+c'=0$, contradicting $\gamma\ne0$.
Thus $m\le6$. In the last case every rational line has order zero.

## Controlling denominators and heights

Assume (1) fails. Write $R=|\operatorname{Res}(P,P')|$.
By the row norm bound on the Sylvester determinant,
$\log R\le 2db$. For $p=2,5$ put $a_p=v_p(R)$, where
$v_p(p)=1$. Since $z\mid P(k)$, the resultant identity gives
$s_p=v_p(P'(k))\le a_p<E/2$. Hensel lifting gives a root
$\alpha_p\in\mathbb Q_p$ with $v_p(k-\alpha_p)\ge E-s_p$ and
$v_p(P'(\alpha_p))=s_p$. At each place above $p$ take as $\alpha$
the unique global root with that image. Thus the flags at these
places are permuted by Galois. Use
$$
             w_{v,i}=(B-c_i) E\log p
$$
as the finite weights and zero elsewhere. Here and below the local
degree weights $n_v$ over any rational prime sum to one.

A branch coefficient of index $j\ge1$ has valuation at least
$-(2j-1)s_p$. Indeed the recursion divides by $P'(\alpha_p)$.
Terms in the coefficient at index $j$ involve either at least two
earlier positive indices, or a positive explicit power of $Z$.
This proves the bound by induction. The series at $z$ converges and
gives $k$ by local uniqueness (the divided difference between
two such roots would have valuation $s_p$).

Use absolute logarithmic projective heights with maximum norms,
writing $h_2$ when the archimedean norms are Euclidean.
The height of $\alpha$ is at most $b/d$ by the Mahler measure
formula. Let $J$ be the tuple of 1 and all coefficients of positive
degree at most three in the expansion of $H(\alpha+T,Z)$.
Then $h(J)\le 2b$. Indeed the degrees in $\alpha$ are at most
$d-1$ and the coefficient sums are at most $2^d\|H\|_1$.
With denominator the first, third and fifth powers of
$P'(\alpha)$ the numerators of $\beta,\gamma,\delta$ have degrees
at most $1,3,5$ in $J$ and coefficient sums at most $1,3,13$,
respectively. This follows by formal substitution in degrees one,
two and three. In the affine cases, solving two conjugate linear
equations for $u,v$ gives
$$
             h([1:u:v])\le 2h(J)+2b/d+\log 4\le5b .
$$
Take $u=v=0$ in estimates where the affine substitution is unused.
Put $t_p=\max(0,-v_p(u),-v_p(v))$. Thus $\sum_{p\mid10}t_p\log p\le5b$,
$D(z)$ is a local unit, and each displayed row $Y(k,z)$ is locally
integral and primitive. Its line $\lambda$ satisfies
$$
             h_2(\lambda)\le hL+14b .
$$
This follows by clearing a common denominator of $1,u,v$ before
taking products, using $|k|\le6z$.

In any locally unimodular basis adapted to the stated flags the
coordinate of $Y(k,z)$ at order $c_i$ has valuation at least
$$
                 c_i E-8a_p-4t_p .                            \tag{3}
$$
Indeed truncate the indicated expansions before that order. Every
retained vector lies in the earlier flag space. Up to degree three
the coefficient valuations are at least $-5a_p-2t_p$, and the
tail from index four onward costs at most $7a_p+2t_p$ beyond $4E$,
by the series estimate and $E>2a_p$. The inverse basis is integral.

In the first case the four Euclidean heights of the flag rows are
bounded by
$$
  2b/d+\log\sqrt3,\quad b/d+2b+\log 6,\quad
  b/d+6b+\log 12,\quad b/d+10b+\log 50 .
$$
Use the common denominators above and bound each sum of absolute
monomial coefficients. In the other cases the rows of the same
indices satisfy the same bounds (use $\log 3+ b/d$ for the short
third-order row). By exterior multiplication, each prefix height
is at most the sum of the individual heights. In the finite term
$\sum_v n_v S_v$ of Chen (2.3) a row of order $j$ costs its
height at most $c_{\max}-j$ times $L$, by summation by parts.
Substitution gives
$$
                    \sum_v n_v S_v\le 36 b L .                \tag{4}
$$

## One interval at one label

Let $C=\max c_i$, $I=[h/B,(C-h)/(C-B))$,
$q=\lceil2500 e b\rceil$. At the identity label put $q$ layers of
the rational line $\lambda$ on $I$ and none elsewhere. Define
$$
 R_I=\int_I\frac{du}{u^2},\qquad
 J_I=\int_I\left(\min(Bu,C+(B-C)u)-h\right)\frac{du}{u^2}.
$$
In all four rows the endpoint ratio is at most two,
$1/4\le R_I\le3/4$, and
$$
 J_I=B\log(B/h)-(C-B)\log((C-h)/(C-B))>1/32.                 \tag{5}
$$

For a rational row subspace of codimension $t$ its finite mass
is $(m(W)-Bt)L$, where $W$ is its annihilator. Indeed the rank
of a restricted flag prefix is its dimension minus its intersection
dimension with the row subspace. Thus (2) gives a deficit at least
$L/4$, and the mark mass $q R_I/e$ is smaller. To test stability on
all $F$-subspaces, subtract the allowed linear mass from the actual
mass. The result is supermodular by the intersection dimension
inequality and the nonnegative successive weight differences.
A positive maximum would have a unique largest maximizer, by
taking sums. Galois invariance would make it rational (use reduced
row echelon form), a contradiction.

At a weighted place choose an adapted basis simultaneously unimodular
above $p$, as in Chen §2.1. By (3) each of the $q$ pivots for the
locally primitive mark, in the actual frequency variable $u$, is
bounded below before the frequency discount by
$$
 E\log p\min(Bu,C+(B-C)u)-(8a_p+4t_p+q)\log p .
$$
Here the notation for $u$ denotes frequency, independently of the
affine coefficients. To see the jet loss, for a coefficient divisible
by $p^m$ expand $p^m$ using the Teichmüller lift of $p$ at that
frequency and the kernel element given by their difference.
Modulo the next power of the slot kernel, at layer $j<q$ each
surviving term retains at least $(m-j)_+$ bracket powers.
The coefficient lies in the second tensor factor on the component
for the chosen place. After the shifts take out a common bracket
at the minimum of the resulting valuations. It has nonzero evaluation,
so cancellation modulo the kernel successively through layer $j$
leaves the stated lower bound after division. This is the
[isolated pivot argument](a2-ray24-kummer.md#1-a-numerical-consequence-of-the-spectral-inequality)
in any rank. The frequency discount changes the measure to $du/u^2$.
At unweighted places all primitive pivots are nonnegative.

There are no scalar contacts since only one label is active and the
endpoint ratio is at most two. The log root discriminant satisfies
$\mathcal D_F\le\log(2R)+\log e\le 3db$. Indeed only primes
dividing $2R$ can ramify, and the different exponent at ramification
index $n$ is at most $n-1+n v_p(n)$, with $n\mid e$.
For the single active interval the form $A^*$ of Chen (2.5)
is at most $3q^2 R_I$. Use singleton classes and the envelope $q$
on $I$ at every label. The constant term of the diagonal coefficient
is negative, and the remaining part divided by $R_I$ is at most
$1+\log(\sup(I^{-1})/R_I)<3$. Only the identity piece has nonzero
centered order. The reflected terms with inactive pieces can
contribute when the envelope there is positive. Their sum is at most
$q^2 R_I/2$ by $x+y\ge2\inf(I^{-1})$ and $R_I\le\inf(I^{-1})$,
summing the conjugation probabilities. The diagonal bound including
the negative term leaves this allowance.

Apply (2.6) of Chen, divide by $q/e$ and use (3)–(5). The result is
$$
 (J_I-36eb/q)L
 \le R_I\big(14b+16db+20b+q\log10+q\mathcal D_F/2+3q\big).
$$
The left coefficient exceeds $.016$ and the right side is less
than $6000 e d b^2$. This contradicts the assumed failure of (1).

## Application and limitations

For the [quartic eliminant](a2-ray24-fibres.md#consequences-for-the-quartic-relation),
an irreducible degree-eight zero fibre is covered with
$b\le 25+2\log\|c\|_\infty$. Its splitting field before adjoining
$i$ has degree at most $64$. Over $\mathbb Q(\sqrt{-31})$ there
are two quadratic equations in $K^2$, then at most four further
square roots, and the two splitting extensions of the quadratics
have total degree at most four over that field. The product of
the four $K^2$ roots is a rational square, so three of the four
square roots suffice. Thus $e\le128$.

The bound is uniform in the coefficients but large. At degree eight
it does not bridge the [finite certificate](a2-ray24-gap.md#window-certificate)
even at coefficient one. A repeated zero factor needs a separate
argument. Most importantly the hypothesis $H(k,z)=0$ has not been
produced with small coefficients for a general solution.

The [exact checks](../checks/ray24/jet_flags.py) exercise the rank
tables, formal expansions, height constants and interval integrals.
They do not verify the spectral preprint.
