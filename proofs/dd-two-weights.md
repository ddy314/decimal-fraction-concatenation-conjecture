# DD. Two dyadic weights on the polynomial sphere

<a id="result"></a>

## 1. Both orders of the prefix

Use the [odd one-digit notation](dd-odd-depth.md#two) with
$t=m_2\ge2$, $n=n_3\ge2$, $c=b_3$ odd, $k=n_2+n-t-1$,
$D=\gcd(b_1,b_2)$, $U=D(10b_2+c)/b_1$ and
$w=v_2(5(10^t b_1+b_2)+c)$.

* **Unconditionally**, for bounded $D,U,n$ every fixed
  strip $|q k-p(t+1)|\le C$ with positive integers $p,q$
  contains only finitely many lifts with $w\ge2$.
  On the two high ranges $w=2n-2$ or $w\ge2n$ one may
  omit the bound on $n$.
* **Under [(V)](window-torus.md#scope)**,
  $$
                \boxed{w\ge2\quad\Longrightarrow\quad
                      t\ll\log(2DU).} \tag{1}
  $$
  There is no order assumption on $b_1,b_2$ and no bound
  on $n$ in (1). For $c=5$, $5\nmid D$, $5\mid b_1 b_2$,
  the bound improves to $t\ll\log(2D)$ in this range
  by [the cofactor estimate](dd-power-test.md#radical).

These are ineffective results. The separate
[coefficient argument](dd-dyadic-gap.md#result) removes
the restriction $w\ge2$ and removes $U$ from (1).
The proof excludes the reversed order left by
[the reflection estimate](dd-odd-descent.md#result).
It uses the **coordinates on the sphere**, including the
polynomial degrees of the numerators.

<a id="setup"></a>

## 2. Reduction and parity

We work in either of the
[two polynomial settings](dd-power-test.md#test).
For a hypothetical infinite set in the first assertion
the unconditional strip argument gives that setting
after taking a subsequence. At high depth bounded $D,U$
already bound $n$ by the [simultaneous divisibilities](dd-odd-depth.md#two).
If (1) fails, use the second setting on a sequence with
$\log(DU)=o(t)$, so $n=o(t)$ as well. We can specialize
the identities over the small field to rational coefficients
as in [the descent proof](dd-odd-descent.md#deductions).
Bounded $t$ gives only finitely many lifts by
[the length estimates](dd-odd-torus.md#results).

Thus in the parameter $s$ we have
$$
 \begin{gathered}
 T=10^a s^d,\quad L=10^b s^m,\quad Z=10^n,\quad
 RY=DT+U,\quad UX=10DY+c,\qquad
 b_1=DX,\quad b_2=DY,\\
 x=a_1,\quad y=a_2,\quad z=a_3,\qquad
 \deg X=\deg Y=\deg x=d,\quad\deg y=d+m,\quad
 d,m>0 .
 \end{gathered} \tag{2}
$$
Here $X,Y,x,y$ are rational polynomials. The quantities
$D,U,R,c,Z,z$ are constant in $s$, with $D,U,R,c$ odd.
The word has numerator $TLx+Zy+z$ and denominator $RXY$.
At the evaluated decimal argument $T=10^{t+1}$ and $L=10^k$.

For $w\ge2$ the [reflection descent](dd-odd-descent.md#reflection)
allows us to assume
$$
             d\text{ odd},\qquad m\text{ even}. \tag{3}
$$
We specify the hypothesis check since $w$ can be below
both high ranges here. The two nonsquare tests in
[Section 2 of that proof](dd-odd-descent.md#square)
use $t\ge2$, $w\ge2$, exactly the hypotheses here.
Its first odd-prime argument giving $U/D\equiv1\bmod4$
uses only the denominator identities and the norm.
The evenness of $m$ uses positivity at the original point,
the sphere and polynomial coprimality. The reflection of
both signs then uses the nonsquare tests and
$10+cR/(DU)\equiv1\bmod4$. This last condition follows
from $5DU+cR\equiv0\bmod4$ by
[the simultaneous congruence](dd-odd-depth.md#two).
The high-depth hypothesis in the displacement calculation
**after** reflection is not needed here.

Write
$$
 r=DT/U,\qquad Q=cR/(DU),\qquad A=10(1+r)+Q,\qquad
 \kappa=m/d,\qquad u=b-\kappa a .
$$
We will use only $u<-1$. Indeed
$$
 \lambda=v_2(Z^2-100-20Q)\ge4
$$
since $n\ge2$ and $v_2(5+Q)\ge2$. By the
[displacement bound (9)](dd-power-test.md#shift) with $d$
odd, a zero argument of this valuation is impossible
and $u\le1-\lambda/2-\kappa(\lambda-1)<-1$.

### Normalization

Divide the three ratios and their norm by the nonzero
constant $z/c$. Denote them by $F,G,1,N$ respectively.
Then (2) gives
$$
 \begin{gathered}
 F=f(s)/A,\qquad G=g(s)/(1+r),\qquad
 \deg f=d,\quad\deg g=d+m,\\
 N^2=1+F^2+G^2,\qquad N=P F+J G+K,\\
 P=\frac{r L}{1+r},\qquad J=\frac Z A,\qquad
 K=\frac{Q}{A(1+r)} .
 \end{gathered} \tag{4}
$$
Indeed $RX=D A$ and $RY=U(1+r)$, so the coefficients
are $b_1TL/(RXY),b_2Z/(RXY),c/(RXY)$.
In particular the constant $K(0)=Q/(10+Q)$ is a dyadic
unit and
$$
 v_2(1-K(0)^2)=v_2(20(5+Q))\ge4 . \tag{5}
$$
At $s=0$ both $F(0),G(0)$ have valuation at least 2.
Otherwise let $b_0<2$ be the smaller valuation.
The sum of their squares has valuation at most $2b_0+1$
by the odd-square rule. But
$(J(0)G(0)+K(0))^2-1$ has valuation strictly larger
by (5) and $v_2(J(0))=n\ge2$.

<a id="negative"></a>

## 3. A negative weight fixes the leading term of $F$

Give $r$ an irrational dyadic weight $q$, i.e. give
$s$ weight $(q-a)/d$ and include $v_2$ of each coefficient.
Write $v$ for this valuation on $\mathbb Q(s)$.
Every nonzero polynomial has a unique lowest term.
In a rational function its leading exponent is the
difference of the two leading exponents. In particular
the slope of its weight in $q$ is the leading exponent
divided by $d$. At an irrational weight two terms of
equal weight have the same leading exponent, and no
rational function has weight $1/2$.

Take $-1<q<0$. Then
$$
 v(A)=0,\quad v(1+r)=q,\quad
 v(P)=u+\kappa q<-1,\quad v(J)=n,\quad v(K)=-q>0 .
$$
By the sphere $v(N)\ge\min(0,v(F),v(G))$.
Hence $v(F)>\min(0,v(G))$. Otherwise $PF$ would have
weight strictly below this minimum and lead alone in
the word.

We claim $v(G)<0$. If $v(G)>0$, the sphere gives
$v(N)=0$. In the word only $PF$ could supply weight
zero, which is impossible since its leading exponent
is at least $m>0$. If $v(G)=0$, we have $v(N)\ge0$,
so $v(F)>1$ by the word. Write $G=c_*+E_*$ with $c_*$
its leading coefficient, an odd rational, and $v(E_*)>0$.
Here weight zero forces leading exponent zero. We have
$v(N)>0$ since $1+c_*^2$ has valuation one. Now
$$
 (N-E_*)(N+E_*)=1+c_*^2+2c_* E_*+F^2
$$
has weight exactly one. The difference of the two
factors has weight greater than one. Each factor would
therefore have weight $1/2$, impossible. This proves
the claim.

Since $G$ is now uniquely lowest on the sphere, the word
requires $v(PF)=v(G)$. Let $j_f,j_g$ be the exponents
of the lowest terms of the two polynomials in (4).
Equality of leading exponents gives
$$
          m+j_f=j_g-d\le m.
$$
Thus $j_f=0$ and $j_g=d+m$. In particular $F(0)\ne0$.
The constant term of $f$ stays strictly lowest as $q$
increases, and $A$ keeps unit constant term for $q>-1$.
Consequently at **every positive irrational weight**,
$$
                     v(F)=v_2(F(0))=:b_1'\ge2 . \tag{6}
$$

<a id="positive"></a>

## 4. A positive weight forces an odd exponent

For $q>0$ we have $v(K)=0$, $v(J)=n$ and by (6)
$$
       v(PF)=p(q)=u+b_1'+(1+\kappa)q .
$$
Choose an irrational $q$ with
$$
                 1<\min(q,p(q))<2,\qquad p(q)\ne q .
$$
This is possible since the minimum is continuous and
strictly increasing from a value at most zero to infinity,
and $\kappa>0$.

Consider
$$
   W=1+F^2-(K+PF)^2
     =(1-K^2)+F^2-2KPF-(PF)^2 .
$$
The numerator of $1-K^2$ with denominator $A^2(1+r)^2$
is $A^2(1+r)^2-Q^2$. As a polynomial in $r$ its constant
has valuation at least four, the linear coefficient
$2(10+Q)(20+Q)$ has valuation one, and all the remaining
coefficients are integral at 2. Thus
$$
            v(W)=1+\min(q,p(q))<3 . \tag{7}
$$
Indeed $F^2$ has weight at least four and $2p(q)>1+p(q)$.
If $q<p(q)$ the linear term in $r$ leads, with exponent
$d$ in $s$. If $p(q)<q$, the term $-2KPF$ leads,
with exponent $d+m$ by the constant leading term of $F$.
Both exponents are odd by (3).

Finally (4) says
$$
                 W+(1-J^2)G^2-2J(K+PF)G=0 .
$$
The mixed term has weight $1+n+v(G)$, strictly larger
than $\min(v(W),2v(G))$ since $v(W)<3$ and $n\ge2$.
Thus $W$ and $(1-J^2)G^2$ must tie. But the latter has
even leading exponent, contradicting (7) at an irrational
weight. This excludes the polynomial identities and
proves Section 1.
