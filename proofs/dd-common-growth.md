# DD. The other side of the common-divisor bound

<a id="result"></a>

## 1. The bound

Use [the odd one-digit setting](dd-odd-depth.md#two) with
$c=b_3$, $t=m_2\ge2$, $n=n_3\ge2$,
$k=n_2+n-t-1>0$ and
$$
 D=\gcd(b_1,b_2),\qquad b_1=DX,\qquad b_2=DY .
$$
Assuming [the truncated height inequality (V)](window-torus.md#scope),
$$
               \boxed{t\ll n+\log(2XY).} \tag{1}
$$
There is no restriction on the order of the prefix denominators,
the prime factors of $D$, the dyadic depth or the odd digit $c$.
Together with [the small-divisor exclusion](dd-dyadic-gap.md#result)
this forces **both** $D$ and $XY$ to grow exponentially in $t$
on any unbounded sequence with $n=o(t)$. In particular a fixed
ratio $b_1/b_2$ and a fixed $n$ give finiteness. The constant in
(1) is ineffective. For [long last numerators](#long) we can
also replace $n$ in (1) by $k$ and have [a joint restriction](#angle)
on the two local depths. With $X,Y,n$ bounded,
[the two endpoint ranges](#strips) $k=O(1)$ and $k\ge t-O(1)$
give finiteness **without (V)**.

The proof uses (V) up to the reduction to one polynomial variable.
The exclusion of the resulting polynomial identities in
[Sections 4–6](#weights) is unconditional. The common divisor
is a polynomial of the **full degree** of the length power
$10^{t+1}$ in those identities.

### The two gaps

If (1) fails take a sequence with $t\to\infty$ and
$n+\log(XY)=o(t)$. Use the [sequence fields](window-torus.md#scale)
with scale $t$ and the torus of $T=10^{t+1}$ and $L=10^k$.
Use $F_0$ for its small coefficient field and $K$ for its function
field over $F_0$. Fix $c$ and take convergent length ratios.
All lengths are $O(t)$ by the [word estimates](dd-moving-divisor.md#result).
Write
$$
 \begin{gathered}
 x=a_1,\quad y=a_2,\quad z=a_3,\quad Z=10^n,\quad
 P=XT,\quad b=YZ,\quad a=Y(Z-10),\quad Q=P+10Y,\\
 F=\frac{cx}{Xz},\qquad G=\frac{cy}{Yz},\qquad
 H=\frac{c\mathcal R}{z},\qquad
 M=DH-G,\quad W=DH-LF .
 \end{gathered}
$$
Here $X,Y,Z,z,a,b$ are small. We have $H>1$ and
$D=10^{t+o(t)}$. The sphere and the word give
$$
 \begin{aligned}
 F^2+G^2&=D^2(H^2-1),\\
 PLF+bG&=DQH+c(H-1).
 \end{aligned} \tag{2}
$$
Equivalently,
$$
 \boxed{F^2+D^2+M^2=2DHM,\qquad
             PW=aDH-bM-c(H-1).} \tag{3}
$$
In particular $M>0$. The quantities $D,F,G,H$ are integral
outside $2,5$ up to small denominators. For $H$ use
$cXY\mathcal R\in\mathbb Z$ from
[the norm denominator](dd-odd-windows.md#growth).
We also have $v_2(H)=0$ by
[the primitive sphere](dd-odd-windows.md#depth).

<a id="curve"></a>

## 2. No free common divisor

By [the scaled conic argument](dd-moving-divisor.md#result),
$F,G,H$ are algebraic over $K(D)$ since $z$ is small.
If $D$ is transcendental, the affine locus with coordinates
$D,F,G,H$ and the torus coordinates and inverses has relative
dimension one. On a smooth model projective over this locus,
the [logarithmic dimension bound](window-torus.md#dimension)
and [subadditivity for curve fibres](window-torus.md#covers)
give a geometric generic curve of genus zero missing one or
two points. Indeed the base after normalization in the relative
constant field has logarithmic dimension at least zero, and
the nonconstant regular function $D$ needs a pole.

We may take the relative constant field to be $K$ after dividing
torus powers. To see this even in the one-point case, take
generators of the finite relative constant extension. Multiply
each by a nonzero Laurent polynomial clearing the leading
coefficient of its algebraic equation. The products satisfy
monic equations over the Laurent ring, so their evaluated
denominators outside $2,5$ have logarithmic size $o(t)$.
Apply the [finite-cover argument](window-torus.md#covers)
to the tuple of these products over the torus. After adjoining
the divided powers use the component selected by the sequence.
The geometric generic curve does not change.

If there is just one missing point, it is rational over $K$.
With two missing points the [relative coordinate lemma](window-units.md#lemma)
shows that they become rational over $F'_0(\mathbb T)$, for
a constant extension of degree at most two after a further
division of torus powers. The lemma can use $D,x$ as its coprime
pair since $x=XzF/c$. We will use just this statement about
the fields of the points.

### A pole shared by $D$ and $H$

At a pole of $D$, consider $F/(DH),G/(DH)$ if $H$ has a
pole too. They are regular there. Otherwise their leading parts
would give a nonzero solution of
$$
                   u^2+v^2=PLu+bv=0
$$
by (2), whereas $J=(PL)^2+b^2\ne0$. Their values then satisfy
$u^2+v^2=1$, $PLu+bv=Q$. Taking the other linear combination
$bu-PLv$ makes
$$
              J-Q^2=(PL)^2-P^2-20YP+Y^2(Z^2-100) \tag{4}
$$
a square over $F'_0(\mathbb T)$.

In fact (4) cannot be a square even over an algebraic closure
of the constants. A rational square root would be Laurent
by integral closure. Specialize the torus along an integral
direction with $P=p s^d$, $L=l s^m$, $d>0$, $m\ge0$,
taking a direction close to the limiting length vector.
If $m=0$, $L\in F_0$ and $L\ge10$. The quadratic in $P$
has nonzero discriminant since
$(L^2-1)(Z^2-100)>100$. Both roots are nonzero, hence simple
after substitution as well. For $m>0$ a square root would
be a polynomial of degree $d+m$. Below degree $2d+2m$
its Taylor series at zero, up to a nonzero constant, is that
of
$$
             \sqrt{1-A s^d-B s^{2d}},\qquad A,B>0,
$$
using the ordering of $F_0$. Every coefficient of index
a positive multiple of $d$ in this series is negative.
There is such an index strictly between $d+m$ and $2d+2m$,
a contradiction.

### A pole of $D$ with finite $H$

Write $h$ for the value of $H$ at this pole.
Now $F/D,G/D$ are regular there by the same leading-part
argument. Their values give a square
$$
                (J-Q^2)h^2-J . \tag{5}
$$

At a rational pole this is impossible for **any** $h\in K$.
Specialize again towards $P=0$ with $L$ bounded, choosing
the direction to keep the terms of a numerator and denominator
of $h$ distinct. If $h$ has a pole along this direction, the
leading coefficient in (5) would make $Z^2-100$ a rational
square after specialization of the small coefficients.
But $(Z^2-100)/4\equiv3\bmod4$. If $h$ has limit $h_0$,
the constant divided by $Y^2$ is
$$
              (Z^2-100)h_0^2-Z^2 .
$$
It is never a rational square, including zero. Indeed divide
by $2^{2\min(1+v_2(h_0),n)}$ for $h_0\ne0$. The term from
$Z^2h_0^2$ vanishes modulo 4, and the two negative squares
give either 2 or 3 modulo 4. The case $h_0=0$ is immediate.
All these rational tests over $F_0$ apply by specialization
along the ultrafilter.

If the poles are conjugate, $D$ has a pole at both missing
points. Thus $H$ has no pole on the completed generic curve
by the first case, so $H\in K$. In particular $h=H$ and
$H$ is Laurent by [Laurent divisibility](window-torus.md#division).
If $k/t$ has positive limit then $H$ grows exponentially
by the length of $y$ and $\mathcal R\ge y/b_2$.
The highest term of (5) in the limiting length direction
is the highest term of $(PLH)^2$. Hence a square root over a quadratic extension
of constants would already be rational over $K$. Indeed
the root is Laurent, its leading coefficient is in $F_0$,
and conjugation cannot negate it. This contradicts the
rational test.

If $k=o(t)$, then $L,H\in F_0$ by the word estimates and
the small denominator of $H$. The quadratic (5) in $P$
has nonzero constant term by the rational test.
Its leading coefficient $(L^2-1)H^2-L^2$ is nonzero since
$L^2-1\equiv3\bmod4$. Its discriminant would vanish only if
$$
                 1/H^2=1-1/L^2-100/Z^2.
$$
Clearing the square denominator $10^{2\max(k,n-1)}$ on the
right gives a number congruent to 3 modulo 4 if $k\ne n-1$,
and to 6 modulo 8 otherwise. Thus (5) has simple nonzero
roots and cannot be a square even after division of powers.
This finishes the proof that $D$ is algebraic over $K$.

<a id="polynomials"></a>

## 3. A full-degree denominator polynomial

Use the [Laurent conclusion](dd-moving-divisor.md#laurent).
In particular $k/t$ has positive limit, and $D,F,G,H$ are
Laurent polynomials after division of powers. The torus has
rank one. Indeed on its positive real orthant the sphere and
word imply
$$
    \Delta=D^2 J+c^2-(DQ+c)^2=D\big(D(J-Q^2)-2cQ\big)\ge0 .
$$
Moreover $D$ stays positive there. Starting from the original
positive signs, a first zero of $D$ would be approached
through positive values with $\Delta<0$. These arguments
can be made over a real closure of $F_0$ by transfer and
the intermediate value property along segments. If $T,L$
were independent, fixing $T$ large and making $L$ small
would give $J-Q^2<0$.

Take a divided torus coordinate $s$ with positive limiting
exponent. Write
$$
       T=10^A s^d,\qquad L=10^B s^m,\qquad
       d,m>0,\qquad A,B\in\mathbb Z . \tag{6}
$$
Here and below we specialize small coefficients to rationals
along the ultrafilter. In particular $A,B$ may depend on
the index. All Laurent polynomials $D,F,G,H$ are ordinary
polynomials by integrality at 2 up to small denominators,
since the lowest term dominates there. The constants $D(0)$
and $H(0)$ are dyadic units by the valuations of $D,H$.
The digit lengths and $\mathcal R\asymp y/b_2+z/c$ give
$$
             \deg D=d,\qquad \deg H=m,\qquad \deg G=d+m .
$$
As $G$ and $DH$ are positive at the evaluated point, their
leading coefficients are positive. Also $F=O(D Z)$ up to
small factors by the [carrier bound](dd-odd-torus.md#results).
The word in (2) gives $\deg F=d$ since the term $DPH$ on
the right has degree $2d+m$. Thus
$$
       M(DH+G)=F^2+D^2,\qquad
       \deg M=d-m,\quad m\le d,\quad \deg W=m \tag{7}
$$
by (3). Since $H(0)^2-1$ is divisible by 8, the first line
of (2) gives $v_2(F(0)),v_2(G(0))\ge1$. Here the valuation
of a sum of two rational squares is at most one above the
smaller valuation of the squares. Consequently $M(0),W(0)$
are dyadic units too.

<a id="weights"></a>

## 4. A critical weight for $H$

We now exclude these polynomial data over $\mathbb Q$.
The argument in this and the next two sections only assumes
(2), (6), the degrees above, and the stated dyadic data.
In particular it does not use (V).

Let $v=v_q$ be the Gauss valuation giving $s$ weight
$(q-A)/d$ and using the valuation at 2 on coefficients.
Thus
$$
 v(P)=q,\qquad \ell=v(L)=u+\kappa q,\qquad
 \kappa=m/d,\quad u=B-\kappa A .
$$
Write $\delta=v(D)$, $h=v(H)$, both nonpositive because
the constants are units. At irrational $q$ the term of
least weight is unique. Write $i_R$ for its index in a
polynomial $R$. Two equal weights give equal indices.
For example $\delta=-1$ is impossible at irrational $q$,
as this would require $i_D=0$. All weight functions of
nonzero polynomials are continuous, piecewise linear and
nondecreasing.

### A square test on the sphere

At an irrational weight we have
$$
 \boxed{\begin{gathered}
        v(F/D),v(G/D)\ge h,\\
        h=0\quad\Longrightarrow\quad v(F/D),v(G/D)>0 .
 \end{gathered}} \tag{8}
$$
If $h<0$ put $A_1=F/(DH)$, $A_2=G/(DH)$, $R=1/H$.
Thus $A_1^2+A_2^2+R^2=1$, $v(R)>0$. If either of the
first two valuations is negative, both are equal and
negative. In
$$
 (1+A_1+A_2+R)^2=2\big(1+A_1+A_2+R+A_1A_2+(A_1+A_2)R\big)
$$
the product $2A_1A_2$ alone leads. Its weight is
$1+2v(A_1)$, impossible since no rational function has
weight $1/2$ here. If $h=0$, use $A_1=F/D$, $A_2=G/D$,
$R=H-H(0)$, so $v(R)>0$. If one of the first two
valuations is nonpositive then both are equal and
nonpositive, by (2) and the oddness of $H(0)$.
Now in
$$
 (A_1+A_2+R)^2=H(0)^2-1+
      2\big(H(0)R+R^2+A_1A_2+(A_1+A_2)R\big)
$$
again only $2A_1A_2$ leads. This proves (8).

### The position where $h$ reaches zero

Let $q_0$ be the least real $q$ with $h(q)=0$. It exists
since $H$ has degree $m>0$ and unit constant. We show that
either

* $q_0=0$, $u\le0$, with $i_H=m$ immediately below zero, or
* $q_0=1$, $u=-\kappa$, $\delta(1)=-1$ and $i_H=m$
  immediately below one.

First, by (8),
$$
              v(F),v(G),v(M)\ \ge\ \delta+h . \tag{9}
$$
If $q<0$, or if $q>0$ and $\delta<-1$, the term $DQH$
leads in the expression $PLF=DQH+c(H-1)-bG$.
Indeed $\delta+\min(q,1)<0$ and $n>1$. More generally the
same applies whenever $\delta+\min(q,1)<0$. Hence
$$
               v(F/D)=h+\min(q,1)-q-\ell . \tag{10}
$$
Together with (8) this gives $\ell\le0$ for $q<0$, so
$u\le0$. It also gives $q+\ell\le\min(q,1)$ whenever
$\delta+\min(q,1)<0$, with strict inequality for $h=0$.
Whenever $h>-1$ and $v(F/D)>0$ we also have
$$
              v(M/D)=0,\qquad i_D=i_M\le d-m . \tag{11}
$$
In fact for $S=M/D$ the first equation of (3) becomes
$$
                    S^2+1+(F/D)^2=2HS . \tag{12}
$$
Either sign of a nonzero valuation of $S$ is impossible
under those two strict inequalities.

If $q<0$ and $h=0$, (8), (10) and (11) apply.
The weight of $PW$ is at most $q<0$. In
$PW=aDH-bM-c(H-1)$ only the term $aDH$ could lead,
since $v(bM)>v(aDH)$. But $i_D+i_H\le d-m<d$.
Thus $q_0\ge0$.

For $h<0$ the word for $W$ gives the following alternatives,
since $v(a)=1$ and (9) keeps $bM$ above $aDH$.
$$
 \begin{array}{c|c|c}
 &q+v(W)&d+i_W\\ \hline
 \delta<-1&1+\delta+h&i_D+i_H\\
 \delta>-1&h&i_H
 \end{array} \tag{13}
$$
The second row forces $i_H=m=d$, $i_W=0$, $h=q<0$.
In the first row, whenever (11) holds we must have
$i_D=d-m$, $i_H=m$, $i_W=0$, and so
$q=1+\delta+h<0$. If $q_0=0$, then for $q<0$ close to zero
we have $h\ge\kappa q$ and $v(F/D)=h-u-\kappa q\ge0$.
Equality requires $i_H=m$ there, by the slope of $h$.
Strict inequality implies (11), again forcing $i_H=m$
just below zero. This proves the first alternative.

Suppose $q_0>0$. Immediately below $q_0$ we must have
$\delta<-1$ and $v(F/D)\le0$, by (13). Yet the quantity
$\min(q,1)-q-\ell$ in (10) is nonnegative by the two
bounds in (8) and (10). It must tend to zero at $q_0$.
If $q_0<1$, then $\ell(q_0)=0$ and $\delta(q_0)\le-1$.
Immediately above $q_0$ we would still have
$\delta+q<0$ but $\ell>0$, contradicting (8) and (10).
If $q_0>1$ the quantity has slope
$-1-\kappa$, whereas $h$ has slope at most $\kappa$.
Then $v(F/D)>0$ immediately below $q_0$, also impossible.
Thus $q_0=1$ and $u=-\kappa$. The same comparison of
slopes on the left of 1 gives
$$
            h=\kappa(q-1),\qquad i_H=m,\qquad v(F/D)=0
                    \qquad(q<1\text{ close to }1). \tag{14}
$$
Finally $\delta(1)=-1$, since $\delta<-1$ immediately
above 1 would contradict $q+\ell\le1$. This proves the
claimed alternatives.

### The first alternative with $u<0$

If $q_0=0$, then $h=\kappa q$ for **all** $q<0$, since
the highest index already leads just below zero. Suppose
first $u<0$. At $q=-1/\kappa$ the reduction of $2H$ is a single monomial
of positive degree $m$. Here one rescales $s$ by a constant
of the prescribed rational valuation in an algebraic
extension of $\mathbb Q_2$, keeping an indeterminate $\xi$
of valuation zero. Also $v(F/D)=-u>0$ by (10) and
continuity, and $v(S)=0$ by (11) and continuity. Reducing
(12) gives
$$
          \bar S+1/\bar S=\lambda \xi^m,\qquad\lambda\ne0 .
$$
A zero or a pole of the rational function $\bar S$ at any
finite point would be a pole on the left, over an algebraic
closure of the residue field. This would make $\bar S$
constant, a contradiction.

### The first alternative with $u=0$

Here $\ell=\kappa q$ for all $q$. Thus $\delta(0)=0$,
since otherwise $\delta+q<0$ for small positive $q$
would force $\ell\le0$. Immediately below zero the
second row of (13) applies, so $m=d$, $L=T$,
$v(W)=0$ and $M$ is a constant unit. Also $v(F/D)=0$
there by (10).

Rescale $s=2^{-A/d}\xi$ at $q=0$ and put $r=\xi^d$.
All of $D,H,F,M,W$ have integral coefficients in the
valuation ring, and $P,L$ are odd rational units times
$r$. We use congruences modulo 2 and 4 coefficientwise,
requiring valuations at least 1 and 2 respectively.
In (3) we get $rW\equiv H-1$ modulo 2.
Since $\deg H=d$ and $W(0)$ is odd, this gives
$W\equiv1$, $H\equiv1+r$. Put $I=F-D-M$.
From $W=DH-LF$ we now get
$$
                 D\equiv1+r+rI\pmod 2 .
$$
As $\deg D=d$ and $I(0)$ is even, $I\equiv0$ modulo 2.
Thus $D\equiv1+r$, $F\equiv r$ and $M\equiv1$.
In the first identity of (3) modulo 4 the left side is
$r^2+(1+r)^2+1$ and the right side is $2(1+r)^2$,
whose difference is $-2r$, impossible. Here the
substitutions modulo 4 are valid because a congruence
modulo 2 is preserved modulo 4 on squaring.

<a id="corner"></a>

## 5. Reduction at weight one

Retain $q_0=1$, $u=-\kappa$, $\delta(1)=-1$. First we
check that $v_1(M)=-1$. At irrational $q<1$ sufficiently
close to 1, (14) says $F/D$ leads with an odd rational
constant $r$. Write $F/D=r+I$, $v(I)>0$.
The equation (12) with $h>-1$ gives $v(S)>0$,
since $1+r^2$ has valuation one. In fact $h+v(S)\le0$.
Otherwise
$$
              (I+S)^2=-(1+r^2)-2rI+2IS+2HS
$$
has valuation one, impossible for a rational function
square at an irrational weight. As $q$ increases to 1
this proves $v_1(S)=0$.

Rescale $s$ to $2^{(1-A)/d}\xi$ as above, now at weight one.
Write $\mathcal O$ for the valuation ring and $\mathfrak m$
for its maximal ideal. The polynomials
$$
 E=2D,\qquad N=2M,\qquad U=2F,\qquad V=2W,\qquad H
$$
all have valuation zero. For $V$ use (13) from below 1.
An overbar denotes reduction modulo $\mathfrak m$.
All reduced coefficients are in $\mathbb F_2$ since they
come from rational coefficients scaled by powers of 2.
We have $\bar H(0)=1$, $\deg\bar H=m$, and
$\bar E,\bar N,\bar U,\bar V$ have zero constants.
Write $r=\xi^m$. Then $P/2$ is an odd rational unit times
$\xi^d$ and $L$ is an odd rational unit times $r$, by
$B=(A-1)m/d$. In particular **every coefficient at an
index divisible by $m$ has integral valuation** if nonzero.

The three identities to use are
$$
 \begin{aligned}
  U^2+E^2+N^2&=2EHN,\\
  V&=EH-LU,\\
  (P/2)V&=(a/2)EH-(b/2)N-c(H-1).
 \end{aligned} \tag{15}
$$
Thus
$$
 \bar U=\bar E+\bar N,\quad
 \xi^d\bar V=\bar E\bar H+\bar H+1,\quad
 (1+\xi^d)\bar V=\bar H+1+r\bar U .
$$
Since $\deg V=m$, $\bar U(0)=0$ and $\bar V(0)=0$,
comparison up to degree $m$ gives
$$
 \bar V=\bar H+1,\qquad \bar U=\xi^{d-m}\bar V,\qquad
 \bar E\bar H=(1+\xi^d)(\bar H+1).
$$
Consequently $\bar H$ divides $1+\xi^d$. Put
$C=(1+\xi^d)/\bar H$. The nonzero polynomial
$\bar N=(\bar H+1)(C+\xi^{d-m})$ has degree at most $d-m$,
so $d\ge2m$ and $\deg(C+\xi^{d-m})\le d-2m$.
In the product $\bar H C=1+\xi^d$ the terms of degree
strictly between $d-m$ and $d$ now give $\bar H=1+r$.
Divisibility by $1+\xi^m$ implies $m\mid d$ by polynomial
division. We have obtained
$$
 \begin{aligned}
  d=jm,\quad j\ge2,\qquad
  &\bar H=1+r,\quad\bar V=r,\quad\bar U=r^j,\\
  &\bar E=r+\cdots+r^j,\qquad \bar N=r+\cdots+r^{j-1}.
 \end{aligned} \tag{16}
$$

### A second precision

From now on congruences modulo $2$ and $4$ mean valuations
at least 1 and 2 coefficientwise. Set
$$
          I=U-E-N .
$$
The sphere in (15) gives
$$
 I^2+2\big((H+1)E-U\big)I+
          2\big(U^2+(H+1)E(E-U)\big)=0 . \tag{17}
$$
In particular $v_1(I)\ge1/2$. At degree $2d-2m$
the coefficient of $I^2$ has valuation at least 2.
Indeed the diagonal uses index $d-m$ with integral
valuation, and every mixed term has a factor 2.
Divide (17) at this degree by 2 and reduce modulo
$\mathfrak m$. The required vanishing is that of the
coefficient of $r^{2j-2}$ in
$$
        r^{2j}+r\bar E\bar N
        =\bar N^2+r\bar E ,
$$
where $r\bar N=\bar E+r$ was used. For $j\ge4$
this coefficient is 1. Hence $j=2$ or $j=3$.

<a id="last"></a>

## 6. Excluding both remaining ratios

The last two equations of (15) give, now modulo 2,
$$
        (1+r^j)V\equiv H-1+rU .
$$
Again the comparison up to index $m$ works, since
$U(0),V(0)$ are divisible by 2. We get
$$
      H\equiv 1+V,\qquad U\equiv r^{j-1}V,\qquad
      EH\equiv(1+r^j)V\pmod 2 . \tag{18}
$$
Let $P_1=V-r$. Its degree is at most $m$ and its top and
constant coefficients are divisible by 2 by (16) and
integrality of the endpoint valuations.

In fact $v_1(P_1)\ge1/2$. To check this, use (18) modulo
the ideal of coefficients of valuation at least $1/2$.
Here $U=E+N$, so
$$
       H N\equiv V(1+r^{j-1}+r^{j-1}P_1).
$$
The left side has degree at most $d$. If $P_1$ had any
coefficient nonzero in this quotient, let $i$ be the
largest such index. Then $0<i<m$. The coefficient of
$V P_1$ at $m+i$ equals the coefficient of $P_1$ at
$i$ in the quotient, since $V=r+P_1$. The right side
would have a nonzero coefficient at $d+i$, impossible.

### The ratio $j=3$

Work in $(\mathcal O/2\mathcal O)[\xi]$.
Here $P_1^2=0$ and by (18) the polynomial $H=1+V$
divides $1+r^3$, since $H,V$ differ by 1. Modulo $H$
we have $r=1+P_1$, so $1+r^3=P_1$. Hence $H$ divides
$P_1$. Since $H$ is monic of degree $m$ and $P_1$
has smaller degree in this ring, $P_1=0$. It follows that
$V,H,U,E$ agree with (16) modulo 2, the last by cancelling
the monic $H$. Thus $I$ has degree at most $2m$ modulo 2.
Substitution in (17) gives
$$
                   I^2+2(r^2+r^4)I+2r^3\equiv0\pmod4 .
$$
If $i$ is the greatest index at which $I$ has valuation
below 1, then $0<i\le2m$ since its constant is divisible
by 2. At $4m+i$ only $2r^4I$ can contribute modulo 4.
In fact one may truncate $I$ above $i$ before squaring
modulo 4. This is impossible, and with all coefficients
divisible by 2 the term $2r^3$ itself is impossible.

### The ratio $j=2$

By (18), modulo 2,
$$
 H\equiv1+r+P_1,\quad U\equiv r^2+rP_1,\quad
 E\equiv r+r^2+P_1 .
$$
For the last equality multiply by $H$ and use $P_1^2\equiv0$.
Write $N=r+P_2$. Then $I\equiv(1+r)P_1+P_2$ modulo 2,
and $v_1(P_2)\ge1/2$. Substituting in (17) gives
$$
 (1+r^2)P_1^2+P_2^2+2r^3P_2+2r^3+2r^2P_1
                  \equiv0\pmod4 . \tag{19}
$$
Indeed the coefficient multiplying $2I$ reduces to $r^3$
up to multiples of $P_1$, which vanish against $I$ modulo 2.
The last parenthesis in (17) is
$r^3+(r^2+r^3+r^4)P_1$ modulo 2. The mixed term in
squaring $(1+r)P_1+P_2$ vanishes modulo 4.

Below index $2m$ the congruence (19) reads
$(P_1+P_2)^2\equiv0$ modulo 4. Since every mixed term
vanishes modulo 4, all coefficients of $P_1+P_2$ below
index $m$ are divisible by 2. Their top coefficients are
also divisible by 2 by (16) and integral valuations.
Thus $P_2\equiv P_1$ modulo 2. Substitute back in (19)
and cancel $r^2$ to obtain
$$
           P_1^2+2(1+r)P_1+2r\equiv0\pmod4 .
$$
At index $m$ the linear terms vanish modulo 4.
Thus $m$ must be even and the coefficient at $m/2$
has valuation $1/2$. If a coefficient at any $0<i<m$
has valuation $l<1$, comparison at index $i$ requires
$i$ even and the coefficient at $i/2$ to have valuation
$(1+l)/2<1$. This infinite descent is impossible.
It excludes the last polynomial case and proves (1).

<a id="long"></a>

## 7. Long last numerators and the lower range of the surplus

Still assuming (V), on any sequence with $t\to\infty$ and
$\log(XY)=o(t)$ we obtain
$$
                \boxed{\liminf k/n\ge3/2.} \tag{20}
$$
In particular (1) also holds with $k$ replacing $n$.
There is a stronger inequality at high dyadic depth below.

Pass to a subsequence with $\eta=\lim n/t$, $\lambda=\lim k/t$.
By (1), $\eta>0$. We have $\eta\le1+\lambda$ from $n_2>0$.
Use the torus of $T,L,Z$, now with $Z$ of positive limiting
exponent. Keep $P,b,Q,J$ from Sections 1 and 2 but **omit
the division by $z$** in the three other coordinates, writing
$$
        F=cx/X,\qquad G=cy/Y,\qquad H=c\mathcal R .
$$
They have small denominators as before. Thus
$$
 F^2+G^2+D^2 z^2=D^2 H^2,\qquad
 PLF+bG=DQH+c(H-z). \tag{21}
$$

### A necessary nonreal curve

If $D$ is algebraic over the torus then
[the Laurent conclusion](dd-moving-divisor.md#laurent) gives
$\eta=0$. Otherwise use the locus of $D,[F:G:H:z]$ and
the torus. By [projective algebraicity](dd-moving-divisor.md#result)
it has relative dimension one. We can apply
[the argument of Section 2](#curve) to a smooth model
projective over the affine coordinates $D$ and the torus,
keeping the projective point in the model. In particular
after a fixed division we have relative constant field
$K=F_0(\mathbb T)$. The geometric generic curve has one
or two missing points. The same argument works on adjoining
any further affine coordinates in this field of functions
with small evaluated denominators.

At a pole of $D$ take the value of the projective point
$[F/D:G/D:H:z]$, denoted by $[u:v:h:w]$. Then
$$
           u^2+v^2+w^2=h^2,\qquad PLu+bv=Qh .
$$
These equations have no point over a field of rational
functions on the torus over ordered constants. Indeed
towards $T=Z=0$ with $L$ bounded one has $J<Q^2$, so
Cauchy–Schwarz rules out a point on a real open box.
A rational point over the function field would specialize
on a nonempty part of that box. Thus there are two missing
points, both poles of $D$, conjugate over a **nonreal**
quadratic extension of the constants by the
[relative coordinate lemma](window-units.md#lemma).
For the coprime pair in that lemma one may use $D,1$.

Moreover $H/z$ is nonconstant along the curve. If it
were $h_0\in K$, then $w\ne0$ at either pole. In fact
$h=h_0w$, and $h=w=0$ forces $u=v=0$ as $J\ne0$.
As in (5) the expression
$$
                (J-Q^2)h_0^2-J
$$
would be a square over the nonreal constant extension
of $K$. It is strictly positive at the sequence in the
given ordering, by (21), $H>z$ and Cauchy–Schwarz.
Thus its square root belongs to $K$ already, since a
nonzero purely imaginary element has negative square.
This is impossible on the same open box.

<a id="wronskian"></a>

### Integral derivatives of projective coordinates

Use the [two-point derivative](window-curve.md#form)
$`\partial=s\,d/ds`$ on the geometric generic curve with
its two missing points at zero and infinity in the
parameter $s$. We use it only on functions on the curve.
In particular the expression
$$
                \mathcal B=H^2\partial(z/H)
$$
does not differentiate the common scale of the four
evaluated coordinates. It is nonzero and $\mathcal B^2$
is rational at evaluation, since the derivative changes
only by a sign under conjugation. We claim
$$
              \log_{10}|\mathcal B|_\infty\ge-o(t). \tag{22}
$$

Here and below, for any nonzero function $f$ on the
curve at the generic point, the
[local derivative estimate](window-curve.md#height) gives
$|\partial f|_v\le |f|_v\exp(o(t))$ for $v\in S$.
Thus at 2 and 5 the denominator losses of $\mathcal B^2$
are small by using $z/H$ and the evaluated $H,z$.

For clarity, outside $S$ the same small-denominator
argument works with projective coordinates. Where the
squared volume form of [the derivative lemma](window-curve.md#form)
is nonvanishing, $\partial$ up to sign is regular locally
after taking an étale square root of the form. Thus on
each projective chart with pivot $p$ among $F,G,H,z$ the
square of
$$
             (H/p)\partial(z/p)-(z/p)\partial(H/p)
$$
is regular on that open part. These squares are local
expressions of a rational section of the fourth power of
the pulled-back hyperplane bundle. Its poles on the open
model are bounded by a fixed multiple of the zeros of
the squared volume form. The proof of
[the height estimate (2)](window-curve.md#height) therefore
bounds their evaluated cost outside $S$ by $o(t)$.
Explicitly, in the divisor comparison of that proof
replace the rational function by this section and take
the local expression in a pivot of largest absolute value
at each prime. The integral projective model uses that
trivialization at the reduction. The same base and affine
infinity divisors cover errors on the completion, and
the zeros of the form have total outside contribution
$o(t)$. Multiplying back by $p^4$ costs only the small
denominators of the original four coordinates.
This proves the outside assertion and (22) by the product
formula.

### The estimate at infinity

Suppose $\lambda<3\eta/2$. Write the exponent of a positive
quantity $R$ for the limit of $`(\log_{10}R)/t`$, passing
to subsequences when necessary. The length of $y$, the
bound $x/b_1\ll\mathcal R/L$ and (21) give the following
exponents:
$$
 \begin{array}{c|cccccc}
       &D&z&H&F&G&H-z\\ \hline
       &1&\eta&\eta&\le 1+\eta-\lambda&1+\lambda-\eta&
                \le\max(\eta-2\lambda,\,2\lambda-3\eta).
 \end{array}
$$
Indeed $H\asymp z$ since $\lambda<2\eta$, and positivity
in the word gives $PLF\ll DQH$. The sphere gives the last
upper bound by division by $D^2(H+z)$. The last exponent
must be nonnegative because
$H-z$ is positive of small denominator. Thus
$\lambda\le\eta/2$.

The important term in the next equation lies on the torus,
so it has zero relative derivative. Write
$$
   (z/H)^2=1-(G/(DH))^2-\left(\frac{Q}{PL}\right)^2(1+\gamma)^2,
   \qquad
   \gamma=\frac{c(1-z/H)-bG/H}{DQ} .
$$
The two terms in $\gamma$ have exponents at most
$-2-2\lambda$ and $\lambda-1-\eta$, respectively.
Their derivatives have the same upper bounds by the
local estimate. Differentiate the displayed identity
and use $z/H$ of exponent zero. We get
$$
 \limsup\frac{\log_{10}|\mathcal B|_\infty}{t}
 \le\max\big(2\lambda-2\eta,\quad
                 2\eta-2-4\lambda,\quad\eta-\lambda-1\big). \tag{23}
$$
By (22) and $\eta\le1+\lambda$ this leaves only
$\eta=1+\lambda$.

Here (23), (22) and the denominator bounds put
$\mathcal B^2$ in $F_0$. Even though the absolute
numerator scale need not belong to the function field
of the curve, we can adjoin the affine coordinates
$p^4/\mathcal B^2$ for each $p$ among $F,G,H,z$.
They are functions on the curve and their evaluated
denominators outside $S$ are small. Neither of the two
missing points can return, since $D$ has a pole at
both. Thus no additional points can be removed, by the
same logarithmic dimension bound.

Over a real closure of the ordered relative constant
field the completed genus-zero curve has a real point
by transfer from the generic point. Its real locus is
a projective line since the two omitted points are
nonreal. At all its real points $D$ is positive. In fact
it is positive at some point, and
$D(D(J-Q^2)-2cQ)\ge0$ as before prevents a first zero.
Consequently $H$ is a valid projective pivot by (21).
The function $z/H$ must have a critical point on this
real projective line, by taking an extremum in its two
closed bounded charts. This property of a rational
function without real poles holds over real closed
fields by transfer. The relative vector field
$\partial$ is regular there, so $H^4/\mathcal B^2$
would have a pole at this point, a contradiction.
This finishes (20).

<a id="angle"></a>

## 8. An inequality involving both finite places

Continue with $\log(XY)=o(t)$ under (V). Use the notation
of Section 7 and write
$$
 \alpha_2=\log_{10}2,\qquad \alpha_5=\log_{10}5,\qquad
 w=v_2\big(5(10^t b_1+b_2)+c\big).
$$
Pass to a subsequence with convergent ratios and define
$$
 \sigma=\lambda-2\eta,\qquad
 e_2=\lim\frac{\min(w,2n)}t,\qquad
 e_5=\lim\frac{v_5(D)}t .
$$
The following inequality is strict:
$$
 \boxed{\alpha_2 e_2+\alpha_5 e_5<
 \begin{cases}1&\sigma\le0,\\ |1-\sigma|&\sigma>0.\end{cases}} \tag{24}
$$
Thus the direction $k=t+2n+o(t)$ is impossible at
**every** depth. On the two high ranges use $e_2=2\eta$.

Consider the projective Wronskian
$$
              \mathcal C=\frac{G^2}{D}\,\partial(F/G).
$$
Its square again has small denominator outside $S$.
Here are the details of the extra division by $D$.
On the geometric generic curve a zero of $D$ cannot
be a zero of the projective coordinate $F$ or $G$.
As in [the coprimality argument](window-units.md#lemma)
one can remove the common zero locus while keeping
the logarithmic dimension bound. The local contributions
of each common ideal outside $S$ are small, since $D,x$
and $D,y$ are coprime pairs and the factors changing
coordinates and clearing denominators have small height.
The generic curve cannot lose another point. Moreover
on $D=0$ with $F,G$ units in a projective chart, the identity
$$
             (F/G)^2+1=D^2\big((H/G)^2-(z/G)^2\big)
$$
makes $\partial(F/G)/D$ regular where the squared volume
form is nonzero. Thus in the
[projective chart argument](#wronskian) any remaining
poles are covered by the zeros of the form and the common
ideals. More precisely one may resolve these ideals
and add fixed multiples of their effective pullbacks in
the divisor comparison, as in [the vertical calculation](window-units.md#vertical).
This proves the denominator bound. Also $F/G$ cannot be
a relative constant since at a zero of $D$ its square
equals $-1$, impossible for an element of $K$. Such a
zero exists since $D$ is nonconstant with both missing
points poles. In particular $\mathcal C\ne0$.

At 2, by [the dyadic content](dd-odd-windows.md#depth),
$$
       v_2(\mathcal C)\ge v_2(FG)-o(t)\ge\min(w,2n)-o(t).
$$
At 5 with $5\nmid D$ we have $v_5(\mathcal C)\ge-o(t)$.
If $5\mid D$, then $v_5(F),v_5(G)=o(t)$ by coprimality.
Differentiation of the last displayed identity for $F/G$
gives $v_5(\partial(F/G))\ge2v_5(D)-o(t)$, using
the local derivative estimate on each term. Consequently
$v_5(\mathcal C)\ge v_5(D)-o(t)$ in both cases.

When $\sigma\le0$ the elementary size estimate at infinity
from (21) gives $|FG/D|\le10^{t+o(t)}$ and this bounds
$|\mathcal C|$ up to a factor $10^{o(t)}$. When $\sigma>0$,
the exponents of $H,G$ are $\lambda-\eta,1+\lambda-\eta$
respectively, and that of $F$ is at most $1-\eta$. We have
$$
  (G/(DH))^2=1-(F/(DH))^2-(z/H)^2,\qquad
  PL F/G=Q DH/G-b+c(H-z)/G .
$$
The first identity gives an upper exponent $-2\sigma$
for $\partial(DH/G)$ by the local estimate and
$G/(DH)$ of exponent zero. The right side of the
second identity therefore has derivative of upper
exponent $\max(1-2\sigma,-1)$. The factor $G^2/(DPL)$
has exponent $\sigma$, so $|\mathcal C|$ has upper
exponent $|1-\sigma|$. These bounds and the product
formula prove (24) with a weak inequality.

If equality holds, $\mathcal C^2$ has both numerator
and denominator of small logarithmic size **outside**
$S$. Thus adjoining the affine coordinates
$p^4/\mathcal C^2$ for the same four pivots is again
permitted. However
$$
                  \frac{F}{PLF+bG}
$$
has no real pole on the completed curve, since $D>0$,
$H\ne0$, $|z/H|\le1$ and (21) holds. A critical point
would make $(PLF+bG)^4/\mathcal C^2$ have a pole there,
which is impossible by using any nonvanishing pivot.
This proves strictness.

<a id="strips"></a>

## 9. Two unconditional bounds for fixed ratios

Without (V), assume $X,Y,n$ bounded. For each fixed $A>0$
there are only finitely many lifts satisfying either
$$
                  k\le A\qquad\text{or}\qquad
                     |k-(t+1)|\le A . \tag{25}
$$
In fact the same conclusion holds for $k\ge t+1-A$.
The constants are ineffective.

Return to the normalized variables of Section 1, including
the divisions by $z$. Assume infinitely many lifts and pass
to fixed $X,Y,n,c,z$. We may take $t\to\infty$ by the
[word estimates](dd-odd-torus.md#results). Here
$$
       D\asymp T,\quad H\asymp L,\quad G\asymp TL,\quad
             F\ll T,\quad M\ll T/L,\quad W\ll L .
$$
Use (7) for the bound on $M$, meaning just its product
identity, and (3) for $W$. All these variables have bounded
denominators. Since $M>0$, this already gives $L\ll T$.

If $k$ stays bounded, fix $L,H,W$. Then
$$
      F=(DH-W)/L,\qquad
      bG=PW+10YDH+c(H-1).
$$
Substituting in (2) gives a quadratic equation for $D$
over $\mathbb Q(T)$, with leading coefficient
$$
                1-H^2(1-1/L^2-100/Z^2)\ne0
$$
by the congruence after (5). By
[the one-parameter expansion argument](a1-slope-directions.md#expansion)
the integer $D$ is a polynomial in a divided decimal power
along a subsequence. Thus $G/D$ has a rational limit $v$ at
infinity and $F/D$ tends to $H/L$. But the sphere would give
$$
                (L^2-1)H^2=L^2(1+v^2),
$$
impossible since $L^2-1\equiv3\bmod4$.

In the other case take $L/T$ fixed, a power of 10.
Now $M$ is bounded. There is a second bounded quantity
with bounded denominator:
$$
       J_1=aF-(P/L)W=\frac{bM+c(H-1)-aW}{L}.
$$
Use the first expression for the denominator and the
second for the size. Fix $M,J_1$. Then
$$
 \begin{aligned}
  aW&=bM+c(H-1)-LJ_1,\\
  aF&=(P/L)W+J_1,\qquad aDH=PW+bM+c(H-1).
 \end{aligned}
$$
In particular $W,F,DH$ are affine in $H$ over $\mathbb Q(T)$.
Multiply the first equation of (3) by $H^2$ and substitute.
This gives a quartic polynomial in $H$ with leading coefficient
$(Pc/(La^2))^2\ne0$, from $F^2H^2$.
The same one-parameter argument now gives $H$ as a polynomial
in a divided power, since its denominator is bounded.
The other variables are rational functions of that power
and hence polynomials by bounded denominators. Indeed the
proper fraction in polynomial division tends to zero and
still has bounded evaluated denominator.

The identities hold as polynomials since they hold at
infinitely many arguments. Their degrees and dyadic constants
are those of Section 3, directly by the sizes and valuations
of the evaluated numbers. This contradicts the unconditional
[dyadic argument](#weights) and proves (25).
