# A1. Bounds for pure equal prefixes with $\delta>g$

Use the [pure equal-prefix notation](a1-balanced-windows.md#pure).
We consider $b_1=b_2=10^e$ with $e\ge1$, $b_3=10^{e+\delta}j$,
$(j,10)=1$, and **$\delta>g$**. In particular this covers $g=1$
by [A1-K06](a1.md#a1-k06). The result below concerns arbitrary
exponents and uses no finite table. The [complementary sign argument](#small-k) also gives an effective bound at small $k$ when the part of $j$ dividing $H-a_3$ is bounded.

<a id="result"></a>

## 1. Two bounds for moving exponents

Put $r=\mathrm{digits}(j)=2\delta-e$ and $t_+=\max(t,0)$.
We prove two effective bounds,

$$
 \boxed{\begin{aligned}
 \delta&\ll 1+g+(e+1-\delta)+(2\delta-k)_+,\\
 \delta&\ll 1+g+r+(e+1-k)_+ .
 \end{aligned}} \tag{1}
$$

Sections 2–4 prove the first inequality. The
[second inequality](#other-end), restated as (10), treats the
other end of the divisor range. In particular it bounds all
exponents for fixed $g$ and fixed $r$ when $k\ge e$.

By the first inequality, for **each fixed $g$ and fixed $e-\delta$**,
the entire range $k\ge 2\delta$ is effectively bounded.
Even $k\ge2\delta-o(\delta)$ is impossible along an unbounded
sequence with $e-\delta=o(\delta)$ and $g=o(\delta)$.
We also give the more precise two-sided estimate

$$
 \boxed{\delta\le 66(e+1-\delta+g)+16|k-2\delta|+O(1).} \tag{2}
$$

For $g=0$, (2) and the first line of (1) follow from the stronger
[explicit bound (8c)](a1-balanced-windows.md#moving-band).
In Sections 2–4 take $g\ge1$. All constants implied by $\ll$ and $O$ are
absolute and effective. The proof first treats a band around $2\delta$.
The part far above $2\delta$ uses an extra divisibility argument.

### Variables and identities

Set

$$
 E=10^e,\quad M=10^\delta,\quad G=10^g,\quad Z=10^k,\quad
 N=10E/M,\quad D=NG,\quad h=(10E+1)/j,\quad \rho=M^2/Z.
$$

By [A1-K05 to K07](a1.md#a1-k05), $m_3=3\delta$ and $h$ is
integral. Since $e+\mathrm{digits}(j)=2\delta$ and $j\le10E+1$,
we have $\delta\le e+1$. Thus $N$ is an integer, $D\ge10$, and

$$
 hj=NM+1,\qquad 1/10\le Ej/M^2<1,\qquad N^2/10<h<2N^2.
$$

Write $x=a_1$, $y=a_2$, $q=EMj$, $F=1+hM^2$, $H=q\mathcal R$.
Then $10^{n_2}=DM Z$ and $10^{n_3}=M^3/G$. By
[the second-coordinate gap](a1-balanced-windows.md#pure),

$$
 DM/10\le x<1.1DM,\qquad 0<V=H-Mjy<6GM\rho .
$$

Define two integers

$$
 W=DMZx-(DM+G-1)y,\qquad K=M^2 W-G j y .
$$

The word $FH=(M^3/G)(DMZx+y)+a_3$ gives
$MK=G(FV-a_3)$. Substituting $a_3=FV-MK/G$ in
$V(2Mjy+V)=(Mjx)^2+a_3^2$ yields

$$
 G^2 h(hM^2+2)V^2-2GM(W+hK)V+K^2+G^2j^2 x^2=0. \tag{3}
$$

Here we used $FK+Gjy=M^2(W+hK)$. In particular,

$$
 |K|\ll D^2 M^2\max(1,\rho),\qquad
 M\mid G^2(2h^3V^2+x^2+y^2). \tag{4}
$$

The estimate uses $0<a_3<M^3/G$. The divisibility follows by
multiplying (3) by $h^2$ and using $hj\equiv1\bmod M$.

<a id="division"></a>

## 2. Expressing the two numerators as polynomial values

Put

$$
 c=(G-1)/D,\quad b=1/h,\quad
 f(T)=T^3+cT^2+bT+b/N,\quad P(T)=T^2-cT+c^2-b.
$$

Ordinary division gives

$$
 \begin{aligned}
 T^5-f(T)P(T)&=\alpha T^2+\beta T+\gamma=:r(T),\\
 \alpha&=-c^3+2cb-b/N,\quad
 \beta=b^2-bc^2+cb/N,\quad \gamma=b(b-c^2)/N .
 \end{aligned}
$$

The two nonvanishings needed below are

$$
 \alpha=\frac{\omega}{hD^3},\qquad
 \omega=(G-2)D^2-h(G-1)^3\ne0,\qquad
 \beta-c\alpha=c^4-3bc^2+b^2+2bc/N\ne0. \tag{5}
$$

Indeed $\omega$ is a unit at 5. In the last expression $c^4$
has uniquely smallest 5-adic valuation since $5\mid G$ and $5\nmid h$.

By definition $K=D(M^5x/\rho-f(M)y)$. Put

$$
 v=\rho y-P(M)x,\qquad x_1=v/\alpha,\qquad x_0=x-Mx_1.
$$

We have the exact formulas

$$
 \begin{aligned}
 v&=\frac{r(M)x-\rho K/D}{f(M)},\\
 \alpha x_0&=v(c+b/M+b/(NM^2))
    -(\beta/M+\gamma/M^2)x+\rho K/(DM^2). \tag{6}
 \end{aligned}
$$

Use these **fixed rational coefficients at the given lift** to define

$$
 \begin{aligned}
 X(T)&=x_1T+x_0,\qquad Y(T)=(P(T)X(T)+v)/\rho,\\
 j_T&=(NT+1)/h,\\
 W_T&=DT^3X(T)/\rho-(DT+G-1)Y(T),\\
 K_T&=T^2W_T-Gj_T Y(T)
      =D\big(r(T)X(T)-f(T)v\big)/\rho .
 \end{aligned} \tag{7}
$$

Their values at $M$ are $x,y,j,W,K$ respectively. Since
$\alpha x_1=v$, the cubic term of $K_T$ cancels. Thus
$\deg K_T\le2$ and also $\deg W_T\le2$ by (7).

### Sizes and denominators

Write $R=10^{|k-2\delta|}=\max(\rho,1/\rho)$.
For a polynomial use the maximum absolute coefficient as its size.
Since $f(M)\ge M^3$ and the coefficients of $r$ are bounded,
(4) and (6) give

$$
 |v|+|\alpha x_0|\ll D R^2,\qquad
 |x_1|+|x_0|\ll D^6 R^2/|\omega|.
$$

The denominator of $v$ divides $hD^2$ times the denominator
of $\rho$. Hence the denominators of $x_1,x_0$ divide
$|\omega|$ times that same denominator. It follows from (7)
that $L=h^2D^2 R|\omega|$ clears $X,Y,W_T,K_T,j_T X$.
In fact $1/\rho$ cancels the extra denominator when $\rho=1/R$.

We have $|\omega|\ll D^3$, $L\ll D^9 R$.
Equation (7) bounds the size of $Y$ by $O(D^6 R^3/|\omega|)$,
and the sizes of $W_T,K_T,Gj_T X$ by $O(D^7 R^3/|\omega|)$.
Thus each of $LW_T,LK_T,LGj_T X$ has size $\ll D^{13}R^4$.

<a id="elimination"></a>

## 3. A bound on both sides of $k=2\delta$

Take the integral quadratic from (3) with variable $U$ in place
of $LV$,

$$
 Q(T,U)=G^2 h(hT^2+2)U^2-2GTL(W_T+hK_T)U
            +(LK_T)^2+(LGj_T X(T))^2 .
$$

Then $Q(M,LV)=0$. The degrees in $T$ of the coefficients are at
most $2,3,4$ respectively, and their sizes are
$\ll D^4,D^{16}R^4,D^{26}R^8$. Reduce $h^2 Q$ modulo $hT^2+2$.
Both quotient and remainder are integral. The remainder has the form

$$
 A(T)U+B(T),\qquad
 \deg A,\deg B\le1,\qquad
 \|A\|\ll D^{20}R^4,\quad \|B\|\ll D^{30}R^8 .
$$

Since $LV\ll D^{10}R^2 M$, we have

$$
 z=\frac{A(M)LV+B(M)}{hM^2+2}\in\mathbb Z,\qquad
 |z|\ll D^{30}R^8 .
$$

We check that $A$ cannot vanish identically. Modulo $hT^2+2$
the expression $\rho(W_T+hK_T)$ reduces by (7) to

$$
 -(DT^3+P(T))X(T)-v
 \equiv-\big(c^2-3b-(c+2Db)T\big)X(T)-v.
$$

If $A=0$, both coefficients in the last remainder vanish, since
$T$ is invertible modulo $hT^2+2$ over the rationals. Using
$v=\alpha x_1$ this gives a homogeneous system for $x_0,x_1$
with determinant

$$
 \begin{aligned}
 &(c^2-3b)^2+(c+2Db)(2b(c+2Db)+\alpha)\\
 &\qquad=b\left(-(2G-1)c/N+(10G-3)b+8D^2b^2\right)\ne0.
 \end{aligned}
$$

Indeed the first term in parentheses has negative 5-adic valuation
and the others are integral at 5. This would give $x=0$.

If $x_0=0$, then $M\mid Lx$ and $(x,10)=1$ gives $M\le L$,
already stronger than (2). Otherwise put $B'=z(hT^2+2)-B$.
If $A(0)=B'(0)=0$, divide both $A,B'$ by $T$.
This preserves the equality $A(M)LV=B'(M)$. The polynomial

$$
 A(T)^2 Q\big(T,B'(T)/A(T)\big)
$$

is integral after expansion and has root $M$, including the case
$A(M)=0$. Its constant coefficient is

$$
 2G^2 h B'(0)^2 + A(0)^2\left((LK_0)^2+(LGx_0/h)^2\right)>0 ,
$$

where $K_0$ denotes $K_T$ at zero. Here $A(0),B'(0)$ cannot both
vanish after the possible cancellation because $A$ is nonzero
and of degree at most one. The coefficient is $\ll D^{66}R^{16}$
by the size bounds above. As $M$ divides it, (2) follows.

<a id="upper"></a>

## 4. The remaining upper tail

We prove the first bound in (1) on the side $k\ge2\delta$. Thus $R=Z/M^2$,
$\rho=1/R$. If $R\le M^{1/32}$, (2) gives
$M\ll D^{132}$ by absorbing $R^{16}$.
We can therefore assume

$$
 R>M^{1/32},\qquad U=M/R,\qquad 0<V<6GU .
$$

In particular $R<6GM$. In this section **bounded height** means
that the absolute numerator and positive denominator in lowest
terms are both $\ll D^C$ for an absolute effective $C$.
We write $O(D^{O(1)})$ for an absolute-value bound alone.
A fixed number of rational operations, including inversion of
a nonzero number, preserves bounded height. Whenever $M$ or $R$
has bounded height we are done.

### A second expansion of the prefix

The rational $x_0$ has bounded height. Its size follows from (6)
with $\rho\le1$. For its denominator note that $Rv=y-RP(M)x$
has denominator dividing $hD^2$, and
$x_0=x-U(Rv)/\alpha$. Either $U$ is integral or its denominator
$R/M$ is less than $6G$.

The coefficient of $T^2$ in $\rho K_T/D$ is
$\alpha x_0+(\beta-c\alpha)x_1$. Use (4) and (7) to get

$$
 \alpha x_0+(\beta-c\alpha)x_1
      =O\big(D^{O(1)}(1/R+1/M)\big).
$$

Indeed the lower coefficients are bounded in absolute value
by powers of $D$ by (6). Since $R<6GM$ and (5) holds, set

$$
 \lambda=-\frac{\alpha x_0}{\beta-c\alpha},\qquad
 \mu=R(x_1-\lambda)=\frac{Rv}{\alpha}-R\lambda .
$$

Both have bounded height. The estimate bounds $|\mu|$, and the
last expression bounds its denominator. Thus

$$
 x=\lambda M+\mu U+x_0,\qquad
 y=RP(M)x+R\alpha\lambda+\alpha\mu. \tag{8}
$$

If $\lambda=0$ then $x_0=0$ and $x=\mu M/R$ with
$x\ge DM/10$, so $R$ is bounded by a power of $D$.
We may take $\lambda x_0\ne0$.

If $U\le1$, both $U$ and $V$ have bounded height. In (8),
$R$ is a multiple of $M$, so after clearing bounded denominators
(4) gives that $M$ divides a bounded-height integer proportional to

$$
 G^2\big(2h^3V^2+(\mu U+x_0)^2+(\alpha\mu)^2\big)>0.
$$

This proves (1) here. Henceforth $U>1$ is a power of 10.

### Recovering the gap to bounded error

Put $s=1/R$, $X_s=\lambda+\mu s$, $`K_{\ast}=D(\beta-c\alpha)\mu`$,
$Y=V/U$. By (7) and (8),

$$
 \begin{aligned}
 x/M&=X_s+O(D^{O(1)}/M),\\
 y/(RM^3)&=X_s+O(D^{O(1)}/M),\\
 K/M^2&=K_{\ast}+O(D^{O(1)}/U),\\
 W/(RM^2)&=G(N/h) X_s+O(D^{O(1)}/M).
 \end{aligned}
$$

For the third line, the leading coefficient in $\rho K_T/D$
is $(\beta-c\alpha)\mu/R$ and the next term costs $O(D^{O(1)}R/M)$.
For the fourth use $M^2 W=K+Gjy$. Dividing (3) by $M^4$ now gives
$\mathcal P(s,Y)=O(D^{O(1)}/U)$ where

$$
 \mathcal P(s,Y)=G^2h^2s^2Y^2
 -2G\big(G(N/h) X_s+hK_{\ast}s\big)Y
 +K_{\ast}^2+G^2(N/h)^2 X_s^2.
$$

At $s=0$ the coefficient of $Y$ is $-2G^2(N/h)\lambda\ne0$.

Choose the unique $j_0\ge0$ with
$R^{j_0}\le U<R^{j_0+1}$. We have $j_0<32$ by the lower bound on $R$.
Construct a polynomial $`C(s)=\sum_{i=0}^{j_0}c_i s^i`$
by canceling successive coefficients through degree $j_0$
in $\mathcal P(s,C(s))$. Each step is linear in the next $c_i$
with the same nonzero coefficient $-2G^2(N/h)\lambda$.
All $c_i$ have bounded height since the number of steps is absolute.

The difference $\mathcal P(s,Y)-\mathcal P(s,C(s))$ is
$Y-C(s)$ times $-2G^2(N/h)\lambda+O(D^{O(1)}/R)$,
using $|Y|<6G$. We may assume the error is less than half the
absolute main term, since failure already bounds $R$ by a power
of $D$. Consequently

$$
 V=\sum_{i=0}^{j_0}c_i\,U/R^i+v_0,\qquad
 |v_0|\ll D^{O(1)}(1+U/R^{j_0+1})\ll D^{O(1)} . \tag{9}
$$

In fact $v_0$ has bounded height, because every $U/R^i$ appearing
here is an integer. This is the point of stopping the expansion
at precisely $j_0$.

### Two reductions of the same divisibility

Put $q_0=U/R^{j_0}$. Then $q_0$ is a power of 10 smaller than
$R$, so $q_0\mid R$. Equations (8) and (9) give, modulo $q_0$,
the representatives $x_0,\alpha\mu,v_0$ for $x,y,V$.
Here and below multiply by a common denominator of all rational
coefficients before taking residues. Thus (4) implies

$$
 q_0\mid d^2 G^2\big(2h^3 v_0^2+x_0^2+(\alpha\mu)^2\big)
$$

for such a bounded-height denominator $d$. The right side is a
positive integer because $x_0\ne0$. Hence $q_0$ has bounded height.

Reduce instead modulo $R$, again clearing denominators. This time
the three representatives are

$$
 x_0+\mathbf 1_{j_0=0}\mu q_0,\qquad \alpha\mu,\qquad
 v_0+c_{j_0}q_0 .
$$

All have bounded height and the first two cannot both vanish,
as $\alpha\ne0$ and $x_0\ne0$. Since $R\mid M$, (4) again gives
a positive integer of bounded height divisible by $R$.
Therefore $R\ll D^{O(1)}$ and $M<R^{32}\ll D^{O(1)}$.
Taking decimal exponents completes the first bound in (1).

This leaves open, in particular, the range where $2\delta-k$ is
a positive proportion of $\delta$ or where $e-\delta$ or $g$
is itself large on that scale.

<a id="other-end"></a>

## 5. The other end of the divisor range

Put $r=\mathrm{digits}(j)=2\delta-e$. There is a second bound
which is useful precisely when the first one loses strength,

$$
 \boxed{\delta\ll 1+r+g+(e+1-k)_+.} \tag{10}
$$

For each fixed $g$ and fixed number of digits of $j$, this bounds
the whole part $k\ge e$. It applies also to $g=0$. The explicit
[bound (8e)](a1-balanced-windows.md#short-j) will take care of
one step at $g=0$.

Use new local notation in Sections 5 and 6,

$$
 D=10^r G,\quad c=10^{1-r},\quad b=1-1/G,\quad
 A=cj-b^2>0,\quad t=10E/Z,\quad R=\max(t,1/t).
$$

Indeed $cj\ge1$, $b<1$. We have $10E=cM^2$, $hj=cM^2+1$,
$x\asymp EG$ and $0<V<60GMt/c$, using the weaker bound
valid also for $g=0$. Moreover $(V,10)=1$ because
$F\equiv1\bmod10$ and the word gives $H\equiv a_3\bmod10$.

Put $J=Zx-y$, $w=J-bx/t$. Define the rational number

$$
 v=c M V-jc M^2 w-j b w+j A x/t .
$$

These choices give

$$
 \begin{aligned}
 (cM^2+b+j/M^2)w
  &=(A-bj/M^2)x/t+(FV-a_3)/M^3,\\
 j a_3&=M^3v+(j+M^2)V-Mj^2J .
 \end{aligned} \tag{11}
$$

For the first line use
$FV-a_3=M^3(cM^2 J-by)-Mjy$ from the word. For the
second, expand $y=cM^2 x/t-J$ and use $hj=cM^2+1$.
In particular $|w|,|v|\ll D^{O(1)}R$ by (11), since
$x\ll D^{O(1)}M^2$, $J=w+bx/t$ and $F\ll D^{O(1)}M^4$.
The definitions of $w,v$ bound their denominators by powers of
$DR$ independently of $M$.

### A quadratic with an even leading coefficient

We first prove

$$
 M\ll (DR)^{O(1)} . \tag{12}
$$

For indeterminates $T,Y$ define

$$
 X=\frac{t}{j A}\big((jcT^2+jb)w+v-cTY\big),\quad
 J_T=w+bX/t,\quad B=T^2v+TY-j^2 J_T.
$$

At $T=M$, $Y=V$ these give $X=x$, $J_T=J$ and
$j a_3=jV+MB$. Multiply the sphere by $j^2$ and cancel $M^2$,
using $B-j^2 y=M^2(v-j^2cx/t)+MV$. The resulting polynomial,
vanishing at $(M,V)$, is

$$
 \mathcal Q(T,Y)=j^4 X^2+B^2+2jY\big(T(v-j^2cX/t)+Y\big).
$$

The coefficient of $Y^2$ is

$$
 A_0(T)=2j+a T^2,\qquad
 a=\frac{j^2t^2c^2}{A^2}+\left(1+\frac{jcb}{A}\right)^2+
             \frac{2j^2c^2}{A}>0 .
$$

The coefficient of $Y$ is odd in $T$ and the constant term even.
The remainder upon division by $A_0(T)$ therefore has the form
$l T Y+d$ with rational $l,d$.

In fact **$d>0$**. Evaluate at $T=i\lambda$, $\lambda^2=2j/a$,
and $Y=0$. Then $X,B$ are real, so $d=j^4 X^2+B^2$.
If this vanished, $X=0$, $J_T=w$ and

$$
 v=j(c\lambda^2-b)w,\qquad -\lambda^2 v=j^2 w .
$$

Here $w=v=0$ would force $x=-tcMV/(jA)<0$.
Consequently $c\lambda^4-b\lambda^2+j=0$, impossible since
$b^2<4cj$.

All the polynomial coefficients, including those of the quotient,
have numerator and denominator $\ll(DR)^{O(1)}$. The number

$$
 z=(lMV+d)/(2j+aM^2)
$$

has the same height bound. Its absolute value is bounded using
$V\ll D^{O(1)}RM$, and its denominator is bounded because $z$
is the negative of the quotient evaluated at the integers $M,V$.
Thus

$$
 d-2jz=M(zaM-lV).
$$

Clearing bounded denominators proves (12) if the left side is
nonzero. Otherwise $z\ne0$ since $d>0$, so $l\ne0$ and
$V=(za/l)M$. Now $(V,10)=1$ gives (12) again.
For $k\le e+1$, taking logarithms already proves (10).

<a id="short-high"></a>

## 6. Above $e+1$ with a short divisor

Here $t=1/R$, $R=10^{k-e-1}>1$. If $g=0$, (8e) gives
$R<10^{2r}$ for $e\ge6$, so (12) suffices. We may assume $g\ge1$,
hence $b>0$. In this section bounded height refers to powers
of $D=10^r G$ alone. Put $U=M/R$, so

$$
 0<V<60GU/c,\qquad R\ll D^{O(1)}M .
$$

We will again use [the two reductions in Section 4](#upper).
The new point is to obtain two bounded-height coefficients in
$w$ despite its possible growth with $R$.

### Removing the growing term from $v$

Define

$$
 \sigma=j^2bc/A,\quad p=jb+\sigma>0,\quad L=v-\sigma w,\quad
 q=1+jbc/A,\quad d=j^2+jbp/A,\quad f=jb/A.
$$

Then the definition of $v$ and (11) give

$$
 \begin{aligned}
 j A R x&=(jcM^2+p)w+L-cMV,\\
 j a_3&=M^3L+(j+qM^2)V-M(dw+fL).
 \end{aligned} \tag{13}
$$

In the second identity the terms in $M^3w$ cancel by the choice
of $\sigma$. Now $|w|\ll D^{O(1)}R$ and $|V|\ll D^{O(1)}U$.
If $M^2\le2f$ we are done. Otherwise the second line bounds
$|L|\ll D^{O(1)}$. The denominators of $w,v,L$ are bounded
by powers of $D$ from their definitions since $1/t=R$ is integral.

Consequently $(pw+L)/R$ has bounded height. For the size use
$|w|\ll D^{O(1)}R$. For the denominator use the first line,
since $U=M/R$ has bounded denominator whether or not $R\mid M$.
We can write

$$
 w=\lambda R+\mu,\qquad
 \mu=-L/p,\qquad \lambda=(pw+L)/(pR)
$$

with both coefficients of bounded height. Returning to (13),

$$
 x=\frac{jcM^2(\lambda+\mu/R)+p\lambda-cUV}{j A},
 \qquad y=(cM^2-b)Rx-w. \tag{14}
$$

If $\lambda=0$ then $x/M^2\ll D^{O(1)}/R$, so $x\ge EG$
bounds $R$ by a power of $D$ and (12) finishes the proof.

As in (4), we have the integer divisibility

$$
 M\mid G^2\,10^{3(r-1)}\big(2V^2+j^3(x^2+y^2)\big). \tag{15}
$$

Indeed multiply (4) by $j^3$ and use $hj=1+cM^2$, clearing
the denominator of $c^3$. If $U\le1$, then $V$ and $U$ have
bounded height. In (14) use $M^2/R=MU$ and $M\mid R$.
The representatives of $x,y$ modulo $M$ after clearing
denominators are $(p\lambda-cUV)/(jA),-\mu$.
Thus (15) bounds $M$ since $V>0$. Assume $U>1$ henceforth.

### Recovery and the two reductions

Set $s=1/R$, $Y=V/U$ and

$$
 X_s(Y)=\frac{c(\lambda+\mu s)}A-\frac{cs^2Y}{jA}.
$$

By (13) and (14), $x/M^2$, $y/(RM^4)$ and $a_3/M^3$ differ from
$X_s(Y)$, $cX_s(Y)$ and $(L+qsY)/j$ respectively by
$O(D^{O(1)}/U)$. Thus the sphere divided by $M^6$ gives

$$
 \mathcal P(s,Y):=j^2 X_s(Y)^2+(L+qsY)^2/j^2
                   -2jc X_s(Y)Y=O(D^{O(1)}/U).
$$

At $s=0$ this is linear in $Y$ with nonzero coefficient
$-2jc^2\lambda/A$. Choose $j_0$ with $R^{j_0}\le U<R^{j_0+1}$.
We may assume $j_0$ is bounded by an absolute constant.
Indeed (12) says $M\le C_1(DR)^{C_2}$ with absolute constants.
If $R\le\max(C_1,D,2)$ we are done, and otherwise
$M\le R^{2C_2+1}$.

The same coefficient cancellation as in (9) now gives
$`V=\sum_{i=0}^{j_0} c_i U/R^i+v_0`$ with all $c_i,v_0$ of
bounded height. As before failure of the linear coefficient to
dominate its $O(D^{O(1)}/R)$ error already bounds $R$.
Put $q_0=U/R^{j_0}\mid R$. By (14), modulo $q_0$ the representatives
of $x,y,V$ are $p\lambda/(jA),-\mu,v_0$. The first is nonzero.
Thus (15) bounds $q_0$ by a power of $D$.

Finally reduce modulo $R$. If $j_0\ge1$ the representatives
are $`p\lambda/(jA),-\mu,v_0+c_{j_0}q_0`$, again with the first
nonzero. If $j_0=0$ we have $U=q_0$ and $V$ itself has bounded
height. Use $(p\lambda-cUV)/(jA),-\mu,V$ with $V>0$.
In either case clearing denominators in (15) bounds $R$ by a
power of $D$. Equation (12) completes (10).

Together, the two lines of (1) rule out two ways of going to infinity
in the pure family. Neither bound is uniform when both the
divisor length and its distance from the other endpoint grow
proportionally to $e$.

<a id="small-k"></a>

## 7. The other sign of the sphere for small $k$

Return to $\delta>g$ and set

$$
 M=10^\delta,\quad E=10^e,\quad G=10^g,\quad Z=10^k,\quad
 N=10E/M,\quad h=(10E+1)/j,\quad H=EMj\mathcal R .
$$

Put $x=a_1$, $y=a_2$ and define

$$
 U=(H-a_3)/M^2,\qquad D=\gcd(j,U).
$$

Here $U$ is a positive integer by
[the two valuations of the word gap](a1.md#a1-k06).
The new estimate is

$$
 \boxed{\delta\ll (NGZD)^{O(1)} .} \tag{16}
$$

At $g=0$ there is also a [strict half-slope bound](a1-pure-slope.md#result) even when $k$ moves.

The constants in (16) are absolute and effective. For fixed $g,k,e-\delta$
and bounded $D$, this bounds **all** pure exponents, including
the small $k$ range outside (1). In particular, if the exponents
grow at fixed $g,k,e-\delta$, the part $D$ of $j$ assigned to
$H-a_3$ must grow at least as a positive power of $\delta$.
The part assigned to $H+a_3$ has size at least a constant times
$\sqrt j$ in that situation. No restriction on the number of
primes in either part is needed.

### Two rational coefficients from the complementary sign

Write $K=NGZD$. Call a rational number small in this section
if its numerator and denominator in lowest terms are bounded
in absolute value by $K^{O(1)}$. Recall $h<2N^2$ and $hj=NM+1$.
By the sphere,

$$
 U(H+a_3)=j^2(x^2+y^2),\qquad
 V_0:=\frac{H+a_3}{j^2}=\frac{x^2+y^2}{U}.
$$

For $p\mid j$, $H,a_3$ are units at $p$, so $p$ divides at
most one of $U,H+a_3$. Thus $D$ contains entire prime powers
of $j$, $D^2\mid U$ and $D^2 V_0$ is integral. Also

$$
 x,y,U,V_0\ll K^{O(1)}j .
$$

Indeed $M\le 2Nj$, $j\le NM+1$, $E=NM/10$,
$x<11EG$, $y<10EGZ$ and $\mathcal R<22GZ$ by the
[prefix bounds](a1-balanced-windows.md#pure). This proves
the assertion about $j/D$ at fixed $N,G,Z$, since the bound
for $U$ uses only these three parameters.

The word gives $hH+U=(M/G)(10EGZx+y)$. Define

$$
 a=\frac{2Zx}{N}-\frac{hU}{N^2},\qquad b=\frac{2y}{NG}.
$$

Using $NM=hj-1$ yields

$$
 h j^2 V_0=(hj-1)^2 a+(hj-1)b-2U .
$$

Consequently the two quantities

$$
 \lambda=\frac{a-b-2U}{h j},\qquad \mu=V_0-ha,
 \qquad j\mu=b-2a+\lambda
$$

are small. In fact $\lambda$ has bounded size in powers of $K$
by its definition and bounded denominator by the last equality.
For $\mu$ the two roles are reversed. We obtain

$$
 \begin{aligned}
 a&=\lambda-j(h\lambda+\mu)-2U,\qquad b=2a+j\mu-\lambda,\\
 V_0&=-2hU-N(h\lambda+\mu)M,\\
 x&=\frac N{2Z}(a+hU/N^2),\qquad y=\frac{NG}2 b .
 \end{aligned} \tag{17}
$$

View (17) as affine polynomials in $M,U$ by taking $j=(NM+1)/h$.
The equation $x^2+y^2=UV_0$ becomes

$$
 x^2+y^2+2hU^2+N(h\lambda+\mu)MU=0 .
$$

The coefficient of $U^2$ is a positive constant. At $M=0$ the
left side is strictly positive for **every real $U$**. Indeed a
zero would require $U=0$, then $a=-\mu/h=0$ and
$b=-\mu/h-\lambda=0$. But $\lambda=\mu=0$ would give
$V_0=-2hU<0$ at the lift. Thus after clearing small denominators
and completing the square in $U$, we get

$$
 z^2=A M^2+B M+C,\qquad C<0,\qquad
 z,A,B,C\in\mathbb Z,\quad \max(|A|,|B|,|C|)\ll K^{O(1)} . \tag{18}
$$

The negative constant excludes a polynomial square even if
the quadratic term disappears.

<a id="pell"></a>

### An effective bound for the remaining power of 10

Here is a proof of the needed estimate for (18). Write
$P=2+|A|+|B|+|C|$. We show $\delta\ll P^{O(1)}$.
For $A<0$ positivity already bounds $M$. For $A>0$ use

$$
 X=2AM+B,\quad Y=2|z|,\quad
 X^2-A Y^2=B^2-4AC>0.
$$

For $A=0$ we have $B>0$. Write $M=s10^{2t}$ with $s=1$ or
$10$ and use $X=|z|$, $Y=10^t$, $X^2-BsY^2=C\ne0$.
Thus in either case

$$
 X^2-dY^2=c,\qquad 1\le d\ll P^{O(1)},\qquad
 1\le |c|\ll P^{O(1)}
$$

and one of $X,Y$ is $a_0 10^t+b_0$, with $a_0$ a positive
integer and $a_0,|b_0|\ll P^{O(1)}$. In the first case
$t=\delta$. We may take $X,Y>0$ and $10^t$ larger than any
required fixed power of $P$, since otherwise the desired bound
already holds. If $d$ is a square, factoring the difference
of squares suffices.

For nonsquare $d$ we use a unit $\epsilon>1$ of norm 1 in
$\mathbb Z[\sqrt d]$ with $\log\epsilon\ll P^{O(1)}$.
For completeness, take $Q_i=(4d+4)^i$, $i=1,2,\ldots$.
By the pigeonhole principle choose positive integers $p_i,q_i$
with $q_i\le Q_i$ and $|p_i-q_i\sqrt d|\le 1/Q_i$.
The nonzero norms $n_i=p_i^2-dq_i^2$ satisfy
$|n_i|\le2\sqrt d+1$, and
$2q_i\sqrt d+1\ge Q_i$ ensures $`q_i>Q_{i-1}`$.
Among the first $O(d^2)$ pairs two have the same norm and
the same two residues modulo its absolute value, since there
are at most $`2\sum_{n\le2\sqrt d+1} n^2`$ choices.
Divide the larger $p_i+q_i\sqrt d$ by the smaller.
Multiplication by the conjugate shows that the quotient is
integral in the stated ring and has norm 1. Its logarithm has
the required bound, and $\epsilon+\epsilon^{-1}\ge4$.

Write $\xi=X+Y\sqrt d=\eta\epsilon^m$ with $m\ge0$ and
$1\le\eta<\epsilon$. Then $\eta$ is an algebraic integer with
conjugate $c/\eta$. Both $\eta$ and $\epsilon$ have absolute
logarithmic heights $\ll P^{O(1)}$, and $m\ll t+\log P$.
Put $L=2a_0$ when $X$ is prescribed, and $L=2a_0\sqrt d$ when
$Y$ is prescribed. From $\xi+c/\xi=2X$ and
$\xi-c/\xi=2Y\sqrt d$ we have

$$
 0<\left|\frac{\eta}{L}\epsilon^m10^{-t}-1\right|
      \ll P^{O(1)}10^{-t}.
$$

Indeed equality to zero would force $\pm c/\xi$ to equal
$2b_0$ or $2b_0\sqrt d$, impossible for large $10^t$ since
$0<|c/\xi|<1$.

Use [Matveev's product bound, Theorem 2](https://pure.mpg.de/rest/items/item_3181483_1/component/file_3181485/content#page=7)
in the real quadratic field. There are at most three positive
bases, dropping any trivial factors. The bases have absolute
logarithmic heights and absolute real logarithms $\ll P^{O(1)}$,
and the maximum exponent in absolute value is $\ll t+\log P$.
Thus the logarithm of the last nonzero difference is at least
$-P^{O(1)}\log(2+t+\log P)$. The upper bound gives
$t\ll P^{O(1)}$ and hence (16). This effective estimate leaves
open the case in which both parts of $j$ grow.
