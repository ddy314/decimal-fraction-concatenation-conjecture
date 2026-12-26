# A1. Fixed polynomial families on the ordinary JS boundaries

<a id="result"></a>

## 1. Statement

Assume [(V)](window-torus.md#scope). In both ranges of the
[fixed plane curve theorem](a1-js-polynomial.md#result),

* the first contact wall with $n_3\le2g$, and
* the first curvature shell with $b_2=10^\nu$ and
  $v_2(b_1),v_5(b_1)<\nu$,

all lifts outside a finite set come from **finitely many fixed
families**. In each family the lengths and $g,k,r,s,\nu$ are
affine functions with integer coefficients of an integer $q$
on an arithmetic progression, and all six blocks are ordinary
polynomials in $10^q$ with fixed rational coefficients.

The list and exceptional set are ineffective. A nonempty infinite
family would still have to be ruled out. The result excludes
unbounded deviations from rays, even of sublinear size. In
particular in the [ordinary table](a1-contact-windows.md#regular)
the difference $d_2-d_5$ is bounded and so is $v_2(b_1)-v_5(b_1)$.

We work along an arbitrary unbounded sequence using subsequences
and the [small field](window-torus.md#scale) as in the plane
curve theorem. The proof has three steps.

1. A polynomial which would have to be a square at the primes in
   the numerator of the curve parameter cannot be a square.
2. A second use of the height inequality on the offsets fixes
   all the length powers.
3. For fixed parameters two solutions with the same pole signs
   and the same branch at zero coincide by the inner product
   on the sphere.

<a id="setup"></a>

## 2. A single polynomial variable

Use $n=n_3$, $b=b_1$, $x=a_1$, $y=a_2$, $z=a_3$ and
$$
 \begin{gathered}
 H=10^h,\quad h=2k+r,\quad G=10^g,\quad
 Z=10^k,\quad E=10^\nu,\quad T=10^n,\quad L=10EGZ,\\
 U=1-b/H,\quad V=b_3/(EGT),\quad P=10b+1,\qquad
 \lambda=EZ/H .
 \end{gathered} \tag{1}
$$
Recall $m_3=g+n$, $EV=u\in[1/10,1)$ and
$v_p(V)=-a_p$ for $p=2,5$. We use the
[regular wall](a1-wall-curve.md#fibre) and
[curvature](a1-curvature.md#ordinary) arguments through the
[fixed plane curve theorem](a1-js-polynomial.md#result).
In particular $V=j/X$ with $X=2^{a_2}5^{a_5}$,
$\min a_p=n$, $\max a_p\le2g$, $a_2-a_5=o(g)$,
and $\mathcal K$ can be fixed.

Let $S$ be a **growing** decimal power in the divided rank-one
torus. Write $[M]$ for the exponent of the monomial $M$
in $S$, and use the letters
$$
      p=[G],\quad k'=[Z],\quad r'=[10^r],\quad h'=[H],
           \quad e=[E],\quad n'=[T].
$$
These are fixed integers. The monomial coefficients are powers
of 10 of logarithmic height $o(g)$, allowed to move for now.
We can take $G=G_0 S^p$ with $G_0$ fixed by replacing $S$ by
$10^{\lfloor g/p\rfloor}$ and fixing the residue of $g$.
Only a small decimal factor changes. By the wall bounds and
[the curvature bounds](a1-curvature.md#result),
$$
 \begin{gathered}
  2p/3\le k'<p,\qquad
  0<p-k'\le r'\le 2k'-p<p,\qquad
  h'=2k'+r',\qquad p\le e\le n'\le2p.
 \end{gathered} \tag{2}
$$
On the wall the strict gap $k'<p$ follows from $g\ll r$.
The plane curve theorem gives fixed polynomials $F_1,F_2$
over $\mathbb Q$ and a monomial
$$
         t=t_0 S^{-d},\quad d>0,\quad t_0>0,\qquad
         U=F_1(t),\qquad V=F_2(t) . \tag{3}
$$
Here $t_0$ is small in height on scale $g$. If $l$ and $D$
denote the order at zero and the degree of $F_2$, respectively,
then $dl=e$, $dD=n'$. We have $F_i(0)=0$ and on the whole
positive axis $1-F_1,F_2\ge0$.

The blocks $b,x,y,z$ are polynomials in $S$ over the small
field. Indeed all are Laurent polynomials, and negative
exponents would contradict integrality at 2 by the unique
lowest term. In particular
$$
 \begin{gathered}
    \deg b=h',\quad \operatorname{ord}_0 b=i'\le r',\qquad
    J=TV\in F[S],\quad J(0)\ne0,\quad \deg J=n'-e,\\
    \deg z=n',\quad y(0)z(0)\ne0,\qquad
                \gcd(b,x)=\gcd(J,z)=1 .
 \end{gathered} \tag{4}
$$
Use $w=H-b\le10^r/2$ for the order bound, and that both
$y,z$ are dyadic units. For the coprimalities use
[the width argument](window-torus.md#division) on factors
away from $S=0$. A common factor would give an exponentially
large common divisor away from 2 and 5, since $b_3=EGJ$.
At $S=0$, if $b$ vanishes, then $v_2(b)$ grows proportionally
to $g$ and $x$ is a dyadic unit. This proves (4).

### Word, sphere and scale

The following identities hold over the function field:
$$
 \begin{gathered}
 X_1=EGx/b,\quad X_2=Gy,\quad X_3=z/J,\qquad
 \rho^2=X_1^2+X_2^2+X_3^2,\\
 (P+V)\rho=10bZ X_1+G^{-1}X_2+V X_3=Lx+y+V X_3,\\
 \lambda x-y=M,\qquad
 M=10^s(C-W),\qquad
 W=Z^2U,\quad C=\tfrac12+10^{-r-1}(1-G^{-1})+
                       \mathcal K10^{-N}.
 \end{gathered} \tag{5}
$$
Use the [affine relation](a1-js-torus.md#conic).
Here $M$ is a nonzero Laurent polynomial by $C>W$ at
the actual points. It may have a pole at zero if $s<N$. At infinity its degree is at most
$[10^s]=e+p-k'$ since $W$ is bounded at infinity.
[JS3](a1.md#a1-04) gives the other leading estimates
$$
 \frac bH=1+O(S^{-2k'}),\qquad
 \frac{x}{10GH}=1+O(S^{-2k'}),\qquad
 \frac yL=1+O(S^{-2k'}). \tag{6}
$$
Here and below estimates at the two ends are algebraic
orders of rational functions. For (6), distinct exponents
of $S$ have distinct limiting sizes on the original sequence.
All the polynomial identities and nonvanishing conditions
can be specialized to rational data along the ultrafilter.

<a id="square"></a>

## 3. The numerator of the parameter

We show that the rational number $t$ in (3) has bounded
height away from 2 and 5, including its **numerator**. Its
denominators there are bounded at once from $F_2(t)=j/X$.
After multiplying $t$ by a fixed positive integer, the
polynomial equation gives integrality outside 2 and 5 by
the leading term test.

### A square obstruction over any field of characteristic zero

Let $H,G,Z$ be monomials in $S$ of degrees $h',p,k'$ with
arbitrary nonzero coefficients. In the ranges (2) the
Laurent polynomial
$$
 \begin{aligned}
  \Phi
  &=(10H+1)^2+Z^2(1-G^{-1})(20H+1+G^{-1})\\
  &=(10H+1)^2+20HZ^2(1-G^{-1})+Z^2-Z^2/G^2
 \end{aligned} \tag{7}
$$
is not a square over the algebraic closure of the coefficient
field, even up to a nonzero constant. The same holds outside
a finite set of positive characteristics depending only on
the degrees.

Indeed a square root in the rational function field would
be a Laurent polynomial. Put $a=p-k'>0$. At infinity choose
the leading sign $10H$. The next two terms are
$$
                       Z^2,\qquad -Z^4/(20H)
$$
of degrees $2k'$ and $2k'-r'$. This follows by squaring
successively, since $0<r'<p$ and $h'<4k'$. In particular
there is no term of degree strictly between $2k'$ and $h'$.

At zero choose a square root of $-1$ in the algebraic closure.
Through degree $2k'+a$ the expansion, up to sign, is
$$
               \sqrt{-1}\,\frac ZG
                    \left(\sqrt{1-G^2/Z^2}-G^2/2\right). \tag{8}
$$
Indeed dividing by $-Z^2/G^2$ puts the first two corrections
at degrees $2a$ and $2p$. The terms involving $H$ enter
strictly later, since $h'>2k'$ and $h'>p$.
Below degree $2k'+a$ only odd multiples of $a$ can occur.
Hence $2k'$ must be an odd multiple of $a$. Then $2k'+a$
is an even multiple, so only the term $-G^2/2$ in (8)
contributes there. This forces $r'=a$, since $r'\ge a$
and the interval above $2k'$ is empty of terms up to $h'$.
But now $2k'-r'$ is an even multiple of $a$ below $2k'+a$,
contradicting the other expansion. Only finitely many
coefficients of these formal expansions are used, so the
same proof works in sufficiently large characteristic.

### Reduction of the full identity

Let $\ell$ be a prime outside 2 and 5, working first away
from a fixed finite set of coefficient primes in (3).
If $\ell\mid t_0$ in the valuation sense, reduce (5) with
the Gauss valuation at $\ell$, giving $S$ weight zero.
All length monomials are units. Now $b$ reduces to $H$
and $V$ reduces to zero. Since $(z,b_3)=1$ at evaluation
and $b_3=EGTV$ is divisible by $\ell$, the Gauss valuation
of $z$ is at most zero. Hence $X_3$ has negative valuation.

Scale $X_1,X_2,X_3,\rho$ by the same power of $\ell$ to
make the minimum valuation zero. The scaling factor has
positive valuation, so the affine equation becomes homogeneous.
The nonzero reduced vector over $`\mathbb F_\ell(S)`$ satisfies
$$
             X_2=Z X_1,\qquad
             (10H+1)\rho=Z(10H+G^{-1})X_1 .
$$
The first equality follows from
$Z(b/H)X_1-X_2=GM$. If $X_1=0$ then the whole vector
vanishes. Otherwise the sphere gives
$$
       (10H+1)^2(X_3/X_1)^2=-\Phi ,
$$
contrary to (7). Thus only finitely many primes occur.

At any one of the remaining primes outside 2 and 5 the valuation
of $t_0$ is bounded above too. Otherwise pass to a subsequence
on which it tends to infinity. The monomial coefficients of
$H,Z,G$ converge along a subsequence to nonzero $\ell$-adic
units, $b$ tends to $H$, and $V$ tends to zero.
As before the Gauss valuation of $X_3$ tends to minus infinity.
After the same scaling the four rational functions converge
on a further subsequence in the Gauss valuation, with a
nonzero limiting vector in $`\mathbb Q_\ell(S)`$. To check
compactness here, the functions have bounded numerator and
denominator degrees after clearing Laurent powers. Normalize
each denominator to have Gauss norm one. The numerators
have norm at most one and for some fixed coordinate along
a subsequence the norm is one. Extract convergent coefficient
tuples in these bounded degrees. The limiting denominators
are nonzero. As $GM$ stays bounded, the same homogeneous
equations hold in the limit, contradicting (7) in
characteristic zero.

This proves the boundedness assertion since $S$ at evaluation
is a power of 10.

<a id="offsets"></a>

## 4. Fixing the offsets

We first turn $t_0$ into a fixed rational times a decimal power.
Write $f_D$ for the leading coefficient of $F_2$. At $q_*=2,5$
dominance of the highest power of $t$ gives exactly
$$
        D v_{q_*}(t)=-a_{q_*}-v_{q_*}(f_D). \tag{9}
$$
Here the input $t$ has valuation tending to minus infinity
by (3), so this is an eventual equality. We distinguish the
two possibilities for $n'$.

* If $n'<2p$, eventually $a_2=a_5=n$. Indeed in either
  unbalanced row of [the table](a1-contact-windows.md#regular)
  the difference between $a_2,a_5$ is at least
  $(2g-n-1)/2$, which contradicts $a_2-a_5=o(g)$.
* If $n'=2p$, (9) gives
  $`D v_{q_*}(t_0)=2g-a_{q_*}+O(1)`$.
  Both valuations are bounded below. Now use the necessary
  condition from (5)
  $$
       \Delta=100b^2 Z^2+G^{-2}-(10b+1)^2-2(10b+1)V\ge0
                     \quad(S>0). \tag{10}
  $$
  It holds at every positive real argument of the specialized
  identities by Cauchy–Schwarz and continuity.
  At $S$ tending to zero, multiply by $G^2$ to find
  $$
              2(10b(0)+1)G_0^2 f_D t_0^D\le1 .
  $$
  Since $b(0)\ge0$ and $f_D>0$ by the real signs, $t_0$
  is bounded above in absolute value. Its denominator is
  bounded by (9) and Section 3. Thus $t_0$ takes only finitely
  many values and $`2g-a_{q_*}`$ is bounded at both primes.

Together with Section 3, (9) now gives, on a subsequence,
$$
            t_0=c_0\,10^j,\qquad j\in\mathbb Z ,
            \qquad c_0\in\mathbb Q_{>0}\text{ fixed}. \tag{11}
$$
Indeed the difference between the valuations at 2 and 5
is bounded. In either case the valuation differences for
$b$ are bounded as well, using $b=H(1-F_1(t))$ and the
same leading term test.

### The second height scale

Write $H=H_0 S^{h'}$ and $Z=Z_0 S^{k'}$.
We claim $H_0,Z_0,t_0$ are all fixed on a further subsequence.
Suppose the maximum $l_*$ of 1 and the absolute decimal exponents
of these three numbers, ignoring $c_0$ in (11), tends to infinity.
Work now with the torus of just these decimal powers at scale
$l_*$ and its own small field $F_*$. At least one of the three
characters is nonconstant. The aim is to transfer (10) to this
whole positive torus. For this it is important that (10) comes
from a rational point.

In fact $\Delta$ is a sum of two squares in $\mathbb Q(S)$
at each rational specialization. Apply the
[rational reflection](dd-power-test.md#shift) to
$(X_1,X_2,X_3)/\rho$ in (5) and use the vector
$(10bZ,G^{-1},V)$. The polynomial $S^{2p}\Delta$ has
leading coefficient $(10H_0 Z_0)^2$. After dividing by that
coefficient it has a factorization
$$
           S^{2p}\Delta/(10H_0Z_0)^2=Q(S)\overline{Q(S)}
           \tag{12}
$$
with $Q$ monic over $\mathbb Q(\sqrt{-1})$. Indeed factor the
rational Gaussian function giving the norm. A conjugation-fixed
irreducible has even order in the norm, and at a conjugate pair
one can allocate the entire nonnegative order to one factor.
The monic condition removes the constant.

The coefficients of $Q$ and their real and imaginary parts
are algebraic over the field of the coefficients on the left
in the sequence construction. There are only finitely many
monic divisors of a fixed polynomial of bounded degree, and
one can also express their coefficients as symmetric functions
on subsets of the roots. Their heights are $O(l_*)$ by the
fixed degrees and the root height bound. Take the closure of
the torus and these coefficients, using **projective** lines
for the extra coordinates, and a resolution projective over
the torus. By [the finite-cover argument](window-torus.md#covers)
under (V), the real and imaginary parts belong to the rational
function field over $F_*$ of a divided torus. This argument
does not require integrality of the coefficients of $Q$.

Consequently (12) proves (10) on the entire positive torus and
for every $S>0$ over an ordered real closure. Use continuity
across any poles of the rational expressions in (12).
There $b\ge0,V\ge0$ by the fixed polynomials. If the character
of $Z_0$ were nonconstant we could take $G>1$ and $Z<1$.
But
$$
          \Delta=100b^2(Z^2-1)+G^{-2}-1-20b-2(10b+1)V
$$
would be negative. Thus $Z_0$ is constant in the torus.
Choose $S>0$ with $Z<1$. Now (10) bounds both $b,V$ above
as the torus varies. A nonconstant character of $t_0$ would
give arbitrarily large $F_2(t)$, so $t_0$ is constant too.
Finally choose such an $S$ avoiding the finitely many zeros
of $1-F_1(t)$. Unbounded positive values of $H_0$ are now
impossible as well. This contradicts the choice of $l_*$.

Thus $H_0,Z_0,t_0$ have bounded decimal exponents. After
fixing them, the coefficient of $E$ is fixed by
$1/10\le EV<1$ and $dl=e$. The coefficient of $T$ is
fixed by (9) and $n=\min a_p$, after another subsequence
if needed. All other length powers in (1) and (5) are
therefore fixed monomials with rational coefficients.

<a id="unique"></a>

## 5. Finitely many numerator triples for fixed monomials

The following argument for the specialized identities is over
$\mathbb Q(S)$. It uses both the contact at infinity and the
affine relation, and introduces no new height hypothesis.
Write $\mathbf v=(\rho,X_1,X_2,X_3)$ and use the symmetric form
with diagonal $1,-1,-1,-1$.

### Pole signs

At each nonzero finite root of $b$ or $J$ there are at most
two choices of a pole sign. The following list is exhaustive
by (4) and (5).

* At a root only of $b$, $\rho,X_1$ have poles of the same
  order and one of $\rho\pm X_1$ vanishes to at least that
  order. Indeed their product is regular.
* At a root only of $J$ the same applies to $\rho,X_3$.
* At a common root the word makes $\rho$ regular, since
  $P+V=1$ and $V X_3=z/T$. Thus $X_1,X_3$ have equally
  large poles and one of $X_1\pm\sqrt{-1}X_3$ vanishes to
  at least that order.

For two solutions $\mathbf v,\mathbf v'$ with the same
choices, the inner product $I=\langle\mathbf v,\mathbf v'\rangle$
is regular at all these points. Indeed the singular pair in
the product is a half-sum of the two cross products of
opposite signs, up to an overall sign. There are no other
possible poles in the punctured line by the sphere.

### A common branch at zero

The functions $X_3,y$ are units at $S=0$, $X_1$ has order
at least $e+p-i'$, and $\rho/X_3$ tends to 1 by the word.
Put $Y=y/X_3$, $U_1=X_1/X_3$, $B_*=Lx/X_3$.
Eliminating $\rho$ yields
$$
 2(Y+B_*)+(Y+B_*)^2/V
   =2P+P^2/V+(V+2P+P^2/V)(G^2Y^2+U_1^2). \tag{13}
$$
Here $B_*$ has order at least $e+p+k'$ and the term with
$U_1^2$ has order at least $2(e+p-i')-n'\ge2(e-i')$.
The constant equation is
$$
             2Y(0)=2P(0)+\eta Y(0)^2,\qquad
                  \eta=(VG^2)(0).
$$
Every root is simple. This is immediate if $n'<2p$. For
$n'=2p$ the nonzero constant $\eta$ is dyadically integral,
since $2g-a_2\ge0$ at evaluation and the constant dominates
at 2. Also $P(0)$ is odd for the same reason applied to
$b$ if its constant is nonzero. Thus $1-2P(0)\eta\ne0$.

Fix the same root for the two solutions. Subtract (13) to get
$$
                      Y-Y'=O(S^{e-i'})\quad(S\to0).
$$
Indeed after dropping the terms of order at least $e-i'$
the factor multiplying $Y-Y'$ has nonzero constant by
simplicity. The three coordinates other than the constant
coordinate in $\mathbf v/X_3$ and $\mathbf v'/X'_3$ now
differ by $O(S^{e+p-i'})$. For the first coordinate use
the sphere and the common limit 1. Since both vectors are
null, the inner product is minus one half of the squared
difference for this form. Hence
$$
                  \operatorname{ord}_0 I\ge 2(e+p-i'). \tag{14}
$$

### The opposite end

Normalize now by $X_2=Gy$ of degree $e+2p+k'$.
As $S\to\infty$,
$$
  \frac{X_3}{X_2}=O(S^{-2p-k'}),\qquad
  \frac{X_1}{X_2}=\frac H{Z b}\left(1+\frac M y\right).
$$
For the second ratio the **difference** between the two
solutions is $O(S^{-5k'})$. In fact $M/y=O(S^{-2k'})$
and $y'/y=1+O(S^{-2k'})$ by (6), with the same $M$.
Since $5k'\ge2p+k'$, the three nonconstant coordinates
of the normalized vectors differ by $O(S^{-2p-k'})$.
Here $\rho/X_2$ tends to 1 by the leading terms in (5).
The squared difference argument gives
$$
                         I=O(S^{2e}) .
$$
There are no finite poles and (14) is strictly stronger
than this degree bound since $i'<p$. Thus $I=0$. At ordinary
real arguments orthogonal real null vectors are proportional
by equality in Cauchy–Schwarz. Hence the vectors are
proportional as rational functions, and $\lambda x-y=M\ne0$
makes them equal. This proves uniqueness after finitely many
choices of signs and a branch.

<a id="progressions"></a>

## 6. Returning to the integers

After the monomials have been fixed, the specialized triples
in (4)–(6) are drawn from the finite set just proved, so we
can take fixed rational polynomials on a subsequence. Also
$b_3=EGJ$ is an ordinary polynomial. Each triple gives
identities and length powers with $S=10^q$. Thus each
length is affine in $q$ with integral coefficients.

For a fixed family all the remaining conditions are eventually
periodic in $q$. To verify this, clear the fixed denominators.
Integrality uses only residues of $10^q$ modulo fixed integers.
For each reduced fraction the numerator and denominator
polynomials are coprime by (4), using also the units at zero
of $y,z$. A Bézout identity over $\mathbb Q[S]$ therefore
bounds the integer gcd by a fixed integer at integral
evaluations. These tests are again eventually periodic.
Digit inequalities and the other real size tests stabilize
by leading terms, including equality of polynomials.
Valuations at 2 and 5 are eventually affine by dominance of
the lowest term. The displayed identities already enforce
the word and sphere. Therefore an infinite family gives
arithmetic progressions of actual lifts after a finite
initial part.

Finally there are countably many possible rational polynomial
families with integral affine lengths. If no finite collection
covered the lifts up to a finite set, take a sequence with
$g\to\infty$ avoiding successively the first $j$ families.
Bounded $g$ in these ranges gives only finitely many lifts
by the linked boundary bounds. The proof just given selects
an infinite subsequence in one fixed family, a contradiction.
This proves Section 1.
