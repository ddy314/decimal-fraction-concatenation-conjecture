# A1. Balanced tails with moving prefix numerators

The [general two-denominator theorem](a1-two-denominators.md#theorem)
is ineffective. Here we give explicit bounds with moving numerators
in two families. For pure equal prefixes we obtain
[two slopes at $g=0$](#moving-band) and a
[shorter interval for equal word depths](#equal-strip).
The [bounds for moving exponents](a1-pure-depth.md#result) also
treat positive $g$ and [short divisors](a1-pure-depth.md#other-end).
A separate finite calculation covers $1\le e\le18$ for every $g$.

<a id="balanced"></a>

## 1. Effective bounds with two fixed denominators

Write $S=m_1+m_2$. For [balanced denominators](a1.md#a1-k02)

$$
 b_1=10^a u_1,\qquad b_2=10^b u_2,\qquad b_3=10^c j,\qquad
 (u_1u_2j,10)=1,\qquad b\ge1 ,
$$

we prove

$$
 \boxed{g<21S,\qquad m_3<23S,\qquad k<17S.} \tag{1}
$$

Thus fixing just $b_1,b_2$ gives a finite, effectively bounded search
over all three numerators and the balanced third denominator.
There is also a [version without the balance assumption](#local).

### Two rational gaps

Use $m=m_3$, $n=n_3=m-g$, $G=10^g$, $Z=10^k$,
$T=10^{m_2}Z$, $x=a_1$, $y=a_2$, $Q=b_1 10^{m_2}+b_2$,
$u=b_3/10^m$ and $P=Q+u$. Write $q$ for the lcm of the three
denominators and $H,y_i$ for the [sphere coordinates](common.md#c02).
The carrier bound $\mathcal R>Zr_1/2$ and $r_3/r_2<100/(ZG^2)$
give $r_1^2<5r_2^2/Z^2$ for $g\ge1$. Since
$ZG/10<r_2<10ZG$ and $r_3<10/G$,

$$
  1\le V:=H-y_2=\frac{q(r_1^2+r_3^2)}{\mathcal R+r_2}
   <26qG/Z,\qquad \mathcal R<11ZG . \tag{2}
$$

At $g=0$ and $Z\ge1000$ the same bound on $r_1^2$ follows
from $r_3/r_2<1/10$. Using $r_2>Z/10$ and $r_3<10$
gives $V<525q/Z$.

Put

$$
 \omega=Gr_3\in(1/10,10),\quad r=Q\omega,\quad
 U=(\mathcal R-r_3)/G,\quad t=(y-r)/G.
$$

The symbol $r$ here is local to this proof. Since
$GP\mathcal R=GT x+y+u\omega$, we have

$$
 \boxed{PGU=T x+t,\qquad
 0<U-t/b_2=\frac{V}{qG}+\frac{(GQ/b_2-1)\omega}{G^2}.} \tag{3}
$$

The second **positive** gap is the key to keeping $k$ small
even when $g$ is large. If $g\ge1$ and a positive integer $L_0$
clears its denominator, then

$$
 \frac1{L_0}<\frac{26}Z+\frac{10 Q}G,\qquad
 G>20Q L_0\quad\Longrightarrow\quad Z<52L_0. \tag{4}
$$

### A polynomial in the remaining power of 10

Assume $G>100Q$ and $Z<10^K$. Then $y\ge GT/10>r$,
so $0<t<T$, and (2) gives $0<U<11Z$. Let $R$ be any common
denominator of $U,PU,t,r,\omega$. Substituting (3) and $y=Gt+r$
in $\mathcal R^2-r_3^2=r_1^2+r_2^2$ gives $F(G)=0$, where

$$
 \begin{aligned}
 F(X)&= b_2^2(PUX-t)^2+b_1^2 T^2(tX+r)^2\\
     &\hspace{1.5em}-(b_1 b_2 T)^2(U^2 X^2+2U\omega)
       =C_2X^2+C_1X+C_0 .
 \end{aligned} \tag{5}
$$

Here we evaluate all coefficients at the given lift. The following
divisibility needs no independence of the parameters.

In fact $C_0,C_1$ cannot both vanish. Otherwise $C_1=0$ gives
$b_2^2 P U=b_1^2T^2 r$, and then $C_0=0$ gives

$$
 1+\left(\frac{b_2t}{b_1 T r}\right)^2=\frac{2b_1^2 T^2}{P Q}.
$$

The left side is below $26$ by $t<T$, $r>Q/10$, $Q>2b_2$.
The right side exceeds $Z^2/2\ge50$ since $Q<P<2b_1 10^{m_2}$.

Both $|C_0|$ and $|C_1|$ are below $10^{4S+3K+3}$.
For instance, use $P<10^S$, $r<10^{S+1}$, $T<10^{m_2+K}$,
$t<T$ and $U<11\cdot10^K$. The three terms in $C_0$ are bounded
by $1,100,220$ times $10^{4S+3K}$ respectively, and the two
terms in $C_1$ by $22,20$ times the same quantity.
Since $R^2 F$ is integral, $G\mid R^2 C_0$ if $C_0\ne0$,
and $G\mid R^2 C_1$ after canceling $G$ otherwise. Thus

$$
 \boxed{G<R^2\,10^{4S+3K+3}.} \tag{6}
$$

### Proof of (1)

Return to the balanced family. Put

$$
 E=10^b,\quad Q=E Q_0,\quad l=\operatorname{lcm}(u_1,u_2,j),\quad
 d=10^{\mathrm{digits}(j)},\quad L=b+\mathrm{digits}(j).
$$

By [C04](common.md#c04), $j\mid\operatorname{lcm}(u_1,u_2,Q_0)$,
so $l\le u_1u_2 Q_0<10^{2S-a-2b}$ and $L\le2S-a-b$.
By [C05](common.md#c05) we have $c>\max(a,b)$. A tie is
impossible, and $\beta$ has exact dyadic depth $c$. Hence
$q=10^c l$.

When $a\ne b$, [LK11](a1.md#a1-k04) gives $c=b+g$ since $b\ge1$.
When $a=b$, put $\delta=c-b$. If $\delta\ne g$,
[A1-K06](a1.md#a1-k06) gives $L=2\delta$ for $\delta>g$
or $L=g+\delta$ for $\delta<g$. In both cases $g<L$,
$\delta\le L$ and $m\le2L$.
For $g<6S$ we therefore have $c<7S$, $q<10^{9S}$ and (1)
follows from (2) and its $g=0$ variant.

Suppose $g\ge6S$. Necessarily $c=b+g$, $n=L\ge2$,
$q=EG l$, $\omega=a_3/(Ej)$. Put $D=10^{2\max(a-b,0)+1}$.
The word gives

$$
 j(H-y_3)=10^L\big(l(GT x+y)-H Q_0\big).
$$

Both $H,y_3$ are units at 2 and 5, so $H+y_3$ has depth one
at 2 and zero at 5. Since $10^{g-\max(a-b,0)}$ divides
both $y_1,y_2$, the sphere gives $G^2\mid D(H-y_3)$.
In particular $DE l U$ is integral. As $dP$ is integral and
$dDE\mid G$, equation (3) gives $l t\in\mathbb Z$.
We may therefore take

$$
 L_0=DE l u_2<10^{3S-2},\qquad R=dDE l<10^{4S-2}.
$$

These inequalities use $u_2<10^{m_2-b}$, $a+m_2\le S-1$,
$b\ge1$ and the preceding bounds on $l,L$.
Equations (4) and (6) now give $k<3S$ and
$G<10^{8S-4+4S+9S+3}<10^{21S}$. This proves (1).

<a id="local"></a>

### A local version for arbitrary denominators

Even without balance, the same proof gives

$$
 \boxed{20\mid H-y_3\quad\Longrightarrow\quad
   g<51S,\qquad m<60S,\qquad k<70S.} \tag{6a}
$$

For example this applies when $n\ge2$, $v_2(Q/u)\ge2$ and
$v_5(Q/u)\ge1$. Indeed
$(1+Q/u)(H-y_3)=(q/b_3)10^n(GT x+y)-(Q/u)y_3$.
Thus the bound also applies to balanced prefixes with $b=0$
whenever $n\ge2$ and $\mathrm{digits}(j)\ge2$.

Write $u=N/d$ in lowest terms, and $l$ for the part of $q$
coprime to 10. By C04, $N\mid b_1b_2 Q$ and
$l\mid (b_1 b_2 Q)^\circ$, where the circle removes 2 and 5.
Hence $d\le10N<10^{2S+1}$, $l<10^{2S}$.
By [C03](common.md#c03), $n\le6S+3$.
For $g<30S$ use $q<10^{S+g+n}$ and (2) as before.

For $g\ge30S$, $b_3=G10^n N/d$ is uniquely deepest at
both 2 and 5. Indeed $v_p(d)<4(2S+1)$ and
$v_p(b_i)<4S$ for $p=2,5$, $i=1,2$.
Thus $H,y_3$ are units at each prime and, under the hypothesis
of (6a), $v_p(H+y_3)=[p=2]$. The sphere now gives

$$
 v_p(U)\ge v_p(b_3)-g-2\max_{i=1,2}v_p(b_i)-[p=2]
 \ge -v_p(d)-2v_p(b_1 b_2)-[p=2] .
$$

Away from 2 and 5 the denominator of $U$ divides $l$.
Consequently $L_0=2d(b_1 b_2)^2 l<10^{6S+2}$ clears $U$.
Since $v_p(dL_0)<30S$ for $p=2,5$, equation (3) makes $t$
integral at those primes. Elsewhere its denominator divides $l$.
Thus $l t$ is integral and so is $l r=l(y-Gt)$.
In particular $L_0$ clears $U-t/b_2$, and $R=d L_0 Q<10^{9S+3}$
clears the five coefficients in (5). Now $k<6S+4$ by (4),
and (6) gives $g<40S+21\le51S$. This proves (6a).
It leaves open cases with unmatched local signs.

<a id="pure"></a>

## 2. Pure equal prefixes for arbitrary $g$

Now take $b_1=b_2=E=10^e$, $e\ge1$. We prove

$$
 \boxed{1\le e\le18,\quad b_3=10^{e+\delta}j,\quad(j,10)=1
 \quad\Longrightarrow\quad\varnothing .} \tag{7}
$$

Here $\delta\ge1$ is forced by the unique dyadic maximum.
We first give sharper bounds valid at **all** $e$ in this family.

Set $M=10^\delta$, $Q_0=10E+1$, $L=e+\mathrm{digits}(j)$,
$n=L+\delta-g$, $A=10^n$, $B=10EGZ$. Thus $n=n_3$,
$B=10^{n_2}$ and $q=b_3=EMj$. By [A1-K07](a1.md#a1-k07),
$j\mid Q_0$. Write $h=Q_0/j$.
The carrier and the prefix contact give

$$
 \mathcal R>\frac{10E^2}{10E^2+E+1} Zr_1>0.989 Zr_1.
$$

Hence $0.96Z^2r_1^2<r_2^2+r_3^2$, and $ZG\le r_2<10ZG$,
$r_3<10/G$ give $r_1<11G$. We have $r_1\ge G$ by
[A1-K01](a1.md#a1-k01). Furthermore

$$
 1\le V=H-Mj y
 < \frac{qG}{Z}\left(\frac{10}{1.92}+
 \frac{50(1+1/96)}{G^4}\right)
 <\frac{qG}{Z}
 \begin{cases}60&g=0,\\6&g\ge1.\end{cases} \tag{8}
$$

This uses $V<q(r_1^2+r_3^2)/(2r_2)$, with the preceding
bound on $r_1^2$ substituted before estimating $r_2$.

<a id="deep-k"></a>

### A shorter range for every remaining exponent at $g=0$

Suppose $g=0$ and $e\ge6$. Then

$$
 \boxed{k\le e+\delta+1.} \tag{8a}
$$

By [LK16](a1.md#a1-k07), $e$ is even, $e/2+1\le\delta\le e$
and $M^2=10^L$, with $j<10^{2\delta-e}\le E$.
In particular $h=(10E+1)/j\ge11$. To see $j/M<0.91$, for $\delta<e$ use $j/M<10^{\delta-e}$, and for $\delta=e$
use $j/E\le(10+1/E)/11$.

Put $C=10EM^2$, $F=1+hM^2$, $J=Zx-y$ and
$K=CJ-jy$. By the word, or [LK19](a1.md#a1-k09),

$$
 MK=FV-a_3,\qquad
 \frac C Z J-jx=\frac C{C+j}
     \left(\frac K Z-\frac{j^2x}{C}\right).
$$

By (8), $Z<60q<60M^3$ so $k\le3\delta+1$ and $Z\mid C$.
Suppose $Z\ge100EM$. Using $a_3<M^3$, $M\le E$ and $x<11E$,

$$
 -0.01\le-\frac{M^2}{Z}<\frac K Z
    <\frac{60 E(j+(10E+1)M^2)}{Z^2}<0.061,\qquad
 0<\frac{j^2x}{C}<1.1(0.91)^2.
$$

The integer on the left of the word identity for $CJ/Z-jx$
lies strictly between $-1$ and $1$. It vanishes. As $(jx,10)=1$,
this forces $Z=C$ and $J=jx$. The length bound then gives
$\delta=e$, $M=E$, $j\ge10^{e-1}$.

At this last endpoint, $K=j^2x$, so $a_3\equiv FV\bmod j$
and $H\equiv V\bmod j$. Reducing the sphere modulo $j$ gives
$j\mid h(hM^2+2)V^2$. Since $100M^2\equiv1\bmod j$, we obtain

$$
  j\mid h(h+200)V^2,\qquad hV<6hj/E<61.
$$

But $h(h+200)V^2<61^2(1+200/11)<10^5\le j$.
This contradiction proves (8a).

There are also restrictions at equality in (8a). Write
$u=q/M^3=Ej/M^2$. We claim

$$
 k=e+\delta+1\quad\Longrightarrow\quad
 3\delta\ge2e+2,\qquad u<10/43,\qquad MJ-jx\in\lbrace 1,3\rbrace. \tag{8b}
$$

Indeed $h\equiv11,19\bmod20$ and $h=11$ would give
$j\equiv1\bmod9$, excluded by C05. Thus $h\ge19$ and
$j/M<0.527$. Put $\lambda=x/E$, $\rho=r_3$, so
$1\le\lambda<11$, $\rho<1/u\le10$.
For $Z=10EM$ the contact bound gives $\mathcal R>0.999 Z\lambda$,
and $r_2^2=\mathcal R^2-\lambda^2-\rho^2$ gives
$\mathcal R+r_2>1.98 Z\lambda$. Hence

$$
 -0.1<K/Z<
 \frac{F E j}{1.98 Z^2}\left(\lambda+\rho^2/\lambda\right)
 <0.051\left(\lambda+\rho^2/\lambda\right).
$$

The expression in parentheses is convex in $\lambda$ and at most
$101$ on this interval. Consequently $a=MJ-jx$ lies between
$-0.1-1.1(0.527)^2$ and $5.151$ and is coprime to 10.
This leaves $1,3$. The same upper bound with $\rho\le4.3$
would be at most $0.051(1+4.3^2)<1$, so $u<10/43$.

Finally $K=Za+jJ$ and $MJ=jx+a$ give the exact identity

$$
 F(V-ja)=j^2x+a_3-M^2a .
$$

The right side is positive since $a_3\ge M^3/10$ and
$M\ge10^4$. It is below $1.6 M^3$ since
$j^2x/M^3<11u^2 M/E<0.6$. Thus $10EM^2/j<F<1.6 M^3$,
or $Mj>6.25E$. But $3\delta\le2e+1$ would give
$Mj=uM^3/E<100E/43$. This proves (8b).

<a id="diagonal"></a>

### No equality on the diagonal $\delta=e$

One local condition at equality in (8a) is useful even off the
diagonal. Put $a=MJ-jx$, $N=10E/M$. Since $hj=NM+1$,

$$
 t=(x+ha)/M\in\mathbb Z,\qquad
 J=jt-Na,\qquad (t,10)=1,
$$

the last assertion because $J=Zx-y$ is a unit at 2 and 5.
In fact

$$
 t\equiv\pm a\bmod5 .
$$

Indeed $x\equiv-ha$, $y\equiv-jt$ modulo 5 and
$h^2\equiv j^2\equiv1\bmod5$. By [A1-K05](a1.md#a1-k05),
$x^2+y^2$ is a 5-unit. Two nonzero squares modulo 5 must
therefore agree.

Now let $\delta=e$ so $M=E$, and assume $e\ge6$.
Since $j\ge E/10$, we have $h\le100$. By $h\equiv11,19\bmod20$
and $3\nmid h$ we have $h\le91$. Thus $\rho<1/u<9.1$.
Also $\lambda=t-ha/E\ge1$ gives $t\ge3$, so
$2.99<\lambda<11$. As in (8b),

$$
 a<0.051\left(\lambda+\frac{9.1^2}{\lambda}\right).
$$

The right side is convex and below 3 at both endpoints.
Hence $a=1$. Now $t\equiv\pm1\bmod5$ and $(t,10)=1$
force $t\ge9$. But on $[8.99,11]$ the same expression is
below 1 at both endpoints. This proves $k\le2e$ on the
entire diagonal.

<a id="moving-band"></a>

### A growing excluded band at $g=0$

We can also let both $e-\delta$ and the distance below (8a)
vary. For every $e\ge6$ at $g=0$ we have

$$
 \boxed{12k+13\delta<36e+50.} \tag{8c}
$$

For example, at $\delta=e$ the upper bound on $k$ has slope
$23/12$ in $e$. The proof uses no factorization or search over
$e$. We give constants to make the excluded region explicit.

Set

$$
 N=10E/M,\quad \theta=10EM/Z,\quad
 a=\theta M J-jx,\quad t=(x+ha)/M.
$$

Here $N,\theta$ are positive integers by (8a), $N\ge10$ and
$N^2/10<h<2N^2$ since $1/10\le Ej/M^2<1$ and $hj=NM+1$.
The integer $a$ is a unit at 2 and 5. Also $t$ is integral since
$ha\equiv-x\bmod M$. The identity for $CJ/Z-jx$ in the proof of
(8a) gives

$$
 |a|<7\theta^2.
$$

Indeed $-\theta/N<K/Z<60E(j+(10E+1)M^2)/Z^2<6.1\theta^2$
and $j^2x/C<1.1$. We may assume $M>100 N^2\theta^2$,
since otherwise (8c) already holds. Then $0<t<2N$ by
$E\le x<11E$.

Put $J'=\theta J=jt-Na$, $p=jx=MJ'-a$ and $l=h\theta V-NMa$.
From (8), $\theta V<6j\theta^2$, so $|l|<14NM\theta^2$.
The word and sphere become

$$
 \theta y=NMx-J',\qquad \theta a_3=\theta V+M(Ml-jJ'),\qquad
 \theta^2p^2+(Ml-jJ')^2=2\theta V(NMp-l).
$$

For the second relation use $MK=FV-a_3$ and $K=Za+jJ$.
For the last, substitute the first two in
$V(2Mjy+V)=(Mjx)^2+a_3^2$ and cancel $M^2$.

Now regard $N,h,t,a$ as fixed integers and introduce a variable $T$.
Set

$$
 j_T=(NT+1)/h,\quad J_T=tj_T-Na,\quad p_T=TJ_T-a,
$$

$$
 \mathcal F(T,Y)=h^4\big(\theta^2p_T^2+(TY-j_TJ_T)^2\big)
                 -2h^3(NTa+Y)(NTp_T-Y).
$$

This polynomial is integral, of degree at most four in $T$,
with $\mathcal F(M,l)=0$. Its $Y^2$ coefficient is
$h^3(hT^2+2)$. Reduce $h^2\mathcal F$ modulo $hT^2+2$ to get

$$
 A(T)Y+B(T),\qquad \deg A,\deg B\le1 .
$$

Both the quotient and remainder have integer coefficients, since
at most two replacements of $T^2$ by $-2/h$ are needed. In particular

$$
 z=\frac{A(M)l+B(M)}{hM^2+2}\in\mathbb Z,\qquad
 A(0)=4Nh^3(3t-2Nha)\ne0.
$$

This last nonvanishing follows from $0<t<2N$, $h\ge11$, $|a|\ge1$.

The integer polynomial

$$
 \Phi(T)=A(T)^2\mathcal F\left(T,
     \frac{z(hT^2+2)-B(T)}{A(T)}\right)
$$

vanishes at $M$ by expansion, even if $A(M)=0$. Therefore $M$
divides $\Phi(0)$. As $(M,h)=1$ and $h^3\mid A(0)$, it divides
the **positive integer**

$$
 \frac{\Phi(0)}{h^3}=
 A(0)^2\left(h\theta^2 a^2+\frac{(t-Nha)^2}{h^3}\right)
      +2\big(2z-B(0)\big)^2 . \tag{8d}
$$

Positivity is essential here. A zero constant term would give
no bound by this argument.

For completeness, the following estimates bound (8d). At
$\tau=\sqrt{-2/h}$ we have $1/N<|\tau|<5/N$,
$`|j_\tau|<60/N^2`$, $`|J_\tau|<9N\theta^2`$ and
$`|p_\tau|<52\theta^2`$. Comparing the linear and constant terms in
$Y$ in $h^2\mathcal F(\tau,Y)$ gives, with $U=400000$,

$$
 \begin{aligned}
 |A(\tau)|&\le 2h^6|\tau j_\tau J_\tau|
   +2h^5N|\tau|(|p_\tau|+|a|)<U N^{10}\theta^2,\\
 |B(\tau)|&\le h^6(\theta^2 |p_\tau|^2+|j_\tau J_\tau|^2)
   +2h^5N^2|\tau|^2|a p_\tau|<U N^{12}\theta^6.
 \end{aligned}
$$

For a real linear polynomial $P$, its constant term and its
linear coefficient times $|\tau|$ are each at most $|P(\tau)|$
in absolute value. Thus $|P(M)|\le2NM|P(\tau)|$. Applying this
to $A,B$ gives $|z|<300U N^{10}\theta^6\le3U N^{12}\theta^6$.
The parenthesis multiplying $A(0)^2$ in (8d) is less than
$110N^2\theta^6$. Consequently

$$
 M<100U^2 N^{24}\theta^{12}<10^{14}N^{24}\theta^{12}.
$$

Taking decimal exponents gives (8c). Combining it with
$\delta\ge k-e-1$ from (8a) eliminates the divisor length,

$$
 25k<49e+63 .
$$

<a id="short-j"></a>

### A second slope when the divisor is short

Still at $g=0$, $e\ge6$, put $r=\mathrm{digits}(j)=2\delta-e$,
so $r\ge2$ by (LK16). We have

$$
 \boxed{k\le e+2r-1=4\delta-e-1.} \tag{8e}
$$

Suppose instead $k\ge e+2r$. Let $s=E/M$, so $M/s=10^r$.
With the notation of (8c),

$$
 1\le\theta=10EM/Z\le 10s^2/M\le M/1000.
$$

Equality $\theta=1$ would imply $3\delta\le2e+1$, contrary
to (8b). Thus $\theta\ge10$, which gives $M\le s^2$ and $s\ge100$.
We have $x<10E$ by [A1-K08](a1.md#a1-k08) and [A1-K09](a1.md#a1-k09).
The identity for $a=CJ/Z-jx$ gives
$a>-\theta/(10s)-(j/M)^2>-1$ since $s/M\le1/100$.
Thus $1\le a<7\theta^2$.

Now the integer $v=\theta V-ja$ satisfies

$$
 Fv=j^2 x+\theta a_3-M^2 a>0
$$

by $a_3\ge M^3/10$ and $\theta\le M/1000$.
But $F>10EM^2/j$ and $u=Ej/M^2=j/10^r$ imply

$$
 \frac{\theta a_3}{F}<u,\qquad
 \frac{j^2x}{F}<\frac{j^3}{M^2}<\frac{M}{s^3}
 \le\frac{s}{M}=10^{-r}.
$$

As $u\le1-10^{-r}$ this gives $0<v<1$, proving (8e).

### Equal word depths

For $\delta=g$ the word and sphere give

$$
 H-a_3=G^2u,\qquad Bx+y-hH=10^{2g-L}u,\qquad
 1\le L\le2g-1 .
$$

Here $L\le 2g-1$ follows from [A1-K06](a1.md#a1-k06).
The word gives $10^L\mid H-a_3$, so $H+a_3$ has depth one
at 2 and zero at 5. As $x,y$ are odd and
$H^2-a_3^2=G^2j^2(x^2+y^2)$, this gives $G^2\mid H-a_3$.
If $g\ge L$, then $y\equiv h a_3\bmod G$.
Thus $V+(Gj h-1)a_3$ is a positive multiple of $G^2$ and (8) gives

$$
 1<6Ej/Z+Q_0\,10^L/G.
$$

For $g\ge L+e+2$, this forces $k\le L$ since $Ej<10^L$.
If also $g\ge L+e+k+1$, then $B\mid10^{2g-L}$, so
$y\equiv h a_3\bmod B$. But $`0<h a_3<Q_0\,10^L<B/10\le y<B`$.
We conclude

$$
 \boxed{g\le e+2L,\qquad g\ge L+e+2
 \ \Longrightarrow\ k\le L,\quad g\le L+e+k.} \tag{9}
$$

For $\delta\ne g$ we already know $g<L$.

<a id="equal-strip"></a>

### Excluding large equal depths when $2k\ge e+2$

Still with $\delta=g$, we can strengthen (9) to

$$
 \boxed{\begin{aligned}
 g\ge2L+2&\quad\Longrightarrow\quad 2k\le e+1,\\
 2g&\le\max(4L+2,\,2L+3e+1).
 \end{aligned}} \tag{9a}
$$

In particular $g\le2L+1$ whenever $j$ has at least $e/2$ digits.
The proof approximates the **same integer from below** using
both divisors $j$ and $h=(10E+1)/j$.

Suppose $g\ge2L+2$ and $Z^2\ge100E$. By (9) we can put

$$
 \begin{gathered}
 T=10^{\mathrm{digits}(j)},\quad A=ET=10^L,\quad
 B_0=10^{g-2L}\ge100,\quad C=10^{L-k},\quad D=10^{L+e+k-g},\\
 E=B_0 CD,\qquad Z=B_0 DT,\qquad R=G/A=B_0 A,\qquad
 10EZ/R=10D .
 \end{gathered}
$$

All these parameters are positive integers. The equal-depth
word gives $G R\mid y-ha_3$ since $10EGZ$ is a multiple of $GR$.
Write

$$
 y=GRd+ha_3,\qquad l=d/D,\qquad
 P=jRd=EjZl,\qquad t=u-P .
$$

Here $1\le l<10$ by the digit interval for $y$ and
$ha_3/G<h/R<11/(B_0T)<1$. The positive integer in the proof
of (9) is

$$
 t=\frac{V+(GQ_0-1)a_3}{G^2}
 <6Ej/Z+\Phi<7C,\qquad \Phi=Q_0a_3/G<11/(B_0T).
$$

With $F=1+hA$, the word gives $10Dx=F(P+t)-d$. Both $A,R$
are multiples of $100D$, so $t\equiv d\bmod10D$. Equality
would force $10\mid x$. Since $D\le d<10D$, we have
$t\ge d+10D$ and therefore **$C\ge10D$**.

We also have

$$
 1+\frac1{10E}<\frac{x}{GEl}<1+\frac{0.163}{E}.
$$

Indeed $FP/(10DGEl)=1+(1+j/A)/(10E)$, $Ft>d$ and
$t/P<6/Z^2+\Phi/P<0.061/E$ since $E\ge100$ and $Z\ge1000$.
Put $\rho=a_3/G^2$ and

$$
 T_0=P/(2Z^2)=\frac{d C j}{2 D T}.
$$

The sphere divided by $G^4$ gives

$$
 (P+t+\rho)^2=(P+\Phi)^2+(jx/G)^2+\rho^2 .
$$

It follows that

$$
 0<t-T_0<\Phi+T_0/(3E)
 <\frac1{B_0 T}\left(11+\frac{5j}{3D}\right). \tag{9b}
$$

For the lower bound compare with $(P+T_0+\rho)^2$.
We have $2P(\Phi-\rho)>2T_0\rho$ and
$(jx/G)^2>2PT_0+T_0^2$ by $Z^2\ge100E$. For the upper bound
use $\sqrt{a^2+b}<a+b/(2a)$ with $a=P+\Phi$ and
$(1+0.163/E)^2<1+1/(3E)$.

The right side of (9b) is below $1/2$. Thus $C\le DT$, since
otherwise $C\ge10DT$ and $T_0$ is integral. Now $2DT/C$ is
integral and the gap is at least $C/(2DT)$. Consequently

$$
 B_0 C<22D+10j/3,\qquad T>j>29C
$$

by $B_0\ge100$ and $C\ge10D$. On the other hand set

$$
 T_1=\frac{10E}{10E+1}T_0
     =\frac{d C(10E/T)}{2D h}.
$$

Then

$$
 0<t-T_1<\Phi+\frac{13T_0}{30E}
   <\frac1{B_0T}\left(11+\frac{13j}{6D}\right)<\frac12.
$$

If $j=10E+1$ then $h=1$, $10E/T=1/10$ and $2T_1$ is integral,
which is impossible. For every proper divisor $j$ we have
$T\le10E$, so $hT_1$ is integral. But

$$
 0<h(t-T_1)<10.1\left(\frac{11CD}{jT}+\frac{13C}{6T}\right)<1
$$

by $T>j>29C$ and $D\le C/10$. This proves the implication
in (9a). Its second bound now follows from $g\le L+e+k$
in (9) when $g\ge2L+2$.

### Complete list of shapes to test

For each $e$, use the divisors $j$ of $10E+1$ other than 1
([C06](common.md#c06)). Drop $(1+2j)\bmod9\in\lbrace 3,6\rbrace$
by C05. For $0\le g\le e+2L$ use the following table, which
unpacks [A1-K05](a1.md#a1-k05) and [A1-K06](a1.md#a1-k06).

| Range | Allowed $\delta$ |
|---|---|
| $L>2g$ | $L/2$ if integral. Require $j\bmod20\in\lbrace 1,9\rbrace$ when $g\ge1$ and $\delta=g+1$, and $\lbrace 11,19\rbrace$ otherwise. |
| $L=2g$ | None |
| $L<2g$ | $g$, and also $L-g$ if $g<L$ |

In particular $L=g+1<2g$ includes **both** $\delta=1$ and
$\delta=g$. At $g=1,\delta=2$ we have $L=4$, so $e\le3$.
The filters leave only $e=1,j=101$ there.
For the finite calculation take all $k\ge1$ allowed by (8) and
(9). None of the refinements (8a)–(8e), (9a) or the separate
moving-exponent bounds enter the counts.

<a id="conic"></a>

## 3. A ternary equation and a thin linear region

For all three rows of the depth calculation in A1-K06,
$H-a_3=M^2u$ for a positive integer $u$. Indeed $H-a_3$ is
divisible by 4 and by 5, so $H+a_3$ has depth one at 2 and
zero at 5. Use $H^2-a_3^2=M^2j^2(x^2+y^2)$.
Define

$$
 i=\min(n,L,2\delta),\quad
 P=10^{n-i},\quad R=h10^{L-i},\quad T=10^{2\delta-i},
 \quad D=Rj^2,\quad C=RM^2+2T.
$$

The word $H(1+h10^L)=A(Bx+y)+a_3$ gives

$$
 R H=P(Bx+y)-Tu,\qquad a_3=H-M^2u .
$$

The sphere becomes

$$
 \mathcal Q(x,y,u)=D(x^2+y^2)-2P(Bx+y)u+Cu^2=0 . \tag{10}
$$

The narrow region below makes the integer check considerably
smaller when $g$ grows. Write

$$
 X=qG,\quad Y_1=Mjx,\quad Y_2=Mjy,\quad
 t_1=EBA,\quad t_2=EA,\quad \beta=EQ_0GA+q,
 \quad S_0=\beta^2-t_2^2,\quad J=t_1^2-S_0 .
$$

Here $X\le Y_1<11X$, $Y_2<10ZX$ and $0<a_3<A$.
Moreover $J>q^2$ since $t_1/\beta=10E^2 Z/(EQ_0+b_3/10^{m_3})>0.989 Z$
and $q<\beta$. Put $D_0=\beta Y_2-t_2 H$. This is positive since
$r_2/\mathcal R>1/2$ by $r_1<11G$, $r_3<10/G$,
$r_2\ge ZG$, whereas $t_2/\beta<1/2$.
Expanding the word $\beta H=t_1Y_1+t_2Y_2+q a_3$
and the sphere gives

$$
 (JY_1+t_1qa_3)^2-JD_0^2=S_0(J+q^2)a_3^2 .
$$

Dividing by the positive conjugate sum, greater than $JX$,
gives

$$
 0<JY_1+t_1 q a_3-\sqrt J\,D_0<2 S_0 A^2/X .
$$

Use $K=(10ZX)^2$, $r=\lfloor\sqrt{K^2J}\rfloor$.
Since $D_0<10\beta ZX<K S_0 A^2/X$, we have the **integer** bound

$$
 0<\Lambda:=K(JY_1+t_1 q a_3)-r D_0<3K S_0 A^2/X. \tag{11}
$$

The three linear forms for [the finite quadratic test](window-arithmetic.md#quadratic)
are therefore

$$
 Y_1/(11X),\qquad a_3/A,\qquad X\Lambda/(3K S_0 A^2).
$$

To see independence, at fixed $Y_1,a_3$ the coefficient of
$y$ in $D_0$ is $\beta Mj-t_2 A/(1+h10^L)=Mj S_0/\beta>0$
by the word, and $r>0$.

Start with the lattice $R\mid P(Bx+y)-Tu$. The following two
optional splits suffice to reproduce the count quickly.

1. For $p^a\parallel j$, $p\nmid a_3H$ by the sphere and reduction.
   Since $u(2H-M^2u)=j^2(x^2+y^2)$, the two factors cannot
   both be divisible by $p$. Use $p^{2a}\mid u$ or
   $Rp^{2a}\mid 2P(Bx+y)-Cu$.
2. With $\Delta=P^2(B^2+1)-DC$,
   $X'=Dx-PBu$, $Y'=Dy-Pu$, equation (10) gives
   $(X')^2+(Y')^2=\Delta u^2$. Use the
   [prime-power alternatives](window-arithmetic.md#norm)
   at any desired factors of $\Delta$. Here
   $10^{2i}E^2\Delta=J+q^2>0$.

Retain only positive $EG\le x<11EG$, $B/10\le y<B$,
$A/10\le a_3<A$, $(xy,10)=1$ and $(a_3,q)=1$.

| $e$ | $\delta>g$ | $\delta=g$ | $\delta<g$ | Lifts |
|---:|---:|---:|---:|---:|
| 1 | 6 | 54 | 7 | 0 |
| 2 | 16 | 441 | 62 | 0 |
| 3 | 14 | 368 | 67 | 0 |
| 4 | 36 | 520 | 98 | 0 |
| 5 | 36 | 786 | 160 | 0 |
| 6 | 63 | 1,004 | 207 | 0 |
| 7 | 30 | 1,327 | 289 | 0 |
| 8 | 519 | 15,565 | 3,245 | 0 |
| 9 | 91 | 4,912 | 1,056 | 0 |
| 10 | 517 | 18,262 | 3,889 | 0 |
| 11 | 76 | 5,920 | 1,326 | 0 |
| 12 | 217 | 7,837 | 1,703 | 0 |
| 13 | 243 | 19,254 | 4,091 | 0 |
| 14 | 4,888 | 179,515 | 39,536 | 0 |
| 15 | 385 | 47,737 | 10,397 | 0 |
| 16 | 1,304 | 26,971 | 6,008 | 0 |
| 17 | 216 | 13,056 | 3,020 | 0 |
| 18 | 372 | 7,226 | 1,701 | 0 |
| **Total** | **9,029** | **350,755** | **76,862** | **0** |

The middle three columns count the $`436\,646`$ tuples
$(e,g,\delta,j,k)$ before the optional splits. This proves (7).
For $e\ge19$ the bounds and the quadratic test still apply.
