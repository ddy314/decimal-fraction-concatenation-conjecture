# DD. Joint slopes at 2 and 5 for odd one-digit tails

<a id="statement"></a>

## 1. A bound for moving prefix ratios and arbitrary surplus

Keep $t=m_2$, $n=n_3$, $B=b_1$, $b=b_2$, $c=b_3$,
$D=\gcd(B,b)$, $w=v_2(5Q+c)$ from
[the two prefix divisibilities](dd-odd-depth.md#two).
Write $`\alpha=\log_{10}2`$, $i=v_5(B)$ and $`\lambda=(\log_{10}B)/t`$.
Along every sequence of odd one-digit DD tails with $t\to\infty$
and $`\log_{10}D=o(t)`$ we have

$$
 \boxed{\alpha w+(1-\alpha)i\ \le\ \lambda(1-\lambda)t+o(t)
                    \ \le\ t/4+o(t).} \tag{1}
$$

In particular $w\le(1/(4\alpha)+o(1))t$ with $1/(4\alpha)<0.831$.
In the high ranges $w=2n-2$ or $w\ge2n$ this gives
$n\le(1/(8\alpha)+o(1))t$.

The joint bound is useful for $c=5$ even at low dyadic depth.
It gives

$$
 \log_{10}(B/5^i)\ \ge\ \lambda^2 t+\alpha w-o(t).
$$

Thus if the part of $B$ away from 5 has subexponential size,
the whole of $B$ must have subexponential size. More generally,
for each $\epsilon>0$, all sufficiently long exceptions to (1)
with the first $o(t)$ replaced by $\epsilon t$ must have
$D\ge10^{\eta t}$ for some $\eta=\eta(\epsilon)>0$.
The proof is ineffective.

### A pair of factors

Write $B=DX$, $b=DY$, $T=10^t$. By the linked divisibilities,

$$
 R=\frac{10Q+c}{XY}<111D^2,\qquad
 U=\frac{10b+c}{X},\qquad V=RX-10D
$$

are integers and $RY=10TD+U$. In particular

$$
 UV=P(T),\quad P(S)=100D^2 S+cR,\qquad
 u_2=-\frac{cR}{5D},\qquad u_5=-\frac{cR}{10D}.
$$

Both factors are positive and odd. Put $m_2'=\min(w,t)$,
$m_5'=\min(i,t)$. The two local approximations are

$$
 \begin{array}{ll}
 v_2(U-u_2)\ge m_2',&v_2(V+5D)\ge m_2',\\
 v_5(U-u_5)\ge m_5'-o(t),&v_5(V+10D)\ge m_5'-o(t).
 \end{array} \tag{2}
$$

The first line is [the simultaneous dyadic test](dd-odd-depth.md#two).
For the second use $V+10D=RX$, $X=B/D$ and
$10D(U-u_5)=U(V+10D)-100D^2T$.

Suppose (1) fails. Pass to a subsequence on which
$\lambda\to1-\theta$, $m_p'/t\to\mu_p$ and

$$
 C=\alpha\mu_2+(1-\alpha)\mu_5>\theta(1-\theta)=:\Delta .
$$

Indeed $V=RX-10D\ge1$ and $UV=P(T)$ imply $0\le\lambda\le1+o(1)$.
Truncation at $t$ in either depth still gives a strict violation
since $\min(\alpha,1-\alpha)>1/4$.
Use the field $F$ of rational sequences of logarithmic height
$o(t)$ along a nonprincipal ultrafilter, as in
[the Subspace Theorem estimate](a1-two-denominators.md#subspace).
Then $T$ is transcendental over $F$ and $R,D,u_2,u_5\in F$.
For at least one prime $p$ we have $\mu_p>0$. By (2)
the positive differences in that row, after clearing small
denominators, have size at least $p^{\mu_p t-o(t)}$.
Thus both $U,V$ grow exponentially and

$$
 U=10^{(\theta+o(1))t},\qquad V=10^{(1-\theta+o(1))t},
 \qquad 0<\theta<1 .
$$

<a id="bases"></a>

## 2. Product estimate for consecutive powers

Let $d\ge2$ be any fixed integer such that $1,U,\ldots,U^{d-1}$
are independent over $F(T)$. Choose $a=\lfloor\theta d\rfloor$,
$b'=d-1-a$ and form the list

$$
 \mathcal B=(V^a,\ldots,V,\ 1,\ U,\ldots,U^{b'}).
$$

Independence follows by multiplying the list by $U^a$ and
using $UV=P(T)$. Its real product has base-10 logarithm at most

$$
 \left(\frac{a(a+1)}2(1-\theta)+\frac{b'(b'+1)}2\theta+o(1)\right)t
 \le (\Delta d^2/2+o(1))t . \tag{3}
$$

Indeed twice the main coefficient equals
$\Delta d^2+(a-\theta d)(a+1-\theta d)$.
For $p=2,5$ let $`f_{p,j}(S,Z)`$, $0\le j<d$, be polynomials in
$F[S,Z]$ of $Z$-degree at most $d-1$. Suppose their values
at $S=0$ form a basis of the polynomials in $Z$ of degree below
$d$. If

$$
 \sum_{j=0}^{d-1} v_p\big(V^a f_{p,j}(T,U)\big)
     \ge \lambda_p t-o(t),
$$

then we claim

$$
 \alpha\lambda_2+(1-\alpha)\lambda_5\le\Delta d^2/2 . \tag{4}
$$

To see this, express the $d$ values using $\mathcal B$.
The matrix is polynomial in $T$ over $F$ and invertible at
$T=0$. In fact

$$
 V^a U^j=P(T)^{\min(a,j)}
 \begin{cases}
 V^{a-j}&j<a,\\
 U^{j-a}&j\ge a
 \end{cases}
$$

and $P(0)\ne0$. Let $l$ be a fixed common degree bound in $T$
for the two matrices. Use the integer coordinates
$T^i \mathcal B$, $0\le i\le N$, with $N\ge l$ fixed. They are
independent over $F$ by the independence over $F(T)$.
At infinity use the coordinates themselves. At each $p$
replace the rows $i\le N-l$ by

$$
 T^i V^a f_{p,j}(T,U),\qquad 0\le j<d .
$$

These forms are a basis by block triangularity. All unreplaced
entries are integers. Across the three places all powers
$T^i$ cancel. The [small-coefficient estimate](a1-two-denominators.md#subspace)
and (3) give

$$
 (N-l+1)\big(\alpha\lambda_2+(1-\alpha)\lambda_5\big)
     \le (N+1)\Delta d^2/2 .
$$

This holds for arbitrarily large fixed $N$, proving (4).

Take $`f_{p,j}=(Z-u_p)^j`$ at both primes. By (2) and (4),

$$
 C d(d-1)/2\le \Delta d^2/2 .
$$

Thus $d$ cannot be arbitrarily large. The element $U$ is
algebraic over $F(T)$. It cannot belong to $F(T)$ itself, since
a nonzero rational function of $T$ over $F$ has real size
$10^{(l+o(1))t}$ for an integer $l$, whereas $0<\theta<1$.

<a id="relation"></a>

## 3. The algebraic case

Now let $d=[F(T,U):F(T)]\ge2$. Clear the minimal polynomial to
obtain $f(S,Z)\in F[S,Z]$ of $Z$-degree $d$ with $f(T,U)=0$,
removing any common power of $S$. Thus $f(0,Z)\ne0$.
Choose $p=5$ if $\mu_5>0$ and $p=2$ otherwise.
Equation (2) forces $f(0,u_p)=0$, since a nonzero element of
$F$ has valuation $o(t)$ and

$$
 v_p\big(f(0,u_p)-f(T,U)\big)\ge\mu_p t-o(t).
$$

Write $f(0,Z)=(Z-u_p)^s Q_0(Z)$, $Q_0(u_p)\ne0$.

### A proper factor at zero

Suppose $s<d$. For every fixed $M\ge1$ there are polynomials
$L_M,Q_M$ in $F[S,Z]$ such that

$$
 f\equiv L_M Q_M\pmod {S^M},\qquad
 L_M(0,Z)=(Z-u_p)^s,\qquad Q_M(0,Z)=Q_0(Z),
$$

with $L_M$ monic of $Z$-degree $s$. For clarity start at
$M=1$ with the displayed factorization. If the coefficient of
$S^M$ in $f-L_M Q_M$ is $E$, solve

$$
 E=A Q_0+B(Z-u_p)^s,\qquad \deg A<s ,
$$

by inverting $Q_0$ modulo $(Z-u_p)^s$. Add $S^M A,S^M B$
to the two factors respectively. This proves the assertion even
if the degree of $f$ drops at $S=0$.

At $T,U$, the second factor has $p$-adic valuation $o(t)$
by comparison with $Q_0(u_p)$. Hence

$$
 v_p(L_M(T,U))\ge M t-o(t).
$$

In (4) use $L_M$ in place of $Z^s$ in the ordinary power basis at
$p$, retaining ordinary powers at the other prime. This is allowed
since $s<d$ and the leading coefficient of $L_M(0,Z)$ is 1.
We get $`M\log_{10}p\le\Delta d^2/2`$ for every fixed $M$,
a contradiction.

### Full multiplicity at zero

We are left with $f(0,Z)=c_0(Z-u_p)^d$, $c_0\in F^\times$.
For the other prime $l$, $f(T,U)=0$ gives

$$
 d\,v_l(U-u_p)\ge t-o(t)
$$

because $U$ is integral and $T=10^t$. This is impossible for
$p=5$, since $v_2(u_5)=-1$. Thus $p=2$, $\mu_5=0$ and
$\alpha\mu_2=C>\Delta$. Take the shifted powers
$(Z-u_2)^j$ at **both** primes in (4). We get

$$
 \Delta\frac{d^2}{2}\ \ge\
 C\frac{d(d-1)}2+(1-\alpha)\frac{d-1}{2}.
$$

This is impossible for $d\ge2$, since $1-\alpha>1/2$ and
$(d-1)/2\ge d/4\ge\Delta d$. This proves (1).

<a id="surplus"></a>

## 4. An upper bound for the surplus without any prime-power hypothesis

Retain the odd one-digit setting. Write $Z=10^n$, $L=10^k$,
$k=n_2+n-t-1$. Along any sequence with $t\to\infty$ we have

$$
 \boxed{\log(DUZ)=o(t)\quad\Longrightarrow\quad
              k\le (7/4+o(1))t .} \tag{5}
$$

In particular in the high ranges it suffices that $\log(DU)=o(t)$
by [the two divisibilities](dd-odd-depth.md#two). This includes
the [possible tail-5 progression](dd-odd-depth.md#five).
The bound applies however the prime powers of $X,Y$ are assigned
to the signs. Its threshold is ineffective.

### An equation in the smaller gap

Here reset $T=10^{t+1}$ and use the field $F$ of small rational
sequences as in Section 1. Write $x=a_1$, $y=a_2$, $C=Da_3$ and

$$
 RY=DT+U,\qquad UX=10DY+c,\qquad
 W=D\alpha-RXy=DTLx-(RX-DZ)y+C .
$$

Thus $X,Y$ are affine in $T$ over $F$ and both have size
$T^{1+o(1)}$. Suppose (5) fails by a positive multiple of $t$.
Then $r_2=L T^{o(1)}$, $r_3=T^{o(1)}$, $r_1/\mathcal R<2/L$
and $r_1=T^{o(1)}$. The last estimate also follows directly
from $\mathcal R<\tfrac54(r_2+r_3)$ and the lower bound
$r_2\ge L/Z$, since the other terms of the word after division
by $\beta$ are $o(r_2)$. Indeed $Zy/\beta=(Zb/\beta)r_2=o(r_2)$
and $a_3/\beta=o(r_2)$, whereas
$TLx/\beta=(TB/\beta)Lr_1$ with $TB/\beta=1+o(1)$.
Consequently $x=T^{1+o(1)}$ and

$$
 1\le W=DRXY\frac{r_1^2+r_3^2}{\mathcal R+r_2}
       =T^{2+o(1)}/L .
$$

After passing to a subsequence put $\lambda=\lim\log_T W$.
Thus $0\le\lambda<1/4$ and $L=T^{2-\lambda+o(1)}$.
If $\lambda=0$, the part $`d_{2,+}`$ assigned to $W$ divides $cW$.
Indeed for $p^a\parallel Y$ the product of the two signs
has valuation at least $2a-2v_p(c)$ by
[(6)](dd-odd-depth.md#signs). The larger valuation is at least
$a-v_p(c)$. Thus [(11)](dd-odd-depth.md#second) would give
$Y=T^{o(1)}$, impossible. We may take $0<\lambda<1/4$.

Eliminate $y$ from $W$ and the product of the two signs. We get

$$
 \begin{aligned}
 P&=(RX+DZ)W^2-2RX C W\\
  &\qquad+R^2Y^2(RX-DZ)\big(x^2+(CX/c)^2\big)\\
  &=2RXDTLxW . \tag{6}
 \end{aligned}
$$

In particular $P$ is linear in $1,W,W^2,x^2$ over $F[T]$.
Its $x^2$ coefficient is nonzero at $T=0$ since $Y(0)=U/R$
and $RX(0)=10D+cR/U$ is a dyadic unit while $DZ$ is even.

### Four coordinates and an integer square

If $1,W,W^2,x^2$ were independent over $F(T)$, take the
coordinates $T^i(1,W,W^2,x^2)$ for $0\le i\le N$.
Use them at infinity. At both finite places replace $T^i x^2$
by $T^i P$ for $0\le i\le N-5$. These are bases by the
nonvanishing at zero, as in Section 2. Each full row costs
$T^{2+3\lambda+o(1)}$ at infinity after removing $T^i$.
At 2 and 5 combined (6) saves at least $TL$ in each replaced
row, since the remaining factors on the right are integers.
The powers of $T^i$ cancel. Since

$$
 3-\lambda>2+3\lambda ,
$$

large fixed $N$ contradicts the
[Subspace Theorem estimate](a1-two-denominators.md#subspace).
But $1,W,W^2$ are independent over $F(T)$, since the three real
exponents $0,\lambda,2\lambda$ are distinct modulo 1.
Hence $x^2$ is a polynomial of degree at most two in $W$
over $F(T)$. By (6) so is $TLxW$.

For either polynomial, each nonzero term has real exponent
$m+j\lambda$ with $m$ an integer and $0\le j\le2$. These exponents
are distinct. The full exponents of $x^2$ and $TLxW$ are 2 and 4.
Thus in both cases the leading term comes from $j=0$. A rational
function of $T$ differs from its leading monomial by a relative
$O(T^{-1+o(1)})$. All terms with $j>0$ are smaller than the
leading term by a factor at least $T^{1-2\lambda-o(1)}$.
For some nonzero $a,b\in F$ we obtain

$$
 \frac{x^2}{T^2}=a+O(T^{-1+2\lambda+o(1)}),\qquad
 \frac{TLxW}{T^4}=b+O(T^{-1+2\lambda+o(1)}).
$$

Put $S=T^2/L$. This is an integer power of 10 of size
$T^{\lambda+o(1)}$. Squaring the second estimate and dividing
by the first gives

$$
 W^2-\frac{b^2}{a}S^2=O(T^{-1+4\lambda+o(1)}).
$$

The left side has denominator $T^{o(1)}$. Since $4\lambda<1$
it must vanish. This forces $v_2(W)=\lambda t+o(t)$.
On the other hand

$$
 W(W+2RXy)=R^2Y^2\big(x^2+(CX/c)^2\big)
$$

has dyadic valuation at most $2v_2(C)+1=o(t)$, since $R,Y,X,c$
are odd and two odd squares add to 2 modulo 4. This contradiction
proves (5).
