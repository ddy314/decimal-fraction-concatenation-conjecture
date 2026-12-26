# A power bound in every exceptional bidegree

We use the sufficiency direction of Theorem 2.1 and the local rules of
§3 of Wenxuan Chen, [*Spectral height inequalities in arbitrary rank*,
v1](https://hexagonmath.org/pdf/2612.02852v1#page=3), as a **conditional**
input. No effective exceptional set for surfaces is assumed.

Put $z=10^E$, $L=\log z$ and
$$
 F(K,Z)=(2639Z^2/4-31)K^2+3720Z^3K-(744/5)^2 Z^4 .
$$
Use coefficient sum norms. The following constants are effective
and depend only on the indicated degree. They are not claimed to
be small.

**Theorem.** Let $A,B\in\mathbb Z[K,Z]$ have total degrees at most
$d$, not both zero. At any integral point with $|k|\le6z$,
$|X|\le139z^2$,
$$
 \boxed{\quad X^2=F(k,z),\qquad A(k,z)+XB(k,z)=0
   \quad\Longrightarrow\quad
   L\le C_d\big(1+\log(\|A\|_1+\|B\|_1)\big).\quad}           \tag{1}
$$
In particular a single solution on the
[eleven-coefficient family](a2-ray24.md#quartic-sieve) requires
$\|c\|_1\ge e^{-1}z^{1/C_4}$. This includes the term $X C_1(k,z)$
and allows repeated roots and single Galois orbits on both end fibres.

At a legal solution use the [marked coordinates](a2-ray24.md#joint-count)
$x=X/k$, $y=z/k$, with $5z<k<6z$ and the two primitive pairs
$(X,k),(z,k)$. Let $P(T,Y)$ be primitive irreducible over $\mathbb Q$
with integer coefficients and $a=\deg_T P\ge1$. Then
$$
            P(x,y)=0\quad\Longrightarrow\quad
            L\le C'_a(1+\log\|P\|_1).                       \tag{2}
$$
There is **no dependence on the degree in $Y$**. Indeed the
[effective shape theorem](a2-ray24-spectra-both-shape.md)
already gives (2) unless $a=2m$ and $\deg P=\deg_Y P=4m$ with
that shape. In this case one may simply clear powers of $k$ in
$P(X/k,z/k)$ and reduce using $X^2=F(k,z)$. This gives a relation
of degree bounded in $a$ and norm at most a constant depending on
$a$ times $\|P\|_1$, after clearing bounded denominators. The
remainder is nonzero. Indeed $X/k,z/k$ are algebraically independent
on the surface since $k^2=100(x^2+31)/(y^2p(y))$ and $z=ky$,
where $p(Y)=65975+372000Y-2214144Y^2$. This proves (2) from (1).

The earlier [multiple-root construction](a2-ray24-ramified.md)
gives $L=O_d(b^2)$ for $b=1+\log(\|A\|_1+\|B\|_1)$. Its moving
Taylor coefficients have heights $O_d(b)$ and can generate a
field with log root discriminant $O_d(b)$. When these coefficients
occur in the finite flags, one needs jet order of size $b$ to pay
for the flag heights. The different term then costs another factor
of $b$. Here we put products of the coefficients in the **evaluated
point**. A finite sequence of quotients ensures that the flags have
bounded height independently of $b$. This allows a bounded order.
The quotient step is essential because the products need not be
linearly independent after specializing the coefficients.

## A fixed system of local subspaces

We first give the spectral step in a form that separates the two
height budgets. Use $T=10^n$, $l=\log T$, $\theta_p=\log p/\log10$
for $p=2,5$, and an auxiliary parameter $b\ge1$. All dimensions,
orders, field degrees and constants in $O(\ )$ are bounded effectively
in the fixed data of the step. A **fixed list** means a list selected
from a finite computable collection of algebraic lists, independently
of $b,l$. The field $E_0$ containing the evaluated data may vary,
with bounded degree and log root discriminant $O(b)$. Take it Galois
and totally imaginary. Use $\nu_v(p)=\log p$ and normalized local
degrees $n_v$.

Let $W$ be a column space of dimension $D$ with a specified basis.
Let $\lambda$ be a row over $E_0$ with log maximum norm at most
$N l+O(b)$ at each archimedean embedding and total finite
denominator cost $O(b)$. The latter is the sum of the normalized
positive parts of the negatives of its minimum entry valuations.
For each $v\mid p$, $p=2,5$, let
$$
 0=J_{v,0}\subseteq J_{v,1}\subseteq\cdots\subseteq J_{v,c}
               \subseteq J_{v,c+1}=W^*
$$
be a fixed list of row spaces defined over $E_0$. Suppose
for $1\le j\le c$ that
$$
 \lambda\in J_{v,j}(\mathbb C_p)
       +\{u:\min_i\nu_v(u_i)\ge j n\log p-O(b)\}.             \tag{3}
$$
These conditions persist at every extension of the indicated
place. Define for a nonzero algebraic subspace $U\subset W$
$$
 m(U)=\sum_{p\mid10}\theta_p\sum_{v\mid p}n_v
               \sum_{j=1}^{c}\dim(U\cap J_{v,j}^{\perp}).
$$

**Fixed-list lemma.** Suppose $m(W)/D\ge N+\epsilon$ with
$\epsilon>0$ fixed. Then either $l=O(b)$ or $\lambda$ annihilates
a nonzero column from a fixed list. In fact the column can be
chosen before testing its value at $\lambda$.

To prove the lemma, maximize $m(U)/\dim U$ and choose a maximizer of
least dimension $s$. This uses only intersection dimensions with
fixed subspaces and the sums of local degrees attached to the
various fixed flags. These degrees have bounded denominators,
so only finitely many rational tables are possible. The slopes
can be ordered by comparing integer powers of 2 and 5 after clearing
denominators. A prescribed table of intersection dimensions is a
constructible rank condition on a basis, decidable over the
algebraic closure, with an algebraic sample point when nonempty.
See the [bounded constructions](a2-ray24-ramified.md#bounded-constructions)
for an elementary elimination procedure. We can thus prescribe
a basis of $U$ from a fixed list. Every proper nonzero subspace
of $U$ has strictly smaller slope, with effective positive separation.
This choice is over $\overline{\mathbb Q}$, even when the original
subspaces were rational.

Adjoin all the fixed coefficients needed to $E_0$, taking a Galois
closure $E'$ of degree $e$. This retains bounded degree and log
root discriminant $O(b)$ in our application, where $E_0$ is
generated by a bounded list of bounded-degree elements of height
$O(b)$ and their conjugates. More generally one can use the same
local different bound, since adjoining a fixed Galois field adds
ramification only at a fixed set. If the restriction $\lambda_U$
in the chosen basis is zero we have the asserted column. Assume
it is nonzero. Project the row spaces $J_{v,j}$ to $U^*$. In a
basis adapted to these images let the increasing orders
$c_{v,i}$ count the number of proper stages $j=1,\ldots,c$
before the $i$-th direction appears. Thus precisely the first
$\dim(J_{v,j}|_U)$ orders are $<j$. Write $B_v$ for the mean.
Then
$$
       \sum_{p\mid10}\theta_p\sum_{v\mid p} n_v B_v
                 =m(U)/s\ge N+\epsilon .
$$
Use finite flag weights $(B_v-c_{v,i})n\log p$, zero elsewhere.
Only the prefixes at jumps matter, so the heights in the flag
cost are bounded independently of $b,l$. For a proper nonzero row
space in $U^*$ with annihilator $U'\subset U$ of dimension $h$,
the finite mass is
$$
                   l\big(m(U')-h\,m(U)/s\big).
$$
Indeed restricting each prefix to $U'$ subtracts the dimension
of its intersection with that row space. Summing over $j$ gives
the formula. Thus these masses are at most $-\eta l$ for some
fixed effective $\eta>0$ if $s>1$.

At the identity label alone, use $q$ layers of the line
$\lambda_U$ on $I=[1-\tau,1+\tau)$, where
$\tau=\min(1/8,\epsilon/(4(c+1)))$.
Put $R_I=\int_I du/u^2$. This adds at most $qR_I/e$ to a
subspace mass and preserves stability when $\eta l\ge qR_I/e$.
For $s=1$ there is no stability condition on proper nonzero
subspaces. One can also handle $s=1$ directly by the product
formula on the nonzero entry using (3). For $s>1$ use Euclidean
metrics, singleton classes and the envelope $q$ on $I$ at all labels.

Write $g_v$ for the minimum valuation of $\lambda_U$ before
primitive normalization. Its line height is at most
$$
                Nl+O(b)-\sum_{v\mid10}n_v g_v .
$$
In an adapted basis unimodular at $v$, the coordinate of order
$c_{v,i}$ has valuation at least $c_{v,i}n\log p-O(b)$ by
(3) and the fixed basis change to $U$. At order zero this
follows from the denominator bound and the bounded degree.
The [isolated pivot calculation](a2-ray24-jets.md#one-interval-at-one-label)
gives for each primitive layer at actual frequency $u\in I$,
before the frequency discount, the lower bound
$$
 \begin{aligned}
 n\log p\,\min_i\big(c_{v,i}+u(B_v-c_{v,i})\big)-g_v-O(b+q)
   &\ge n\log p\,(B_v-\epsilon/4)-g_v-O(b+q).
 \end{aligned}
$$
In detail, an integral entry of valuation $h\log p$ contains
$p^{\lfloor h\rfloor}$ in the local coefficient factor. Expanding
this using the bracket for $p$ and the kernel parameter retains
at least $(\lfloor h\rfloor-j)_+$ brackets through layer $j$.
After shifting one takes out a common bracket. Its evaluation is
nonzero, so division on the preceding kernel preserves the bound.
At unweighted places primitive pivots are nonnegative. The
frequency discount transfers the measure to $du/u^2$.

There are no scalar contacts, since just one label is active
and the ratio of the endpoints is below two. The archimedean
term is $O(q^2)$ and the different costs $O(q^2 b)$, whereas
the finite flag term is at most $C l$ with **fixed** $C$.
Applying Chen (2.6), dividing by $qR_I/e$ and cancelling the
$g_v$ terms gives
$$
       (3\epsilon/4)l\le \frac{e C}{qR_I}l+O(q b).             \tag{4}
$$
Choose a fixed integer $q$ large enough that the first coefficient
on the right is at most $\epsilon/4$, using the degree bound for
$e$. A failure of the stability check then gives $l=O(1)$
directly. Otherwise (4) gives $l=O(b)$, proving the lemma.

## Moving Taylor coefficients

Here is the construction that keeps the lists fixed. Let $a_0$ be
a positive integer and put
$$
 N=3a_0-1,\qquad r=6a_0,\qquad c=r-1,\qquad
 \mathcal B=\{Y^i t^h:0\le i\le2,\ 0\le h\le N-i a_0\}.
$$
This set has $r$ members. Suppose $y_0$ is an integer satisfying
$\log\max(1,|y_0|)\le a_0 l+O(b)$. At each $v\mid p$, $p=2,5$,
assume
$$
      \nu_v(y_0-f_v(T))\ge r n\log p-O(b),                   \tag{5}
$$
where the $f_v$ are polynomials of bounded degree with coefficients
of bounded degree and joint affine height $O(b)$. All data lie
in $E_0$ as above. The number of places and hence the total
number of coefficients is bounded. When enlarging the field below, retain
these same coefficient indices at all extending places. For the
rest of this construction
the fixed parameters include $a_0$ and these bounds.

**Moving-coefficient lemma.** Under (5), either $l=O(b)$ or there
is a nonzero integral polynomial $Q(Y,t)$ supported on $\mathcal B$
with $\log\|Q\|_1=O(b)$ and $Q(y_0,T)=0$.

Use $M$ formal variables $\mathbf u$ for the entire list of
coefficients of the $f_v$, whose actual values will be denoted
by $\boldsymbol\alpha$. One may keep only the terms below
degree $r$ in each $f_v$. Terms discarded in (5) have valuation
at least $r n\log p-O(b)$. Denote the formal polynomials by
$\mathfrak f_v$. All coefficients in $t$ of the substituted
members of $\mathcal B$ have $\mathbf u$-degree at most two.

Choose an integer $J$ so large that
$$
                  (1+1/(2r))^J>\binom{M+2J}{M}.
$$
Let $\mathcal P$ be the space of polynomials in $\mathbf u$ of
degree at most $2J$, over $\overline{\mathbb Q}$. Maintain a
subspace $D_0\subset\mathcal P$ of relations vanishing at
$\boldsymbol\alpha$, initially zero. Its basis will always be
from a fixed list. Use **linear** quotients only. No closure of
$D_0$ under multiplication is required.

Write $h_i$ for the dimension in $\mathcal P/D_0$ of the image
of the monomials of degrees at most $i$. Since $h_0=1$, some
even $i\le2J-2$ satisfies
$$
                   h_{i+2}\le(1+1/(2r))h_i .                 \tag{6}
$$
Choose nested monomial bases $\mathcal M_i,\mathcal M_{i+2}$
for these two images. Adjoin the fixed constants defining $D_0$ to
the field before computing the row spaces. The relations hold as
algebraic equalities and persist at every extension of a place.
On the column space $W$ with formal basis
$\mathcal M_i\mathcal B$, use the evaluated row
$$
             \lambda=(m(\boldsymbol\alpha)P(y_0,T))
                              _{m\in\mathcal M_i,\ P\in\mathcal B}.
$$
It has the archimedean and denominator bounds of the fixed-list
lemma, since all exponents are bounded and $y_0,T$ are integral.

At a given place, substitute $Y=\mathfrak f_v(t)$ in each
$mP$ and reduce each resulting coefficient of $t$ **after the
multiplication** in the linear quotient, using $\mathcal M_{i+2}$.
This gives row vectors $R_{v,j,m'}$ with fixed entries, indexed
by the power $j$ of $t$ and $m'\in\mathcal M_{i+2}$. Use
$$
           J_{v,j}=\langle R_{v,h,m'}:h<j,\ m'\in\mathcal M_{i+2}\rangle
                    \qquad(1\le j\le r-1).
$$
Evaluating a reduced polynomial at $\boldsymbol\alpha$ gives
exactly its original value. Thus modulo errors of valuation
$\ge jn\log p-O(b)$ the row $\lambda$ is
$$
               \sum_{h<j,\ m'} T^h m'(\boldsymbol\alpha) R_{v,h,m'} .
$$
Indeed (5) permits replacing $y_0$ by $f_v(T)$, also in the
squared term, and all omitted coefficients have local valuations
$\ge-O(b)$ by the bounded degrees and heights. This proves (3).
We have $\dim J_{v,j}\le j h_{i+2}$, hence
$$
 \begin{aligned}
 \frac{m(W)}{\dim W}
  &\ge (r-1)-\frac{h_{i+2}}{r h_i}\frac{r(r-1)}2\\
  &\ge \frac{r-1}2-\frac{r-1}{4r}
    =N+\frac14+\frac1{4r}.                                  \tag{7}
 \end{aligned}
$$

Apply the fixed-list lemma with $\epsilon=1/4$. If $l$ is not
already bounded by a constant times $b$, we get a nonzero fixed
column annihilated by $\lambda$. It is a formal polynomial
$$
                      \sum_{P\in\mathcal B} d_P(\mathbf u)P(Y,t)
$$
with the $d_P$ in the span of $\mathcal M_i$. If every
$d_P(\boldsymbol\alpha)$ is zero, append one nonzero $d_P$
to $D_0$ and restart at (6). The new relation is independent of
$D_0$ by the monomial basis choice. In particular this restart
is possible fewer than $\dim\mathcal P$ times. If a coefficient
survives, specialization gives a nonzero relation of height
$O(b)$ over a bounded-degree field. Normalize one coefficient to
one and take the mean of the Galois conjugates. Since $y_0,T$
are rational the relation still holds, and its normalized
coefficient stays one. Clearing denominators proves the lemma.

To make the uniformity precise, the initial list consists of
$D_0=0$ and the finitely many possible place tables, with the
polynomial indices and formal coefficient indices fixed. At any
node the degree in (6), the bases and reductions can be chosen by
fixed pivot rules. The fixed-list lemma selects one prescribed
column at that node. Its finitely many nonzero coefficient
polynomials give all possible children. Only the decision to
restart and the choice among these children involve the values
$\boldsymbol\alpha$. The depth bound is independent of all these
values. This gives a finite computable tree, so its maximum
constant is effective and independent of $b,l$. Extending the
field to include the needed constants simply repeats each local
condition with the same total normalized degree. In particular
we have not assumed a height bound for a basis of **all**
relations among the specialized coefficients.

## Application on the ray

Use the [monic projection and power substitution](a2-ray24-ramified.md#a-monic-equation-with-no-real-branch-at-zero)
with $b=1+\log(\|A\|_1+\|B\|_1)$. We recall the details needed
for the uniformity of (1).

* Eliminate $X$ by $A^2-FB^2$, clear constant denominators and
  use its leading $K$-coefficient $a(Z)$. Outside $L=O_d(b)$
  this coefficient is nonzero at $z$. Project the finitely many
  pairs above the generic $Z$ by $a(Z)(K+c_0 X)$ for a bounded
  separating positive integer $c_0$. The monic squarefree product
  of the resulting linear equations is $H(Y,Z)$. It has bounded
  degrees and log coefficient heights $O_d(b)$. The rescaling
  makes both coordinates integral over $\mathbb Q[Z]$ and the
  projection contains $y_0=a(z)(k+c_0 X)$ at $z$. For small
  positive real $Z$ there is no real projected point, since
  $F(K,Z)<0$ for real $K$ and separation persists off finitely
  many values.
* With $D=\deg_Y H$ and $\ell=D!$, write $E=n\ell+j$,
  $0\le j<\ell$. We may assume $n\ge1$. Take an irreducible
  rational factor $C(Y,t)$ of $H(Y,10^j t^\ell)$ through
  $(y_0,T)$. It is monic after normalization and has $Y$-degree
  at least two by the real test. The growth bound on $k,X$ gives
  $\log\max(1,|y_0|)\le a_0 l+O_d(b)$ for a positive integer
  $a_0$ bounded in $d$.
* The [truncated branch construction](a2-ray24-ramified.md#removing-ramification-before-taking-jets)
  at zero gives (5) with $r=6a_0$. Namely the power substitution
  clears all Puiseux denominators. Factor the monic polynomial
  modulo $t^{rD+1}$ into linear factors with polynomial branches
  of degrees below $rD+1$. The coefficient equations have bounded
  size, so there is a solution of bounded degree and log height
  $O_d(b)$. The product at the point has order at least
  $(rD+1)n\log p-O_d(b)$, so one of the $D$ factors suffices at
  each place. The normal closure of these coefficients with $i$
  adjoined has bounded degree and log root discriminant $O_d(b)$
  by the minimal polynomial and different bounds.

When $\deg_Y C\ge3$, the polynomial $Q$ from the moving-coefficient
lemma has smaller $Y$-degree than $C$. The nonzero
$\mathrm{Res}_Y(C,Q)$ vanishes at $T$, has bounded degree
and log norm $O_d(b)$ after clearing denominators, and hence gives
$l=O_d(b)$. When $\deg_Y C=2$, the
[quadratic-factor argument](a2-ray24-ramified.md#quadratic-factors-after-the-substitution)
already gives $l=O_d(b)$. Its two square roots from a sign-changing
discriminant give an element of bounded finite denominator height
and a sixth-root test with fixed targets, so that no factor of $b$
is needed in the jet order there either. Since $L=\ell l+j\log10$,
this proves (1).

The [exact checks](../checks/ray24/spectra_agent_shape_power.py)
exercise the quotient and specialization, including a restart in
which multiplying a relation by a variable leaves the relation
space. They also check the rank and margin formulas. The proof
uses no numerical cutoff on $m$. It still requires a second
relation. The [contact test](a2-ray24-spectra-shape-contact.md) can force one
from an additional local approximation. No such relation of sufficiently
small height has been forced for a general solution.
