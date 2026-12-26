# DD. A dyadic obstruction with a moving cofactor

<a id="result"></a>

## 1. Odd one-digit tails at every depth

Suppose all three denominators are odd, $c=b_3$ is a single digit,
$t=m_2\ge2$, $n=n_3\ge2$ and $k=n_2+n-t-1>0$. Put
$$
 D=\gcd(b_1,b_2),\qquad U=D(10b_2+c)/b_1 .
$$
There is no restriction on $w$ or on the order of $b_1,b_2$.

* **Unconditionally**, for bounded $D,U,n$, each fixed strip
  $|q_0 k-p_0(t+1)|\le C$ with positive integers $p_0,q_0$
  contains only finitely many lifts. For $w=2n-2$ or $w\ge2n$
  the bound on $n$ can be omitted.
* **Assuming [(V)](window-torus.md#scope)**, one has
  $$
                    \boxed{t\ll\log(2D).} \tag{1}
  $$
  In particular, bounded $D$ suffices for finiteness, even with
  $U,n,k$ moving. This includes all three [patterns for the digit
  5](dd-odd-windows.md#five) with bounded $D$.

Both results are ineffective. The second still allows a common
divisor of exponential size in $t$.

We exclude the polynomial identities from the
[unconditional strip reduction](dd-slope-directions.md#rays)
and from the [conditional reduction](dd-odd-torus.md#algebraic)
by the same local argument. The key is to use **both signs** of
the norm minus or plus the second coordinate. Their reductions
in characteristic two leave only the slopes $1/(2^j-1)$.
Two different precisions in the coefficients then rule out the
entire list.

<a id="data"></a>

## 2. Polynomial data

In the first problem take a hypothetical infinite subsequence
in the strip. At high depth bounded $D,U$ bound $n$ by the
[simultaneous divisibilities](dd-odd-depth.md#two).
For the second, failure of (1) gives a sequence with
$\log D=o(t)$. In either case we may take $t\to\infty$,
since bounded $t,D$ bound the other lengths by the
[word estimates](dd-odd-torus.md#results).

In the second setting use (V) only to obtain the reduction
[through Section 4 of the torus argument](dd-odd-torus.md#short-first).
Here $n=o(t)$, $k/t$ has positive rational limit on a convergent
subsequence, and the character of $T=10^{t+1}$ generates the
torus up to division. Specialize the resulting coefficient
identities over the field of small sequences to rational
coefficients on a set in the ultrafilter. Both settings give the identities
$$
 \begin{gathered}
 T=10^a s^d,\qquad L=10^b s^m,\qquad Z=10^n,\qquad
 a,b\in\mathbb Z,\quad d,m>0,\\
 b_1=DX,\qquad b_2=DY,\qquad
 RY=DT+U,\quad RX=V+10D,\quad UV=10D^2 T+cR,\\
 x=a_1,\quad y=a_2,\quad z=a_3,\qquad
 \alpha=TLx+Zy+z,\qquad \beta=RXY .
 \end{gathered} \tag{2}
$$
Here $D,R,c,z,Z$ are positive constants in $s$, with $D,R,c$
odd. The polynomials $U,V$ have positive constant terms
$U_0,V_0$, and $\deg V>0$. Their values at the original argument
are odd integers. Since $s$ there is a power of 10 with exponent
comparable to $t$ and the coefficients have logarithmic height
$o(t)$, $U_0,V_0$ are dyadic units. We allow $U$ to be nonconstant.

The numerators $x,y$ are polynomials. We have
$\deg Y=d$, $\deg y=d+m$ by the digit lengths and $n=o(t)$.
Also $y,Y$ are relatively prime in $\mathbb Q[s]$.
Indeed in the small field a common nonconstant factor would give
an exponentially large common divisor away from 2 and 5, by the
[width argument](window-torus.md#division) and $Y(0)\ne0$.
Coprimality specializes by a Bézout identity. For the fixed strip
this is the [same argument with fixed denominators](dd-slope-directions.md#rays).

### Normalization

Set
$$
 \begin{gathered}
 r=DT/U_0,\quad Q=cR/(DU_0),\quad E=U/U_0,\quad H=V/V_0,
 \qquad EH=1+10r/Q,\\
 A=RX/D=10+QH,\qquad B=RY/U_0=E+r,\\
 AB=Q+10E+20r+QrH,\qquad
 \kappa=m/d,\qquad u=b-\kappa a .
 \end{gathered} \tag{3}
$$
Divide the three ratios and their norm by $z/c$, obtaining
$F,G,1,N$. With polynomials $f,g$ we have
$$
 \begin{gathered}
 F=f/A,\qquad G=g/B,\qquad \deg g=d+m,\qquad \gcd(g,B)=1,\\
 N^2=1+F^2+G^2,\qquad
 N=\frac{rL}{B}F+\frac ZA G+\frac{Q}{AB}.
 \end{gathered} \tag{4}
$$
These are the sphere and the word, since
$\beta=(DU_0/R)AB$. Write
$$
 M=d+m,\quad Y_*=Ag,\quad P=Q+rLf+Zg,\qquad
 W_\pm=P\pm Y_*=AB(N\pm G).
$$
Then
$$
        W_+W_-=B^2(A^2+f^2). \tag{5}
$$

<a id="weights"></a>

## 3. The leading coefficients at two weights

Give $s$ weight $(q-a)/d$ and use the Gauss valuation $v_q$,
including $v_2$ of coefficients. Thus $v_q(r)=q$ and
$v_q(L)=u+\kappa q$. For a polynomial, its value is the
minimum weight of a monomial. At irrational $q$ the lowest
monomial is unique, and a rational function of weight zero
has leading exponent zero. No nonzero rational function has
weight $1/2$ there.

Every coefficient of degree $i$ of $E,H$, with the weight of
$s^i$ included, has weight at least $(1+q)i/d$.
Indeed all roots of $EH$ have valuation $-(a+1)/d$ and the
constant terms are 1. In particular, for $q>-1$ both lead
with 1 and $A$ leads with $10+Q$.

### Two initial inequalities

First $u\le0$. Suppose $u>0$. The [rational reflection](dd-power-test.md#shift)
applied to (4) makes
$$
             (ArL)^2+(BZ)^2+Q^2-(AB)^2
$$
a sum of two squares in $\mathbb Q(s)$. Choose $q>0$ irrational
and sufficiently small. Expand $AB=Q+Qr+K$, with
$K=10E+20r+Qr(H-1)$. Then $v_q(10E+20r)\ge1$ and $v_q(Qr(H-1))\ge q+(1+q)/d$.
In particular in
$$
 Q^2-(AB)^2=-Q^2 r^2-2Q^2r-2Q(1+r)K-K^2
$$
every term except $-Q^2 r^2$ and $-2Q^2r$ has weight
bounded away from zero as $q\downarrow0$. The same holds for
the two positive squares since $u>0$ and $n\ge2$.
At indices below $2d$ there is a stronger estimate. The square
and all products involving only $Qr$ and $Qr(H-1)$ have
degree at least $2d$ when two such factors occur. A single
such factor times $2Q$ has weight at least $1+q$. All terms
using $10E+20r$ in the expansion have weight at least 2 by
the factor 2 in each cross product. Also $(BZ)^2$ has weight
at least 4, and $(ArL)^2$ starts above degree $2d$. Hence the lower-index
gap from $2q$ is at least $1-q$, while the higher-index gap
is greater than $q$ for small $q$. The coefficient at index
$2d$ has the same odd part as $-Q^2r^2$ modulo 4. Indeed the
other contributions there have valuation relative to this
term at least 2, using $H(0)=1$, the factor 2 in the linear
term in $K$, and the strict positivity of the coefficient
weights of $H-1$ at $q=0$.
This contradicts the [two-sided gap test](window-dyadic-norm.md#gap).
Only $u\le0$ is needed for the negative weights below.

Also $v_2(F(0)),v_2(G(0))\ge1$. If their smaller valuation
were $l\le0$, the sum of their squares would have valuation
at most $2l+1$. But $N(0)=(Q+ZG(0))/(10+Q)$ gives
$v_2(N(0)^2-1)>2l+1$ since $n\ge2$ and
$v_2((10+Q)^2-Q^2)\ge3$.

### Negative weights

Fix irrational $-1<q<0$ and write $v=v_q$. In (4) the three
multipliers in the word have weights $u+\kappa q<0,n,-q$
respectively. Since $v(N)\ge\min(0,v(F),v(G))$,
we must have $v(F)>\min(0,v(G))$.

In fact $v(G)<0$. If $v(G)>0$ then $v(N)=0$ and only the
first term of the word could lead. Its leading exponent is
at least $m>0$, impossible. If $v(G)=0$, write $G=c_*+J$
with $c_*$ an odd rational and $v(J)>0$. Now $v(F)>0$ and
$v(N)>0$ by the sphere. Expanding $(N+F+J)^2$ by (4) gives
$1+c_*^2$ up to terms of weight strictly greater than 1.
The square would have weight 1, also impossible.

Thus $v(N)=v(G)$ and the word forces $v(rLf/(AB))=v(G)$.
If the lowest exponents of $f,g$ are $i,j$, equality of
weights at an irrational $q$ gives $m+i=j-d\le m$.
Consequently $i=0,j=M$. Put
$$
 \ell=v_2(f(0))\ge1,\qquad p=u+\ell .
$$
By continuity and monotonicity of polynomial weights,
$$
 v_q(f)=\ell\quad(q\ge-1),\qquad
 v_q(g)=p+(1+\kappa)q\quad(-1\le q\le0). \tag{6}
$$
In particular $p\le0$.

### At weight zero

Both $`W_\pm`$ have odd constant terms, so $`v_0(W_\pm)\le0`$.
Their product has weight zero by (5) and (6), giving equality
for each sign. Their difference $2Ag$ gives $p\ge-1$.
The coefficients of $g$ below degree $M$ are integral in this
weight since $W_-=Q+rLf+(Z-A)g$ and $Z-A$ has unit constant
term and integral coefficients.

We make conventions for the rest of the proof. At $q=0$ put
$s=2^{-a/d}\xi$ in a finite extension of $\mathbb Q_2$. Then
$r=r_0\xi^d$ with $r_0$ a unit. We work with the new coefficients,
keeping the same polynomial names. Write $\mathcal O$ for the
valuation ring and $\mathfrak m$ for its maximal ideal.
An overbar means reduction modulo $\mathfrak m$.
Congruences modulo $2$ and $4$ require valuations at least
$1$ and $2$, respectively. These stronger congruences will matter.
For $q=-1$ one subtracts $i/d$ from the valuation of a new
coefficient of degree $i$.

<a id="gap"></a>

## 4. Only the slopes $1/(2^j-1)$ could survive

### A coefficient at degree $d/2$

Since $rLf$ starts in degree $M$, (5) and (3) give
$$
 Y_*^2\equiv -2Q^2 rH
       \pmod {4,\ \xi^{\min(M,2d)}} . \tag{7}
$$
Here the congruence compares coefficients only below the
indicated degree. Indeed $Zg$ has valuation at least 2 below
$M$, $Bf$ has valuation at least 1, and
$AB\equiv Q+QrH\bmod 2$. Squaring this last congruence
preserves it modulo 4 and the square of $QrH$ starts at $2d$.

Every coefficient of $Y_*$ of index $i<d/2$ has valuation at
least 1. Induct on $i$ using the coefficient of index $2i$
in (7). Each off-diagonal product has a factor of smaller
index and occurs twice, so vanishes modulo 4. At index $d$
the right side of (7) has valuation exactly 1. Again every
off-diagonal product disappears. Thus
$$
         d\text{ is even},\qquad
         v_2([\xi^{d/2}]Y_*)=1/2,\qquad a\text{ is odd}. \tag{8}
$$
The parity of $a$ follows by undoing the change of variable,
since the original coefficients were rational.

### Counting the two signs at roots of $B$

We have $\bar A=1$, $\bar B=1+\xi^d$ and
$\bar W_+\bar W_-=(1+\xi^d)^2$. Each coefficient of
weight zero in a rescaled rational polynomial reduces to 1
if nonzero, since its power of 2 cancels exactly. In
particular these reductions have coefficients in $\mathbb F_2$.

Suppose $p>-1$. Then $\bar W_+=\bar W_-=1+\xi^d$ by
$W_+-W_-=2Ag$. Each sign has exactly $d$ roots, counted with
multiplicity, of valuation zero in $\xi$, since the constant
is a unit and the reduction has degree $d$. This follows also by
factoring into linear polynomials of constant term 1 over
the algebraic closure. All these roots come from $B$ by
(5), since $A^2+f^2$ has reduction 1. No root of $B$ goes
to both signs, by $\gcd(g,B)=1$ and $\gcd(A,B)=1$.
The latter follows from $UX=10DY+c$ in (2) and (3).
Thus the degree of the part of $B$ assigned to either sign,
with multiplicities in $B$, is $d/2$.

That part is a rational factor **in the original variable**,
as is seen by taking the gcd with the corresponding sign
before rescaling. Every root has valuation $-a/d$ in $s$.
Hence the ratio of constant to leading coefficient of the
factor has valuation $-a/2$, impossible by (8). This proves
$$
                       p=-1. \tag{9}
$$

### A characteristic-two identity

Now $\bar W_++\bar W_-=\xi^M$ since in $2Ag$ only the top
coefficient of $g$ contributes. Putting $S=\bar W_+/\xi^M$
gives
$$
              S^2+S=\xi^{-2M}+\xi^{-2m}.
$$
For each odd positive $b_*$, sum the coefficients of negative
exponents $-2^j b_*$, $j\ge0$, in this Laurent polynomial.
On the left the sum is zero since squaring shifts the indices
by one. Therefore $M$ and $m$ have the same odd part, giving
$$
            M=2^j m,\qquad
            \kappa=1/(2^j-1),\qquad j\ge1 . \tag{10}
$$

<a id="minus"></a>

## 5. Recovering $H$ at the other weight

We will need the stronger relation
$$
                   f/f(0)\equiv H\pmod 2
             \quad\text{at weight }q=-1. \tag{11}
$$
The assertion compares every coefficient with its degree
weight included. Write $`v=v_{-1}`$. By (6) and (9),
$v(g)=-2-\kappa$, and after division by its leading monomial
$g_M\xi^M$ the polynomial $g$ is 1 modulo 2 in this valuation.
Indeed every lower coefficient was integral at weight zero
and so has weight greater than $-M/d=-1-\kappa$ here.
We have $v(A)=0$, $v(B)=-1$ and $v(f)=\ell\ge1$.
Thus $v(W_+W_-)=-2$ and $v(W_+-W_-)=-1-\kappa$.
The two sign weights must be $-1-\kappa,-1+\kappa$ in
some order. From $W_-=Q+rLf+Zg-Ag$ it follows that
$$
                     \frac{rLf}{Ag}\equiv1\pmod2
                     \quad\text{at }q=-1 .
$$
Indeed $W_-/(Ag)$ has weight at least 1 and the two other
errors have weight at least 2. Since $rL$ and $g_M\xi^M$
are monomials of the same degree, $f/f(0)$ is congruent
to $A/A(0)$ by comparing also the constants. This proves
(11) by $A=10+QH$. In particular it holds at weight zero.

<a id="chain"></a>

## 6. Excluding all $j\ge2$ by one coefficient descent

In this case $m\le d/3$. Set $h=M/2$, an integer by (10).
Return to the coefficients at weight zero, with all congruences
in $\mathcal O$. Put $C=W_-$ and split
$$
                   Q-C=I+\xi^h K,\qquad \deg I<h .
$$
Below degree $M$ the left side is $Y_*-Zg$. Hence (7) gives
$$
             (I+\xi^hK)^2\equiv -2Q^2rH\pmod{4,\ \xi^M}.
             \tag{12}
$$
All coefficients of $I$ have valuation at least $1/2$ since
modulo 2 every off-diagonal product vanishes. Moreover
$C\equiv C(0)\bmod (2,\xi^m)$ by the induction before (8),
since $m<d/2$.

We claim
$$
                  K^2\equiv \lambda H\pmod{2,\ \xi^m}
                  \quad\text{for some unit }\lambda. \tag{13}
$$
For this, use **the coefficients starting at $M$** in the
identity
$$
                 C^2+B^2(A^2+f^2)=2C(Q+rLf+Zg).
$$
Modulo 2 the term $B^2(A^2+f^2)$ agrees with
$Q^2+(QrH)^2$. It has no contribution in $[M,M+m)$
because $M+m\le2d$. On the right $2Q,2Zg$ disappear and
$2rLf=\lambda_0\xi^M f/f(0)$ with $\lambda_0$ a unit by
(9). Using (11) and the congruence for $C$ gives the right
side of (13) with $\lambda=\lambda_0 C(0)$. The contribution
of $C^2$ in this interval is that of $\xi^M K^2$, since
$\deg(Q-I)<h$ and the mixed term vanishes modulo 2.
This proves (13).

In particular $K(0)$ is a unit. Divide (12) by $K^2$ as
formal series, using (13) after the factor $2\xi^d$.
With $J=I/K$ we have
$$
            J^2+2\xi^h J\equiv \lambda_1\xi^d
                  \pmod{4,\ \xi^{2h}},\qquad
            v_2(\lambda_1)=1 . \tag{14}
$$
**Every** coefficient of $J$ has valuation at least $1/2$.
Thus even modulo 4 all off-diagonal products in $J^2$
disappear. At degree $d$ the linear term has valuation at
least $3/2$, so the coefficient of $J$ at $d/2$ has valuation
$1/2$. If a coefficient of index $i$ with $d/2\le i<h$
has valuation $l<1$, look at index $h+i$ in (14).
It exceeds $d$ and is below $2h$. The linear term has
valuation $1+l<2$, so $h+i$ must be even and the coefficient
of index $(h+i)/2$ must have valuation $(1+l)/2<1$.
This gives an infinite strictly increasing sequence of
integer indices less than $h$. The contradiction excludes
all $j\ge2$.

<a id="one"></a>

## 7. The equal slope $m=d$

Now $M=2d$. The sum and product of the two reductions in
Section 4 make them $1$ and $1+\xi^{2d}$. Call the sign
with reduction 1 by the name $C$, and the other $C'$.

For $-1\le q<0$ the weights of the signs are $0,2q$.
Indeed (5) gives weight $2q$ for the product and (6), (9)
give weight $2q$ for the difference. For $q$ close to zero
the first weight belongs to $C$ by its reduction, and the
two values stay distinct. Thus $`v_{-1}(C)=0`$.

At $q=-1$ we have
$$
                       C/C(0)\equiv H\pmod2 . \tag{15}
$$
To check this use $C=B^2(A^2+f^2)/C'$. Relative to their
displayed approximations, $B$ agrees with $r$, $A^2+f^2$
with $A^2$ and $C'$ with $\pm 2Ag_M\xi^{2d}$ modulo 2 at
this weight. In the last comparison $C$ has weight zero
and $C'$ weight $-2$, and we used Section 5 for $g$.
Since $r^2/\xi^{2d}$ is constant this makes $C$ congruent
to a unit times $A$. Comparison at zero proves (15).

By (7) and (8), the coefficients of $C$ at weight zero
have valuation at least 1 for $0<i<d/2$, and valuation
exactly $1/2$ at $i=d/2$. Indeed below $M$ only $Zg$ can
modify the nonconstant coefficients of $\pm Y_*$ and it has
valuation at least 2. Therefore (15) yields
$$
 \begin{aligned}
  v_{-1}(H_i\xi^i)&\ge1-i/d &&(0<i<d/2),\\
  v_{-1}(H_{d/2}\xi^{d/2})&=0 .
 \end{aligned} \tag{16}
$$

Finally $H$ and $E$ have real coefficients in the original
variable and constant 1. After a positive real rescaling to
make $EH=1+s^d$, their roots lie on the unit circle in
conjugate pairs, since $d$ is even. Both factors are then
monic and self-reciprocal. Consequently, in $H$ of degree
$h_0$ the terms at $i,h_0-i$ have equal weight at $q=-1$.
Indeed the real scaling factor in the original variable is
the positive $d$-th root of $Q U_0/(10^{a+1}D)$, of dyadic
valuation $-(a+1)/d$ in any extension. By (16),
$h_0\ge d/2$, while $h_0=d$ would give $H=1+10r/Q$.
If $d/2<h_0<d$, reflecting $d/2$ gives a forbidden term
of weight zero strictly between 0 and $d/2$.
Hence $h_0=d/2$.

Now the two leading coefficients of $E,H$ are equal by
the same real scaling, and their terms have weight zero at
$q=-1$. From $EH=1+10r/Q$ the first inequality of (16)
holds for $E$ as well, by inversion below degree $d/2$.
At degree $d/2$ the sum of the two leading terms has weight
exactly 1, and each other product has weight at least
$2-(d/2)/d=3/2$. They cannot sum to zero. This excludes the
last slope and proves both assertions in Section 1.
