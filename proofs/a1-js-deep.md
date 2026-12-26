# A1. Differentiating the deep contact wall

<a id="result"></a>

## 1. The wall above twice the depth

Assume [the truncated height inequality (V)](window-torus.md#scope).
On the first contact wall
$$
 k+r=g,\qquad k+s\ge2g+2,\qquad N\le2k,
$$
**there are only finitely many lifts with $n_3>2g$.**
Together with [the first-block depth theorem](a1-wall-depth.md#result)
this proves finiteness for the entire failure of `(2S)`. In particular
[the fixed polynomial description](a1-js-rays.md#result) now applies
on the whole wall outside a finite set. The cutoff is ineffective.

The difficulty for $n_3>2g$ is that the first denominator and the
normalized third denominator can vary independently over the decimal
powers. A logarithmic differential in these two variables has a small
allowance in (V). We use that allowance to control the denominators of
three successive derivatives. At the real place the first numerator
is very close to a quadratic polynomial in the third denominator.
The product formula turns this approximation into an identity.
The same differential operator then removes the common-prime poles
of a second coordinate. Two polynomial identities are incompatible
with the sphere.

### Notation and size bounds

We argue along a hypothetical infinite sequence. Use the notation
and preliminary reductions of [the depth calculation](a1-wall-depth.md#result),
including the [near-beta exclusion](a1-js-torus.md#result) under (V).
Write $x=a_1$, $y=a_2$, $z=a_3$ and
$$
 \begin{gathered}
 n=n_3,\quad m=m_3,\quad T=10^n,\quad
 G=10^g,\quad Z=10^k,\quad H=10^h=GZ,\quad h=2k+r,\\
 b=b_1=H-w,\qquad E=b_2=10^\nu,\quad
 P=10b+1,\quad L=10EGZ=10^{2k+s},\\
 g+1\le\nu\le2g-3r-1,\qquad s=\nu+r+1,\quad
 3r\le g-2,\qquad 0<w\le10^r/2 .
 \end{gathered} \tag{1}
$$
The last bound follows from the [sharper wall estimate](a1-contact-windows.md#shells).
Let $`\alpha=\log_{10}2`$, $\beta=1-\alpha$ and
$$
 \begin{gathered}
 i=v_2(b)=v_2(w)\ge\nu,\qquad f=v_5(b)=v_5(w)<\nu,\quad t=i-\nu,\\
 \chi=r-\alpha i-\beta f,\qquad
 0\le\chi\le(1/3-\alpha)g,\qquad r\ge\alpha g .
 \end{gathered} \tag{2}
$$
The regular deep case has
$$
 \begin{gathered}
 d=d_5>g,\qquad m=3d,\qquad n=3d-g,\qquad
 q=d_2-d=\begin{cases}0&t=0,\\ (2t+1)/3&t>0,\end{cases}\\
 v=\frac{b_3}{10^{m+\nu}}=\frac{2^q j}{10^{2d}},\qquad
 (j,10)=1,\qquad 1/10\le Ev<1,\\
 B=b/(2^i5^f),\qquad D=\gcd(B,j),\qquad I=B/D,\qquad J=j/D .
 \end{gathered} \tag{3}
$$
In fact $n>2g$ forces $d_2,d_5>g$ and $i\ge\nu$ by
[the two depth comparisons](a1-wall-depth.md#result). We have
$j\mid BP$, $B\mid j(2^{-q}10^{2d}+j)$ and $J\mid P$.
All lengths are $O(g)$ and $g$ tends to infinity.

The [last step of the depth proof](a1-wall-depth.md#last) shows
that $b,v$ are algebraically independent over the decimal torus
field along the sequence. It also gives
$$
 \log_{10}D\ge2k-o(g),\qquad \log_{10}I\le\chi+o(g).
 \tag{4}
$$
Here and below we use the [sequence field](window-torus.md#scale)
at scale $g$, with small field $F$ and torus $\mathbb T$ containing
the decimal powers in (1). We use only the weaker version of the
radical bound in (4), dropping the nonnegative $2k-s$.

A useful margin follows already from (1)–(4). Since
$`\log_{10}j=2d-\alpha q-\nu+O(1)`$ and $J\le P$,
$$
 2d\le\nu+\alpha q+\log_{10}D+h+O(1).
$$
Consequently
$$
 \begin{aligned}
 d-2\alpha q-\log_{10}J-(\nu-g)
  &=g+\log_{10}D-d-\alpha q+O(1)\\
  &\ge\tfrac12(2g-\nu-r-3\alpha q)-o(g)\\
  &\ge\alpha g-o(g).
 \end{aligned} \tag{5}
$$
For the last step use $2g-\nu\ge3r+1$ and
$3\alpha q\le 2\alpha t+\alpha\le2r-2\alpha g+\alpha$.
Throughout the proof we have the strict inequality
$$
 8\chi\le8(1/3-\alpha)g<\alpha g,
 \tag{6}
$$
since $\alpha>3/10$.

<a id="field"></a>

## 2. The two independent variables

Use the scaled sphere and the affine identity from
[the JS boundary argument](a1-js-torus.md#conic),
$$
 \begin{gathered}
 X_1=EGx/b,\quad X_2=Gy,\quad X_3=z/(Tv),\quad
 \rho=EG\mathcal R,\quad A=10bZ,\quad C=P+v,\\
 X_1^2+X_2^2+X_3^2=\rho^2,\qquad
 A X_1+X_2/G+v X_3=C\rho,\\
 \lambda=E/G,\qquad y=\lambda x+c,\qquad
 c=10G\lambda w-10^s\bigl(1/2+10^{-r-1}(1-G^{-1})+10^{-s}\bigr).
 \end{gathered} \tag{7}
$$
In particular $c\le-E(1-G^{-1})-1$ by (1), and
$x\asymp GH$, $y\asymp L$.

We first check that $x,y,z$ are algebraic over $F(\mathbb T,b,v)$.
On the affine denominator locus take the coordinates
$$
 b,\quad v,\quad bP/v,\quad v(1+v)/b
$$
together with the torus coordinates and their inverses. These
are integral outside $S=\{\infty,2,5\}$ by (3) and the divisibilities.
With $\eta_0$ the log volume form of the torus, the top form
$$
 \omega=\eta_0\wedge db\wedge d\log v \tag{8}
$$
is regular on any smooth resolution over this affine locus. Along
$v=0$ the regularity of $bP/v$ forces $b=0$ or $-1/10$ on each
divisor. The restriction of $db$ therefore kills the possible
residue.

If the projective solution of (7) were free, apply
[the relative conic differential](a1-wall-depth.md#conic) with
base form (8) in place of $\eta_0\wedge db$. Its regularity
with the single projective hyperplane pole is unchanged by
[the relative residue calculation](window-torus.md#conic).
The added $d\log v$ costs nothing at the three places.
More explicitly, at infinity the gain is at least
$h+k+2g-r$ in decimal logarithms, using $db=-dw$ in the wedge
and the second expression in [formula (9)](a1-js-torus.md#conic).
At 2 and 5, use $`db=b\,d\log b`$ and the two local choices of
[formula (7)](a1-wall-depth.md#conic). For $n>2g$ the additional
gains are $d+2t-2q\ge d$ at 2 and $d$ at 5. The outside cost
is at most $`\log_{10}(xJ)`$ by clearing with $BJ$. This requires
$$
 2k+d\le\log_{10}j+o(g)=2d-\alpha q-\nu+o(g).
$$
It contradicts $d\le h+(\nu+\alpha q)/2+O(1)$ since
$h=2k+r$ and $\nu/2-r\ge g/6$. Thus the projective point is
algebraic. The nonzero $c$ in (7) fixes its scale.

Let $K=F(\mathbb T,b,v,x,y,z)$. By separability there is a unique
derivation $\partial$ on $K$ over $F(\mathbb T,b)$ with
$\partial v=v$. Equivalently, for $a\in K$,
$$
 \eta_0\wedge db\wedge da=(\partial a)\omega.
 \tag{9}
$$

<a id="derivative"></a>

## 3. A derivative estimate from (V)

For any fixed finite list of functions $a\in K$ there are
nonnegative local losses $\ell_u$ at the places of $\mathbb Q$,
common to the list, with
$$
 \sum_u\ell_u\le\chi+o(g), \tag{10}
$$
such that, along the sequence,
$$
 \begin{array}{ll}
 |\partial a|_u\le10^{\ell_u}|a|_u & (u\in S),\\
 |\partial a|_p\le10^{\ell_p}\max(1,|a|_p)^2 & (p\notin S).
 \end{array} \tag{11}
$$
Absolute values at finite places are normalized by $|p|_p=p^{-1}$.
We can include the first two derivatives of every function in
the list. For $0\le j_0\le3$ this gives
$$
 \begin{array}{ll}
 |\partial^{j_0}a|_u\le 10^{j_0\ell_u}|a|_u & (u\in S),\\
 |\partial^{j_0}a|_p\le 10^{(2^{j_0}-1)\ell_p} &
      (p\notin S,\ |a|_p\le1).
 \end{array} \tag{12}
$$

### Proof of (10) and (11)

Use a resolution over the affine locus in Section 2 with $x,y,z$
also included. These extra coordinates are integral and (8) stays
regular by the same residue argument. We give the details of the
local height comparison, since an estimate with the full radical
of $v$ as an extra cost would be insufficient.

Use the absolute construction in [the top differential test](window-torus.md#volume).
Take a finitely generated field of definition inside $F$ carrying
the data, including the finite list and all identities (9) in use.
On the total space over a model of this field, wedge the forms
with the logarithmic differentials of a transcendence basis of
the small field of definition. Denote the resulting absolute form
from (8) by $\Omega$. Take a smooth projective model with the graphs
of the functions $a$ in projective lines and a reduced normal
crossings divisor $D'$ containing all zeros and poles needed in
the logarithmic expressions below. Include the affine coordinates,
the base boundary and the original boundary as in the linked proof.
Put
$$
 \mathscr L=\operatorname{div}(\Omega)+D' .
$$
Write $\lambda_u(\mathscr L)$ for its local heights in base ten and
$n_p$ for the truncated local contribution of $D'$ outside $S$ in
the same units. By (V), genericity and the $O(g)$ height bound,
$$
 \sum_u\lambda_u(\mathscr L)-\sum_{p\notin S} n_p\le o(g).
 \tag{13}
$$
All comparisons below use the same fixed models. Constants from
local height choices have bounded total size.

At infinity let $`\kappa_\infty=-w`$ and at $2,5$ let $\kappa_u=b$.
Then both $\Omega/\kappa_u$ and
$(\partial a/a)\Omega/\kappa_u$ for nonzero $a$ are wedges of
logarithmic differentials, or zero. Indeed the torus wedge
replaces $db$ by $`-w\,d\log w`$ or $`b\,d\log b`$ respectively,
and (9) replaces $d\log v$ by $d\log a$. Consequently
$$
 \lambda_u(\mathscr L)+\log_{10}|\kappa_u|_u+O(1)
 \ \ge\ \log_{10}\max(1,|\partial a/a|_u).
 \tag{14}
$$

Outside $S$ we use ordinary differentials before adding $D'$.
The form $\Omega$ is regular over the affine open up to a base
error. The form $(\partial a)\Omega$ in (9) has, over the same
open, poles bounded by twice the pullback of infinity from the
projective line of $a$. This follows from
$da=-a^2 d(1/a)$ in the other chart. These divisor comparisons
hold on the whole projective model after adding a fixed effective
divisor from the small base and a fixed multiple of the affine
infinities, by properness over the affine locus. As in
[the top differential test](window-torus.md#volume), their total
outside contribution is $o(g)$ by integrality and the small heights
of the base coefficients. The local height of $D'$ pays $n_p$.
Thus there are errors $e_p\ge0$ of total size $o(g)$ with
$$
 \lambda_p(\mathscr L)-n_p+e_p
 \ \ge\ \log_{10}\max\left(1,
      \frac{|\partial a|_p}{\max(1,|a|_p)^2}\right).
 \tag{15}
$$
These inequalities also hold when $\partial a=0$, using just
$\Omega$. The finite list allows the same error bounds for every
function. Take the left sides of (14) and (15) for $\ell_u$.
In (13) the additional sum from (14) is
$`\log_{10}w-\alpha i-\beta f\le\chi`$. This proves the estimate.

<a id="real"></a>

## 4. A quadratic approximation with three derivatives

Let
$$
 \mathcal L=\partial(\partial-1)(\partial-2).
$$
We will show $\mathcal L x=0$. Use the finite list of Section 3
for all the functions used in the estimates, including the
derivatives in (12).

For the real calculation, extend the ordering induced by the
sequence to a real closure, and extend $\partial$ to algebraic
elements by separability. We use the notation $O_3(M)$ to mean
that the derivatives of orders $j_0=0,1,2,3$ have absolute values
at most
$$
 C_0\,10^{j_0\ell_\infty}M
$$
with a fixed real constant $C_0$. This is an estimate on values.
No differentiation of $`\ell_\infty`$ or the bounds is intended.
The notation obeys the product rule for bounds, and an
$O_3(M)$ function of absolute value $\gg M$ has reciprocal
$O_3(1/M)$ by differentiating the reciprocal identity.

Put
$$
 \sigma=\frac{X_2}{ZX_1}=\frac bH\left(1+\frac{c}{\lambda x}\right),
 \qquad \tau=\frac{X_3}{ZX_1},\qquad \xi=\frac vP .
$$
By the digit bounds and (12),
$$
 \sigma=O_3(1),\quad \sigma\asymp1,\quad
 \tau=O_3(10^{-k-2g}),\quad \xi=O_3(10^{-h-\nu}).
$$
Divide (7) by $ZX_1$ and set $A_0=10b/P$, $B_0=1/(GP)$.
Then
$$
 \begin{aligned}
 F_0(\sigma,\xi)
   &=(1+\xi)^2(\sigma^2+Z^{-2})-(A_0+B_0\sigma)^2\\
   &=2\xi\tau(A_0+B_0\sigma)-(1+2\xi)\tau^2
     =O_3(10^{-2k-4g}),
 \end{aligned} \tag{16}
$$
since $h+\nu\ge k+2g$.

The positive root $\sigma_0$ of $F_0(\sigma_0,0)=0$ tends to
one and the partial derivative in the first argument tends to
two there. There are bounded $\partial$-constants $\sigma_1,\sigma_2$
such that
$$
 \sigma_*=\sigma_0+\sigma_1\xi+\sigma_2\xi^2,\qquad
 F_0(\sigma_*,\xi)=O_3(10^{-3(h+\nu)}).
$$
Indeed cancel the coefficients of $\xi,\xi^2$ in turn using the
nonzero partial derivative. All these coefficients are algebraic
over $F(\mathbb T,b)$, hence killed by $\partial$.
The difference of the two values of $F_0$ factors as
$\sigma-\sigma_*$ times
$$
 ((1+\xi)^2-B_0^2)(\sigma+\sigma_*)-2A_0B_0 ,
$$
which is $O_3(1)$ and bounded away from zero. Thus
$$
 \sigma=\sigma_*+O_3(10^{-2k-4g}). \tag{17}
$$

Write $W=H\sigma/b-1=c/(\lambda x)$,
$W_0=H\sigma_0/b-1$. The lower bound on $|c|$ in Section 2 gives
$|W|\gg10^{-h}$ since $|c|\ge E(1-G^{-1})$ and
$\lambda x\asymp EH$. This holds even at $w=10^r/2$.

By (17) the difference $W-W_0$ is $O_3(10^{-h-\nu})$,
so $|W_0|\asymp|W|$. With $u_j=H\sigma_j/(bW_0)$ for $j=1,2$,
$$
 \frac{W}{W_0}=1+u_1\xi+u_2\xi^2+O_3(10^{h-2k-4g}),
 \qquad |u_j|\ll 10^h .
$$
Multiplying out the quadratic reciprocal gives
$$
 x=\frac{c}{\lambda W_0}
    \left(1-u_1\xi+(u_1^2-u_2)\xi^2\right)
    +O_3\left(10^{h+g}(10^{-3\nu}+10^{h-2k-4g})\right).
 \tag{18}
$$
Indeed each $u_j\xi$ is $O_3(10^{-\nu})$ and
$|c/(\lambda W_0)|\asymp x$. The last error in (18) is
$O_3(10^{-r})$ by $h=2g-r$ and $\nu\ge g$.

The polynomial in (18) is killed by $\mathcal L$ since
$\partial\xi=\xi$. Thus
$$
 |\mathcal L x|_\infty \ll 10^{-r+3\ell_\infty}.
$$
At finite places $x$ is integral, so (12) gives
$|\mathcal L x|_p\le10^{7\ell_p}$. If $\mathcal L x\ne0$,
the product formula applied to its rational values would give
$r\le7\chi+o(g)$, contrary to (2) and (6). We have proved
$$
 \boxed{\mathcal L x=\mathcal L y=0}, \tag{19}
$$
where the second assertion follows from (7).

<a id="poles"></a>

## 5. Removing the common-prime poles

Set
$$
 R=\rho/G,\qquad U=R-X_3/G .
$$
We next prove $\mathcal L U=0$.

At infinity, $R/y$ is the positive square root of
$1+(Z^{-2}+\tau^2)/\sigma^2$. Hence (17) gives
$$
 \frac Ry=\sqrt{1+Z^{-2}/\sigma_0^2}
     +O_3(10^{-2k-h-\nu}+10^{-2k-4g}).
$$
For the derivative bounds one may factor the difference of the
squares. The sum of the roots is bounded away from zero and
$O_3(1)$ by (12) for $R/y$. As $y\asymp L$ and
$X_3/G=O_3(10^{\nu-g})$, (19) implies
$$
 |\mathcal L U|_\infty \ll 10^{\nu-g+3\ell_\infty}.
 \tag{20}
$$
At 2 and 5 the relation
$$
 \frac{\rho}{X_3}-1
 =\frac{T(Lx+y)/z-P/v}{1+P/v}
$$
gives depths $2d-q$ and $2d$ respectively, since $n>2d$,
$P$ and $z$ are units there and $Lx+y$ is integral.
The depths of $X_3/G$ are $-d-q$ and $-d$. Thus $U$ has
depths $d-2q$ and $d$, so (12) gives
$$
 \sum_{p=2,5}\log_{10}|\mathcal L U|_p
 \le -d+2\alpha q +3(\ell_2+\ell_5).
 \tag{21}
$$
For the estimates involving logarithms we suppose $\mathcal L U$
nonzero.

Outside $S$, the product $bv U$ is integral. Indeed $bv$ clears
all three coordinates $X_j/G$ and therefore also $R$ by the sphere.
Since $\partial(bv)=bv$, we have
$$
 bv\,\mathcal L U=(\partial-1)(\partial-2)(\partial-3)(bv U).
$$
Consequently at primes $p\nmid D$ outside $S$,
$$
 |\mathcal L U|_p\le10^{7\ell_p}|IJ|_p^{-1}. \tag{22}
$$
Here we used $Bj=D^2 IJ$.

Now take $p\mid D$. Both $b,v$ vanish in reduction, so $P+v$
is a unit and (7) shows that $R$ is integral at $p$.
Also $x$ is a unit by reducedness. Put
$$
 S_1=\frac{bX_3}{GE x},\qquad
 F_1=\frac{R^2-y^2}{E^2 x^2}.
$$
The sphere gives the identity
$$
                  1+S_1^2=b^2 F_1. \tag{23}
$$
In particular $F_1$ is integral at $p$ and $S_1$ is a unit.
For $1\le j_0\le3$ we obtain
$$
 |\partial^{j_0} S_1|_p
   \le |b|_p^2\,10^{(2^{j_0}-1)\ell_p}.
 \tag{24}
$$
To see this, differentiate (23) $j_0$ times, keeping $b$ fixed.
The term $2S_1\partial^{j_0}S_1$ has a unit coefficient.
For $b^2\partial^{j_0}F_1$ apply (12). In each product of two
lower positive derivatives use induction and
$(2^a-1)+(2^{j_0-a}-1)\le2^{j_0}-1$ for $0<a<j_0$.

In $\mathcal L(x S_1)$ the terms with no derivative of $S_1$
sum to zero by (19). Every other term is bounded at $p$ by
$`|b|_p^2\,10^{7\ell_p}`$ by (12) and (24), using the same
inequality for sums of exponents. Since $U=R-E x S_1/b$,
this proves
$$
 |\mathcal L U|_p\le10^{7\ell_p}\qquad(p\mid D).
 \tag{25}
$$
This step uses the full common divisor, including its repeated
prime factors.

From (20)–(22), (25), (10) and the product formula we would have
$$
 d-2\alpha q-\log_{10}J-(\nu-g)
   \le \log_{10}I+7\chi+o(g)
   \le 8\chi+o(g).
$$
This contradicts (5)–(6). Thus $\mathcal L U=0$.

<a id="odd"></a>

## 6. An odd-degree square

Let $K_0=\ker\partial$ in $K$. Since $\partial v=v\ne0$, the
element $v$ is transcendental over $K_0$. Every $a$ killed by
$\mathcal L$ is a polynomial in $v$ of degree at most two over
$K_0$. Indeed the three Lagrange projection polynomials for
$0,1,2$ applied to $\partial$ split $a$ into terms $a_j$ with
$\partial a_j=j a_j$, so $a_j/v^j\in K_0$.

Thus $x,y,U$ are polynomials in $v$. From (7) one has
$$
 PR+v U=(Lx+y)/G,\qquad
 U(2R-U)=(Ex/b)^2+y^2 .
$$
Eliminating $R$ yields
$$
 \left((P+2v)U-\frac{Lx+y}{G}\right)^2
 =\left(\frac{Lx+y}{G}\right)^2-
 P(P+2v)\left((Ex/b)^2+y^2\right).
$$
If $l$ is the maximum of the degrees of $x,y$, the last
sum of squares has degree $2l$ since $K_0$ is ordered.
Hence the right side has degree $2l+1$, impossible for a square.
This excludes the proposed infinite sequence under (V).
