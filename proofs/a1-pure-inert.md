# A1. The odd part of a pure divisor and two local norm tests

<a id="result"></a>

## 1. Consequences

Use the [pure equal-prefix notation](a1-pure-norm.md#result).
Here $j$ is prime to 10, $j h_0=1+10^{e+1}$, and
$L=e+\mathrm{digits}(j)$. The following assertions about
arbitrary lifts assume [the height inequality (V)](window-torus.md#scope).

* There is an absolute $\epsilon>0$ such that, outside a finite set,
  $$
    \boxed{\log_{10}h_0\ge\epsilon e,\qquad L\le(2-\epsilon)e .} \tag{1}
  $$
  In particular a bounded cofactor gives only finitely many lifts
  at **all** $g,k$. For $\delta>g$ this separates $\delta/e$
  from 1 even when $g$ moves.
  This is the [full-degree divisor exclusion](a1-pure-norm.md#cofactor).
* In the [one-variable reduction](a1-pure-torus.md#rank) write
  $\ell,\gamma,\kappa$ for the limits of $L/e,g/e,k/e$.
  Suppose $q=\gcd(a,d)$ in Section 2 is odd. This holds in
  particular for **even $e$** or **odd $d$**. Then the reduced
  denominator of $\ell$ is odd. For the displacements
  $$
    Y=g-\gamma(e+1),\qquad Z_0=k-\kappa(e+1),\qquad
    R=L-\ell(e+1)
  $$
  of size $o(e)$ on the polynomial identities, $R$ is an integer
  and
  $$
   \boxed{\begin{gathered}
      Y<0\quad\text{or}\quad Z_0>0,\\
      R<2+2\max(0,Y,-Z_0),\\
      Y\le0,\ Z_0>0\quad\Longrightarrow\quad R=1,\qquad
      \delta>g\quad\Longrightarrow\quad Y<0 .
   \end{gathered}} \tag{2}
  $$
  These are assertions on a set in the chosen ultrafilter.
  On a fixed ray in the range of
  [the homogeneous argument](a1-pure-rays.md#result) with
  prescribed divisor polynomial, $\ell=2$ or failure of (2)
  under the oddness hypothesis gives finiteness **unconditionally**.

The new steps below are independent of (V) once the rational
polynomial identities are available. In particular they concern
the norm as a function of the parameter, even at places very
different from the original decimal argument. We obtain no
explicit cutoff.

<a id="factor"></a>

## 2. Normalizing the binomial

We work at individual rational specializations of
[the polynomial data](a1-pure-norm.md#norm). Denote the
variable by $s$ and its decimal argument by $10^b$. Use
$$
 \begin{gathered}
 M=10^a s^d,\quad G=10^{g-bf}s^f,\quad Z=10^{k-bp}s^p,\quad
 W=10^{L-bl}s^l,\quad Q=1+M,\quad B=MGZ,\\
 a=e+1-bd,\qquad \ell=l/d,\quad \gamma=f/d,\quad
 \kappa=p/d,\qquad 2f\ge l .
 \end{gathered}
$$
In particular $d,f,p>0$. Write $j(s)=j_0 J(s)$,
where $j_0>0$ and $J(0)=1$. We use the facts
$$
 \begin{gathered}
 J\mid Q,\quad \deg J=l-d,\quad
  v_2(j_0)=0,\quad \ell<2,\\
 \Delta=1+B^2-G^2Q^2-2G^2Q j_0 J/W
             \quad\text{is a sum of two squares in }\mathbb Q(s).
 \end{gathered} \tag{3}
$$
These follow from [the balanced-point comparison](a1-pure-norm.md#comparison).
The integer value $j(10^b)$ is denoted simply by $j$.

Put $q=\gcd(a,d)$, $D=d/q$, $A=a/q$ and $T=10^A s^D$.
Assume $q$ odd from now on. Since $q$ divides $e+1$, even
$e$ suffices. Then
$$
 Q=1+T^q,\qquad J=J_*(T),\qquad Q/J=H_*(T),\qquad
 J_*,H_*\in\mathbb Z[T] . \tag{4}
$$
To see this, work over an unramified extension of $\mathbb Q_2$
containing all $q$-th roots of $-1$. Such an extension exists
since $q$ is odd, by lifting the simple roots over a finite
residue field. For each of these roots $\zeta$,
$10^A s^D-\zeta$ is irreducible there. Each root has valuation
$-A/D$ in lowest terms, so adjoining it requires ramification
index at least $D$. Thus $J$ with its constant term one is a
product of whole factors normalized at zero. It is a polynomial
in $T$ with rational coefficients, and those coefficients are
algebraic integers since the corresponding roots in $T$ are
roots of unity. The same reasoning applies to the cofactor.

In particular $l-d=D\deg J_*$, so $\ell=1+\deg J_*/q$
and $R\in\mathbb Z$. Both factors in (4) have constant term
one and leading coefficient one. They are coprime modulo 2
and have simple roots there.

### Odd inert primes

For every prime $p_0\equiv3\bmod4$ with $`v_{p_0}(j_0)<0`$,
$$
                  v_{p_0}(j_0)\quad\text{is even}. \tag{5}
$$
Indeed use a small positive irrational weight on $s$, with
coefficient valuation $`v_{p_0}`$. The last term of (3) has
strictly least weight, with $QJ$ contributing its constant
term. All other coefficients are integral at $p_0$.
As $p_0$ is inert in $\mathbb Q(\mathrm i)$, the unique leading
coefficient of a rational function norm for an irrational
weight has even $p_0$-valuation. This is the
[odd-prime argument for norms](dd-odd-descent.md#inert).
It gives (5).

Write $j_0=m_0/n_0$ in lowest positive terms. Both integers
are odd. By (5), $n_0\equiv1\bmod4$, so $m_0\equiv j_0\bmod4$.
Also
$$
 n_0\mid J_*(10^{(e+1)/q}),\qquad
 m_0\mid H_*(10^{(e+1)/q})
$$
by integrality of $j,h_0$. We already know $H_*$ is nonconstant
from $\ell<2$. This remains true without assuming a residue
for $j_0$ modulo 4.
Otherwise a sequence with $\log h_0=o(e)$ would have a
subsequence with limiting ratios as in (3) and $\ell=2$.
Here $`\log_{10}h_0=2e-L+O(1)`$, so one may decrease the
constant in (1) to obtain both conclusions.

<a id="angular"></a>

## 3. A local obstruction at a simple root

Normalize $v_2(2)=1$. Let $K$ be a finite unramified
extension of $\mathbb Q_2$. Suppose $z$ generates a finite
extension $L'/K$ of degree $D$ and
$$
 v_2(z)=-A/D,\quad (A,D)=1,\qquad
 v_2(10^A z^D-\zeta)\ge1 \tag{6}
$$
for a unit $\zeta\in K$. Then
$\mathrm i=\sqrt{-1}$ **does not belong to $L'$**.

Indeed the ramification index is $D$ and the residue field
is unchanged, by the valuation of $z$. If $D$ is odd,
the valuation $1/2$ of $\mathrm i-1$ is impossible.
Otherwise take integers $u,v$ with $-Au+Dv=1$.
The element $\pi=2^v z^u$ has valuation $1/D$ and
$$
 \pi^D/2=(2^A z^D)^u\equiv (5^{-A}\zeta)^u
                      \pmod {2\mathcal O_{L'}} .
$$
Suppose $x=\mathrm i-1\in L'$. Then $x^2+2x+2=0$
and $v_2(x)=1/2$. Write
$$
 x=\sum_{j=D/2}^{D-1} a_j\pi^j+O(2),
$$
using representatives $a_j\in\mathcal O_K$ of the residue
field, with $`a_{D/2}`$ a unit. The error has valuation at
least one. In $1+x+x^2/2=0$ all mixed products of two
displayed terms from the square have valuation at least one
after division by two, and the omitted terms cause no error
modulo 2. Reducing gives
$$
 1+\sum_{j=D/2}^{D-1}\bar a_j\pi^j
    +c\sum_{j=D/2}^{D-1}\bar a_j^2\pi^{2j-D}=0
           \quad\bmod 2 ,
$$
where $c$ is the nonzero residue of $(5^{-A}\zeta)^u$.
The powers from 0 through $D-1$ are independent over the
residue field modulo 2, by their distinct valuations.
Thus each nonzero $\bar a_j$ requires a nonzero
$`\bar a_{(j+D)/2}`$ with integral index. The largest such $j$
makes this impossible. This proves the obstruction, including
when $D$ is arbitrarily divisible by two.

### Finding the extension

At weight $-a/d=-A/D$ on $s$, the weights of $M,G,Z,W$
are $0,Y,Z_0,R$. We claim that
$$
       \min(R-1,\ R-1-2Y,\ R-1+2Z_0)<1 . \tag{7}
$$
Suppose all three numbers are at least one. Divide $\Delta$
by $-2G^2j_0/W$. The result is
$$
                QJ+\mathcal E(s), \tag{8}
$$
where every term of the Laurent polynomial $\mathcal E$
has weight at least one. This follows by taking, in order,
the contributions of $-G^2Q^2,1,B^2$ and using that $j_0$
is a dyadic unit.

Take $K$ as in the proof of (4), and choose a root $\zeta$
of $H_*$ in $K$. This uses the nonconstant cofactor just
proved. There are exactly $D$ roots of (8), counted with
multiplicity, satisfying
$$
      v_2(s)=-A/D,\qquad 10^A s^D\equiv\zeta
                           \pmod{\mathfrak m} \tag{9}
$$
in an algebraic closure with maximal ideal $\mathfrak m$.
For clarity, scale $s=\sigma t$ with $10^A\sigma^D=1$,
and clear negative powers by a power of $t$. The resulting
polynomial is integral with nonzero reduction. The part
of its reduction with $\bar t^D=\bar\zeta$ has degree
$D$ with multiplicities since the root of $QJ$ in the
variable $T$ is simple modulo 2. To count lifts, factor
over the algebraic closure and normalize each linear factor
to have a unit coefficient and integral coefficients.
The scalar remaining is a unit since the reduction is
nonzero. Roots of negative valuation then give constant
factors in reduction, and every unit root reduces to the
corresponding nonzero root with multiplicity. This gives (9)
even when the reduced roots in $t$ are multiple.

The cluster (9) is stable over $K$. Each member has degree
at least $D$ by its valuation. Hence it is one orbit of
$D$ **simple** roots. Moreover (8) implies
$v_2(10^A s^D-\zeta)\ge1$ there, since the other factors
of $QJ$ are units by (4). For any member $s=z$, condition
(6) holds with $L'=K(z)$.

On the other hand (3) requires $\mathrm i\in K(z)$.
Indeed if the residue field $K(z)$ at the corresponding
irreducible polynomial of $K[s]$ did not contain $\mathrm i$,
a sum of two squares in $K(s)$ would have even order there.
Factor out the smaller order in the two summands before
squaring and reduce to see this. The root of $\Delta$ is
simple since the scaling factor used in (8) has no zero
or pole there. This contradicts (6) and proves (7).

<a id="signs"></a>

## 4. Displacement signs

Let $\lambda$ vary over real dyadic weights of $M$.
In terms of $\lambda$ the weights of $G,Z,W$ are
$Y+\gamma\lambda,Z_0+\kappa\lambda,R+\ell\lambda$.
The limiting weights from irrational perturbations for
the four terms of $\Delta$ in (3) are $0,B_*,A_*,C_*$,
where
$$
 \begin{aligned}
 B_*&=2(Y+Z_0+(1+\gamma+\kappa)\lambda),\\
 A_*&=2(Y+\gamma\lambda+\min(0,\lambda)),\\
 C_*&=1+2Y-R+(2\gamma-\ell)\lambda+\ell\min(0,\lambda).
 \end{aligned}
$$
By the [sphere comparison](a1-pure-norm.md#comparison),
$$
 A_*<\min(0,B_*)\quad\Longrightarrow\quad C_*<A_*+1 . \tag{10}
$$
The left side holds at the weight with $B_*=0$ by the real
argument there. Thus $Y\ge0,Z_0\le0$ is impossible.
For $\lambda\ge0$ we would have $A_*\ge0$, and for
$\lambda<0$ we would have $A_*>B_*$.

If $Y\le0$ and $Z_0>0$, the left side of (10) holds
at all small **negative** $\lambda$. Consequently
$R>-2\lambda>0$. Integrality gives $R\ge1$, while (7)
gives $R<2$. Finally for $\delta>g$, we have $L=2\delta$
and $2\gamma=\ell$ in the reduction. Thus
$R-1-2Y=2(\delta-g)-1\ge1$. If $Y\ge0$ then $Z_0>0$
as proved above, violating (7) once more.
This gives all of (2).
