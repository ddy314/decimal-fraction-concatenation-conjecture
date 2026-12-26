# One large continued fraction digit for the product of two coprime moduli

The fourth-precision congruence can be joined to a second, coprime,
modulus of size up to order $z^2$. On their product there is a
continued fraction criterion in which two **intervals alone** imply
the exact norm equation. Only one Euclidean stopping position needs
to be inspected. A digit in the second interval determines
at most one integral $k$, independently of the chosen roots and the
square part removed from the second modulus.

Use $z=10^E$, $E\ge3$, and put
$$
 h=25z/2,\quad d=2639 z^2/4-31,\quad C=744z^2/5,\quad
 S=d+h^2=816 z^2-31,\qquad Y=dk+h C .
$$
For every positive $g$ with $g^2\mid S$ set
$$
       S'=S/g^2,\qquad M=C^2 S',\qquad H=C^2/18.
$$
Choose $0<R<M$ by all the following conditions.
$$
 \begin{aligned}
 R^2&\equiv d\pmod{C^2},&
 R&\equiv z\pmod {31},&
 (R^2-d)/C^2&\equiv1\pmod2,\\
 R&\equiv (25/408)\beta\pmod{S'},&
 \beta^2&\equiv-1581\pmod {S'} .
 \end{aligned}                                                    \tag{1}
$$
The last two conditions are vacuous for $S'=1$. Take the usual
finite regular continued fraction of $R/M$, ending in a digit
at least two. Look for an upper convergent $a/x$ with next digit
$D$ satisfying
$$
     \boxed{\qquad 130 z^2<g x<135 z^2,\qquad
                             24z<D<26z.\qquad}                 \tag{2}
$$
Only inspect the **last convergent with $d x^2<M$**. In fact every
potential hit has $d x^2<M$ and the following denominator exceeds
$24z x>\sqrt{M/d}$.

**Theorem.** Each hit in (2) satisfies the exact identities
$$
   y=M a-R x>0,\qquad y^2-d x^2=M,\qquad
   D=\left\lfloor\frac yx\right\rfloor
           -\left\lceil\frac{dx}{y}\right\rceil.               \tag{3}
$$
Recover
$$
                  X=-g x,\qquad k=(g y-h C)/d .                \tag{4}
$$
This point satisfies the original conic over the rationals.
Test integrality and the [original conditions](a2-ray24.md#1-integer-recovery-first-pair-tests-and-the-finite-certificate).
Every legal solution occurs. Among all roots and choices of $g$,
**two legal solutions with the same digit $D$ must coincide**.

There is a wider test using the same stopping position. Require an
upper convergent and simply
$$
                            y^2<2M.                           \tag{4a}
$$
This recovers **all** positive pairs of norm $M$ with $d x^2<M$
and $y\equiv-Rx\bmod M$. It enforces the norm even before imposing
the lower bound on $x$ or testing a digit. At every hit of (2) the
inverse $R^*$ of $R$ modulo $M$, taken between zero and $M$, gives
the same digit $D$ in the continued fraction of $R^*/M$, at the
last convergent of denominator below $\sqrt{2M}$.

The test is for one exponent. It does not establish that the required
digits are absent. It can require factoring $S$, whereas the
[shortest-vector test](a2-ray24-fourth-root.md) uses only the first
modulus and does not require this factorization.

## Joining the two root problems

We have $(C,S)=(d,CS)=1$. Indeed the only primes in $C$ are
$2,3,5,31$, none divides $d$ or $S$, and $(d,S)=(d,h^2)=1$.
Modulo $S'$ one has
$$
    d\equiv-h^2\equiv-625\cdot31/3264
                           =-(25/408)^2\,1581 .
$$
All denominators are units, since $S$ is prime to $2,3,5,17$.
Thus (1) imposes the full root congruence modulo $M$.
The first root restricts to the
[original fourth-precision branch](a2-ray24-fourth-root.md#the-branch-and-the-shortest-vector)
modulo $H$. Each of the four branches lifts to two roots on $C^2$
meeting (1). At 2 the two lifts differing by the 2-part of $H$
toggle the parity of $(R^2-d)/C^2$, as one sees by adding half
the 2-part of $C^2$ locally. The odd factor of nine introduces
two choices at 3, since $d\equiv1\pmod3$.

At an odd prime $p\mid S$ a positive power left in $S'$ allows
two roots if $p\equiv1\pmod4$ and none otherwise, since
$d\equiv-h^2\pmod{S'}$. Consequently the total number of pairs
$(g,R)$ equals zero if any $p\equiv3\pmod4$ divides $S$ to odd
order. Otherwise it is exactly
$$
                     8\prod_{p\mid S,\ p\equiv1\bmod4}(1+v_p(S)).
$$
Here an exponent $e$ at a split prime gives two choices for each
positive remaining exponent $e-2j$ and one for zero.

For a solution the norm identity $Y^2-dX^2=C^2 S$ holds and
$(X,C)=1$. Take $g=\gcd(X,Y)$. Then $g^2\mid S$ and the coprime
positive pair $(y,x)=(Y/g,-X/g)$ has norm $M$. In particular
$(x,M)=1$. Set $R\equiv-y/x\pmod M$. The original residue
$X\equiv zk\pmod{31}$ and $d\equiv z^2\pmod{31}$ give
$R\equiv z\pmod{31}$. Since $x$ is odd,
$$
          (R^2-d)x^2\equiv y^2-dx^2=M\pmod{2M}.
$$
This gives the parity in (1). Conversely (3) implies
$X^2=d k^2+2h C k-C^2$ on substitution of (4).

## Two Euclidean stopping positions

At the stated forward stop, $(y^2-d x^2)/M$ is an integer by (1).
If (4a) holds, it lies strictly between $-1$ and $2$. It cannot
be zero, since $d\equiv8\bmod13$ is a nonsquare. Hence it is one.
Conversely let $x,y$ be any positive pair of norm $M$ with
$d x^2<M$ and $y\equiv-Rx\bmod M$. Then (4a) holds.
Writing $a=(R x+y)/M$, $b=(R^2-d)/M$ gives
$$
                    1=M a^2-2R ax+b x^2 .
$$
In particular $(x,M)=(a,x)=(x,y)=1$. We also have
$(y,M)=1$ because $(d,M)=1$.
Since $M/(xy)>\sqrt{d/2}>2$, the inequality
$0<a/x-R/M=y/(M x)<1/(2x^2)$ makes $a/x$ an upper convergent.
If $x_-$ denotes the preceding denominator, the next complete
quotient is
$$
                       \frac{M}{xy}-\frac{x_-}{x}.             \tag{4b}
$$
This follows from the determinant one identity for consecutive
convergents. The next denominator exceeds $M/y-x$, which in turn
exceeds $\sqrt{M/d}$. This proves the stopping assertion, including
uniqueness for the wider test.

At the inverse root put $a^*=(R^* y+x)/M$. It is integral and
$(a^*,y)=1$. Interchanging $x,y$ in the approximation gives the
upper convergent $a^*/y$ with next denominator greater than
$M/x-y>\sqrt{2M}$. For $x>1$ the preceding denominators satisfy
$$
               x_-=y\bmod x,\qquad y_-=(-d x)\bmod y,
$$
using least positive remainders. Indeed $a y\equiv1\bmod x$ and
$a^*(-d x)\equiv1\bmod y$ by the norm identity, and each upper
convergent has determinant one with its predecessor. Now
$M/(xy)=y/x-dx/y$. Subtracting $x_-/x$ or $y_-/y$ and taking
floors gives the same digit in (3).

## Why the digit is forced

Let $x,y$ be the pair of a solution. The sharpened window and the original
bounds on $N$ give $130<-X/z^2<135$. Put
$$
       u=g x/z^2,\qquad v=g y/z^3,\qquad
       d_0=d/z^2,\qquad M_0=C^2 S/z^6.
$$
Here $659<d_0<660$, $18060000<M_0<18070000$ and
$v^2=M_0+d_0 u^2$. These bounds imply
$$
  24.3<\frac{M_0}{u\sqrt{M_0+d_0u^2}}
              =\frac{M}{zxy}<25.8 .                          \tag{5}
$$
We have $d x^2<M$ and $x>1$ since $g\le\sqrt S<29z$.
The preceding stopping argument applies. As $0<x_-<x$, (4b)
and (5) prove (2).

Conversely, suppose (2) holds. Formula (4b) for a convergent
uses no norm assumption, so $24<M/(zxy)$. In particular
$$
     0<v<\frac{18070000}{24\cdot130}<\sqrt{2M_0}.
$$
This is (4a), proving (3). In particular the upper bound on $D$
is redundant if the interval for $g x$ has already been imposed.

To read $k$ from $D$ alone, on the possible real interval define
$$
      F(k)=\frac{C^2S}{Y\sqrt{d k^2+2h C k-C^2}} .
$$
It satisfies $D<F(k)<D+2$. Throughout the subinterval cut out by
$5.39<k/z<5.49$ and $130<\sqrt{d k^2+2h C k-C^2}/z^2<135$
we have
$$
     -F'(k)=F(k)\left(\frac dY+
             \frac{Y}{d k^2+2h C k-C^2}\right)
                 >24.3\cdot5400/135^2>7 .
$$
Here $Y/z^3>659\cdot5.39+1860>5400$. Thus the interval for $k$
has length less than $2/7$. Its endpoints can also be tested by
squaring positive quantities. This proves the injectivity assertion.

## What taking powers adds

There is a long sequence of further large digits above a hit.
For every $n\ge1$ put
$$
 y_n+x_n\sqrt d=2\left(\frac{y+x\sqrt d}{2}\right)^n,\qquad
 M_n=4(M/4)^n,\qquad R_n\equiv-y_n/x_n\pmod{M_n}.
$$
Then $y_n,x_n$ are coprime odd integers with norm $M_n$ and
$R_n$ is the **unique** root of $d$ modulo $M_n$ that agrees with
$R$ modulo $M/2$ and has $(R_n^2-d)/M_n$ odd. In particular
the lifted roots can be specified from $R$ without the pair.

Indeed at 2 let $\rho^2=d$ be an exact local root. The two
quantities $y\pm\rho x$ have orders $1,v_2(M)-1$ in some
order. Dividing by two and taking powers gives orders
$0,n(v_2(M)-2)$, so $y_n,x_n$ are odd by addition and subtraction.
At an odd prime dividing $M$, one local factor is a unit and
the other has order $v_p(M)$, proving primitivity there as well.
Any common prime would divide $M_n$. The same calculation retains
the chosen root at each odd prime and modulo the 2-part of $M/2$.
At 2, the parity condition selects one of the two possible lifts
of the specified sign. These facts prove the assertions.

Write $\lambda=\operatorname{arsinh}(\sqrt d\,x/\sqrt M)$.
Then $0<\lambda<3/4$ by (2), and
$$
       F_n=\frac{M_n}{x_n y_n}
                  =\frac{2\sqrt d}{\sinh(2n\lambda)}
                      >100 z\exp(-3n/2).
$$
In particular for $1\le n\le E$ this exceeds two.
The convergent of $R_n/M_n$ with denominator $x_n$ is forced by
the same approximation criterion, and the next digit $D_n$ satisfies
$F_n-2<D_n<F_n$. For example every $n\le E/2$ has
$D_n>100z\exp(-3E/4)-2$.

These are simultaneous conditions on the roots at the coprime
prime powers. They do not multiply the strength of (2) by themselves.
Once a hit satisfies the two intervals, the norm identity alone
constructs the whole sequence, including the parity at 2. The
conditions on $k$ in (4) and the original windows are unnecessary
for that construction.

The [checker](../checks/ray24/digit_agent_transport_crt.py)
verifies the margins by rational inequalities, the root counts on
small exponents, the coprime reduction on the known large conic
point, and the continued fraction identities on model norm pairs.
