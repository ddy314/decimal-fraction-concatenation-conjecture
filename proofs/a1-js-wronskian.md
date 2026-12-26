# A1. A Wronskian on the first radius shell

<a id="result"></a>

## 1. The bound

Assume [the truncated height inequality (V)](window-torus.md#scope).
On the first radius shell with $b_2=10^\nu$ we have
$$
            \boxed{k\le
              \frac{17-9\log_{10}2}{3/2+3\log_{10}2}\,g+o(g).}
            \tag{1}
$$
In particular **there are only finitely many lifts with**
$k\ge 5.947g$. The bound is ineffective.

The proof uses the [two signed differentials](a1-js-angles.md#directions)
to count only one sign of the primes of $J$. A Wronskian
uses just that part of $J$ in its outside cost. The essential geometric
step will be that this Wronskian is nonzero.

Suppose $k\ge5.9g$ along an infinite sequence on the shell
$k\ge 2g+2$, $N=\max(r+g+1,s)=4g+1$.
Use the [high-depth notation](a1-js-high.md#result) throughout,
with logarithms in base ten. In particular
$$
 \begin{gathered}
       n=n_3,\quad m=m_3=n+g,\quad
       h=2k+r,\quad \nu=k-g+s-1,\quad
       H=10^h,\quad E=10^\nu,\quad Z=10^k,\quad G=10^g,\\
       b=b_1=H-w,\quad P=10b+1,\quad
       i=v_2(b),\quad f=v_5(b),\quad
       \alpha=\log 2,\quad \beta=\log 5,\quad
       \chi=r-\alpha i-\beta f,\\
       d_p=v_p(b_3)-\nu,\quad a_p=m-d_p,\quad X=2^{a_2}5^{a_5},
       \qquad v=b_3/10^{m+\nu}=j/X,\\
       B=b/(2^i5^f),\qquad D=\gcd(B,j),\qquad J=j/D\mid P .
 \end{gathered} \tag{2}
$$
We have $0<w\le 10^r/2$ and $r\le3g$. Since
$h>3g/\alpha$, we have $i=v_2(w)$, $f=v_5(w)$,
$\chi\ge0$. The [short-tail reduction](a1-shell-low.md#result)
and [first radius exclusion](a1-js-torus.md#result) give
$n>2g$ outside a finite set. By the
[depth reductions](a1-js-high.md#depth) and the
[sphere image theorem](a1-js-surface.md#result),
we may take $d_2,d_5>g$, $a_2\ge2$, $a_5\ge1$ and
$\max(i,f)\ge\nu$. Since $\nu\ge4.9g>3g/\beta$, we have
$i\ge\nu$ and $f<\nu$. Thus $b,v$ are independent over
the decimal torus field $K$ by the
[dependent case](a1-js-high.md#circle), and
$\log D\ge 2k-o(k)$ by the [common-prime estimate](a1-js-high.md#independent).
Put
$$
        M=\alpha d_2+\beta d_5,\qquad T_0=\alpha(i-\nu).
$$
The [two depth identities](a1-js-high.md#depth) give
$$
       m=3M-2T_0+O(1),\qquad
       \log D+\log J=2M-2T_0-\nu+O(1). \tag{3}
$$

The numerators are denoted by $x,y,z$. The
[sphere and word equations](a1-js-surface.md#result) are
$$
 \begin{gathered}
   L=10EGZ=10^{2k+s},\qquad
   a=Ex/b,\quad Y=z/10^m,\quad W=Y/v,\quad U=R-W,\\
   R^2=Q+W^2,\qquad Q=a^2+y^2,\qquad
   PR+vU=C=(Lx+y)/G,\quad (P+v)R=C+Y,\\
   y=\lambda x+c,\quad \lambda=EZ/H,\qquad
   c=10^s(w/10^r-C_*)<0 .
 \end{gathered} \tag{4}
$$
On the affine model with torus coordinates and their inverses,
$x,y,z,b,v,bP/v,v(1+v)/b$, the field is finite over $K(b,v)$
by [projective algebraicity](a1-js-high.md#affine). Moreover
$y$ is transcendental over $K(b)$ by [the unit test](a1-js-shells.md#unit).

<a id="nonzero"></a>

## 2. Excluding a straight line at fixed first denominator

Take the derivation $\partial$ over $K(b)$ with $\partial v=v$.
We claim
$$
      \mathcal W=(\partial y)(\partial^2 U)-
                    (\partial U)(\partial^2 y)\ne0 . \tag{5}
$$
Suppose it vanishes. The constant field of the derivation
is the relative algebraic closure of $K(b)$, by separability
and transcendence degree one over $K(b)$. Since
$\partial y\ne0$, differentiating $\partial U/\partial y$
gives
$$
                   U=A y+B_1,\qquad \partial A=\partial B_1=0.
                   \tag{6}
$$
Here $B_1$ denotes an intercept, distinct from $B$ in (2).

First work over the relative algebraic closure $K'$ of $K$
in the full field, with its ordering from the sequence. Take
the normalization of the affine $b$-line in the constant
field of $\partial$, a finite extension of $K'(b)$.
The generic fibre over this curve has rational coordinate $y$. Indeed (4) recovers all functions from $b,y,U$
by
$$
 \begin{gathered}
      a=\gamma(y-c),\qquad \gamma=H/(Zb),\qquad
      C=C_1 y-10Hc,\quad C_1=10H+G^{-1},\\
      R=(U^2+Q)/(2U),\qquad
      v=\frac{N_0(y)}{2U^2},\quad
      N_0(y)=2CU-P(U^2+Q).
 \end{gathered} \tag{7}
$$

The quadratic $N_0$ has negative leading coefficient in
the given ordering. In fact
$$
 \frac{C_1}{P}<\frac{H}{b},\qquad
       \frac{H^2}{b^2}<1+\frac{H^2}{Z^2b^2}=1+\gamma^2
$$
since $b\ge H(1-1/(2Z^2))$. Therefore
$2C_1 A-P(A^2+1+\gamma^2)<0$.
At the sequence $N_0(y)>0$, so the two roots are real
and distinct. Neither is a zero of $U$, since $Q$ is
positive for every real $y$ by $c\ne0$.

The open generic fibre thus misses $y=\infty$ and both
roots, since $v=0$ is forbidden there by regularity of
$bP/v$. Its logarithmic Kodaira dimension is positive.
On a resolution the morphism to the normalized base exists
by normality, as its affine coordinates are integral over
$K'[b]$. The geometric generic surface over the torus has
logarithmic Kodaira dimension at most zero by
[affine subadditivity](a1-js-surface.md#image).
Consequently [Fujino, Theorem 6.3](https://arxiv.org/pdf/2402.04595)
on subadditivity for curve fibres implies that the normalized affine base is a line over
the algebraic closure. Its unique point at infinity is
rational over $K'$, so there is a parameter $t$ over
$K'$ with $b$ polynomial and $A,B_1$ rational in $t$.

### The two places over infinity

Consider the degree two cover of the $t$-line carrying
a root $y_*$ of $N_0$, with smooth projective completion.
Over $t=\infty$ there is **no $K'$-rational point**.
Indeed the equation at a root is
$$
          (U-C/P)^2+y_*^2+a^2=(C/P)^2 ,\qquad U=A y_*+B_1 .
          \tag{8}
$$
Since $b$ has a pole, $C/P$ is the sum of a function
tending to $L$ and a term $C_1 y_*/P$. At a rational
point over infinity a pole of $y_*$ is impossible on
dividing (8) by $y_*^2$ and using the ordered residue
field. For finite $y_*$, also $U$ is finite. At the
point one has $a=L/Z$, $C/P=L$. This expresses
$(L/Z)^2(Z^2-1)$ as a sum of two squares, impossible by
[the modulo four test](a1-js-surface.md#forms).

Thus over algebraically closed constants there are two
distinct points above infinity. We now construct logarithmic
canonical sections on the geometric surface. A differential
$\omega$ on a root curve gives the form
$$
               d\log(y-y_*)\wedge\omega , \tag{9}
$$
or its trace in the connected quadratic case. We may use
differentials with at most simple poles over $t=\infty$
and at poles of $y_*$. These give independent forms as
$\omega$ varies in a basis by the
[trace and missing-point argument](a1-js-angles.md#forms).
Indeed no open divisor lies over $t=\infty$, and at a
pole of $y_*$ replace the first factor by
$d\log(1-y/y_*)$. The two roots give distinct partial
fractions in $y$.

If the cover splits over the geometric line, the two
roots are conjugate over a constant quadratic extension
of $K'$ by the absence of a rational point at infinity.
This extension admits the given ordering since the two
roots are real at the sequence. Thus neither $y_*$
can have a pole over infinity, by (8). The roots cannot
both be constant. Otherwise the larger exceeds
$y>L(1-1/(2Z^2))$ by the sign of $N_0$ at the sequence,
whereas (8) at infinity bounds its square by
$L^2(1-Z^{-2})$. Hence by conjugation both roots have
finite poles and (9) gives two independent sections,
contradicting the logarithmic dimension bound.

In the connected case, unless the root curve has genus
zero and $y_*$ has no pole over any finite $t$, the
differentials allowed in (9) already have dimension at
least two by Riemann–Roch. It remains to consider this
genus zero case. There is one section from the two points
over infinity.

<a id="fibre"></a>

## 3. The fibre at a zero of $b$

We continue in the last case of Section 2.
First $A\ne0$. If $A=0$, take a finite point $t_0$
with $b^2=-H^2/Z^2$. The leading coefficient
$-P(1+\gamma^2)$ of $N_0$ vanishes. Since the roots
have no pole above $t_0$, both other coefficients must
vanish as well. The linear coefficient then shows that
$B_1$ is regular since $C_1\ne0$. The identity $N_0=0$
as a polynomial at this point would make
$C^2-P^2Q=(C-PB_1)^2$. This cannot hold. Indeed $c$ and
$P$ are nonzero there and $a,y$ are independent as linear
forms in the homogeneous coordinates $[y:1]$. In these
coordinates $C=10bZa+y/G$. The determinant in $a,y$ of
$C^2-P^2Q$ is
$$
        -P^2\big((10bZ)^2+G^{-2}-P^2\big)\ne0 .
$$
For the last inequality the term linear in $b$ in $P^2$
has nonzero imaginary part.

Put $y_0=-B_1/A$. On the generic open fibre $y=y_0$
is missing since $U=0$ there would give a pole of $v$
by (7). If $y_0$ has a pole at any finite $t$, then
$d\log(y-y_0)$ in place of the first factor of (9) gives
a second independent section by taking a differential
with simple poles there and at $t=\infty$. Thus we may
suppose that $y_0$ is polynomial in $t$.

### Specialization at the first denominator

Take any $t_0$ with $b(t_0)=0$. For the rest of Section 3
remove $b=x=0$ and $v=z=0$ on a resolution over the affine
open. We justify the dimension bound for the forms on
this smaller open below.

On every remaining divisor over $t_0$ we have $x$ a unit
and $y\ne c(t_0)$ in the residue field. Also
$$
                   U/a=\kappa\quad\text{in the residue field},
          \qquad \kappa\in\{1,-1,\sqrt{-1},-\sqrt{-1}\}.
          \tag{10}
$$
Indeed either $v=0$ or $v=-1$ there by regularity of
$v(1+v)/b$. In the first case $R$ is regular and $W/a$
has square $-1$ in the residue field. In the second
$W$ is regular and $R/a$ has square 1.

Suppose first that on every such divisor $y$ is constant
in the residue field. Take the form
$$
                 d\log(y-y_0)\wedge d\log(t-t_0) . \tag{11}
$$
This is regular over $t_0$. If $y-y_0$ vanishes along the
divisor, then $bA$ has a pole by (10) and
$$
         bA(y-y_0)=bU
$$
is a unit with constant value $\kappa E x$ in the residue
field. We can use $d\log(bU)$ in the first factor since
$bA$ is a function of $t$. The constant nonzero residue
kills the pole from the second factor. If $y-y_0$ does
not vanish, the same conclusion is immediate. Regularity
elsewhere is the same missing-point calculation as for (9).

It remains to consider a divisor where $y$ is nonconstant
in the residue field. Write $u=t-t_0$, $`d=\operatorname{ord}_{t_0}b>0`$
and $c_0=c(t_0)$. By (10) the rational function $bA$
must have finite nonzero value at $t_0$. Comparing
coefficients of the variable $y$ gives
$$
             y_0(t_0)=c_0,\qquad (bA)(t_0)=\kappa H/Z.
             \tag{12}
$$
We claim that at least one root $y_*$ specializes to $c_0$.
In the following order calculation we can treat $y$ as an
indeterminate. In fact a polynomial in $y$ over the base
has on this divisor order equal to the least order of its
coefficients times the order of $u$, since the residue
of $y$ is transcendental over the algebraically closed
constant field.

If $\kappa^2=1$, $v=-1$ on this divisor.
The identity $N_0(y)=2A^2(y-y_0)^2v$ then shows that
the specialization of $u^{2d}N_0$ is a nonzero multiple
of $(y-c_0)^2$. This proves the claim.

If $\kappa^2=-1$, then $v=0$ on this divisor and $v/b$
is a unit by regularity of $bP/v$ and $v(1+v)/b$.
Put $a_0=\gamma(y_0-c)$. Expanding (7) in powers of
$1/(y-y_0)$ gives
$$
 v=\frac{C_1}{A}-\frac P2(1+\gamma^2/A^2)
    +\frac{C(y_0)/A-P(\gamma a_0+y_0)/A^2}{y-y_0}
    -\frac{P(a_0^2+y_0^2)}{2A^2(y-y_0)^2}.
$$
All three coefficients have order at least $d$ in $u$,
and at least one has order exactly $d$. In the middle
coefficient, $C(y_0)/A$ has order at least $d$.
As $\gamma/A^2$ has order $d$, we obtain that $a_0$ is
regular. The final coefficient therefore has order at
least $2d$. This proves that $u^d N_0$ has nonzero
specialization divisible by $y-c_0$. The leading coefficient
of this scaled polynomial must specialize to a nonzero
value, since both roots are finite. The claim follows.

Choose a point on the root curve with $y_*=c_0$ over $t_0$.
Let $\omega$ have simple poles there and at one point
over infinity, with no other poles. Use the trace of
$$
             d\log\left(\frac{y-y_*}{y-y_0}\right)
                            \wedge\omega . \tag{13}
$$
Indeed on **every** remaining open divisor over the chosen
point the ratio has value 1 by (12) and $y\ne c_0$.
This proves regularity as before. The coefficient of
$1/(y-y_0)$ is nonzero after tracing. The trace of $\omega$
has nonzero residue at $t_0$ since only one point over it
is used, including when that point is ramified.

### The two sections after removal

For precision, we use the
[total-model argument for coprimality](dd-gap-independence.md#descent).
The form from (9) and the extra form from (11) or (13) are
sums of wedges of logarithmic differentials upstairs,
since the root curve has genus zero and each differential
used has just two simple poles. After taking traces they
are defined over a finite extension of the torus field.
Wedge each with the torus log volume. The logarithmic
bound on the completion follows by pullback and descent
under the ramification formula $m\mapsto em+e-1$ for the
order of a top form. On horizontal divisors of the smaller
open we have proved regularity. At vertical divisors the
torus wedge kills the possible residues, also after descent,
as in the linked calculation. Taking the tensor product
of the conjugates over $K'$ for each form gives two
sections of the same power of the log canonical bundle.
Their independence persists since over the generic $y$-line
only the second has a pole in its coefficient at $y=y_0$,
and $y_0$ is defined over $K'(t)$.

At all good primes outside $S=\{\infty,2,5\}$ the sequence
avoids the removed loci by reducedness of $x/b,z/b_3$.
Thus the [logarithmic dimension bound](window-torus.md#dimension)
on the total model still applies, with the same $o(k)$
cost. This contradicts the two sections and proves (5).

<a id="cost"></a>

## 4. The Wronskian at the finite places

For each prime $p\mid J$ write $p$ in the plus or minus
part of $J$ according to the residue $R/W\equiv\pm1$.
Indeed $Y,b$ are units at $p$, and $v=0$ in reduction,
so $(R/W)^2=1+v^2 Q/Y^2$. Define $J_+,J_-$ by taking
the whole prime power in the corresponding part, with
$J=J_+J_-$.

We use a version of the
[derivative estimate](a1-js-deep.md#derivative).
On a resolution over the affine locus use the regular
top differential
$$
        \eta=\eta_0\wedge db\wedge d\log v ,
$$
where $\eta_0$ is the torus log volume. In fact $db$
kills the residue at $v=0$ since $bP/v$ is regular.
For the finite list of functions used here there are
common nonnegative local losses $\ell_u$ in decimal
logarithms with
$$
 \begin{gathered}
     \sum_u\ell_u\le\chi+o(k),\\
     |\partial^j F|_u\le 10^{j\ell_u}|F|_u
     \qquad (u\in S,\ j=1,2) .
 \end{gathered} \tag{14}
$$
This is [the same local comparison](a1-js-deep.md#derivative)
using $db=-dw$ at infinity, $`db=b\,d\log b`$ at 2 and 5
and including the first derivatives in the list. We detail
the sharper estimate outside $S$ since the order of the
loss matters.

### A cubic loss outside $S$

On a smooth chart with local canonical frame $\tau$ write
$`\eta=\theta\,\tau`$. There is a regular derivation
$D_0=\theta\partial$ on the open chart. It is given by
$$
          (D_0 F)\tau=\eta_0\wedge db\wedge dF .
$$
In particular $D_0b=0$, $D_0v=\theta v$. We have
$$
    \theta^3\mathcal W=
       (D_0 y)(D_0^2 U)-(D_0 U)(D_0^2 y). \tag{15}
$$
The terms from differentiating $\theta$ cancel.
In (14) the outside losses may be used to pay for a
factor $\theta^{-1}$ each time. Explicitly, with the
absolute base differentials appended as in the derivative
estimate, the divisor $\operatorname{div}(\eta)+D'$
there has local height outside $S$ at least the truncated
count plus the local height of the zero divisor of the
regular form $\eta$ over the affine open, up to errors
of total size $o(k)$. This is precisely the comparison
before inserting a differentiated function, since the
local height of $D'$ already pays the truncated count.
One may make all these comparisons in a finite set of
charts on the resolved model and enlarge $D'$ to include
the relevant zeros and poles. Thus a pole bounded there
by three times the zero divisor costs at most
$3\ell_p$ up to those errors.

On the open model with the same common loci removed
as in Section 3, the right side of (15) is regular
except possibly over $v=0$ with $b$ a unit and
$R/W=-1$ in the residue field. There multiplication by
$v$ suffices.

* Where $b,v$ are units all coordinates are regular
  by (4) and normality. Where $b$ is a unit and $v=0$,
  $Y$ is a unit and $vR$ is regular. On the plus sign
  $U=vQ/(vR+Y)$ is regular. In all cases $vU$ is
  regular and $D_0v=\theta v$, so $vD_0^j U$ is regular.
* Where $b=0$ and $v=0$, use $S_1=W/a$, a unit since
  $b/v$ and $v/b$ are units and $x,Y$ do not vanish.
  Then $R$ is regular and
  $$
          1+S_1^2=b^2(R^2-y^2)/(Ex)^2 .
  $$
  Since $D_0 b=0$, the first two derivatives of $S_1$
  under $D_0$ are multiples of $b^2$. In (15) use
  $U=R-ExS_1/b$. The terms with no derivative on $S_1$
  in the second summand of $U$ cancel because
  $D_0^j y=\lambda D_0^j x$ for $j=1,2$.
* Where $b=0$ and $v$ is a unit, $W$ is regular.
  Use $S_1=R/a$ and $S_1^2-1=b^2(y^2+W^2)/(Ex)^2$.
  The same cancellation proves regularity.

To count multiplicities even at the primes of the models,
consider the tensor $\mathcal W\eta^{\otimes3}$.
By the preceding verification it is regular wherever
one of the following regular functions is a unit,
$$
          bv,\quad xv,\quad xY(P+v)P(1+v),\quad b^2(vR+Y).
$$
For the last function use $U=vQ/(vR+Y)$ and the regularity
of $bvR$ by the sphere. For the third, $b/v$ and $v/b$
are regular inverses there. The tensor multiplied by $v$
is regular wherever $b$ is a unit. Therefore multiplication
by a sufficiently high fixed power of the corresponding
function in each assertion gives regularity over the
whole open model, before removing common loci.

At each prime outside $S$ not dividing $J_-$ at least
one of the four functions evaluates to a unit. Indeed if
$b$ is not a unit use reducedness of $x/b$ and, when
$v$ also vanishes, of $z/b_3$. If $b$ is a unit and
$v$ vanishes with plus sign, use the last function.
At primes of $J_-$ use $v$ and the unit $b$. Thus the
regularity comparisons giving the cubic loss apply
with unit multipliers or with one factor of $v$.
As in the [top differential test](window-torus.md#volume)
the errors from the base and the affine infinities have
total size $o(k)$ for this finite list. This gives
$$
       \sum_{p\notin S}\log|\mathcal W|_p
             \le 3\sum_{p\notin S}\ell_p+\log J_-+o(k).
             \tag{16}
$$

At $p=2,5$ one has $v_p(U)=a_p-d_p$ from
$(P+v)U=C-PW$ since $d_p>g$. Since $y$ is a unit,
(14) yields
$$
      \sum_{p=2,5}\log|\mathcal W|_p
         \le -(M-2T_0)+3(\ell_2+\ell_5)+O(1). \tag{17}
$$

<a id="real"></a>

## 5. A quadratic in $y$ at infinity

Write $F=O_2(M_0)$ if the absolute values of $F,\partial F$,
$\partial^2 F$ are bounded by a fixed multiple of
$`10^{j\ell_\infty} M_0`$ at orders $j=0,1,2$, respectively.
This notation uses (14) for the finite list of functions
in the proof. Put $\xi=v/P$. By the
[boundary estimates](a1-contact-windows.md#shells),
$$
       y-L=O_2(10^s),\quad R,U,C/P=O_2(L),\quad
       W\asymp 10^{\nu-g},\quad \xi=O_2(10^{-h-\nu}).
$$
Indeed $W=10E\psi/G$, and $\psi$ is bounded away from
zero since $\mathcal K\ge1$ and
$0<\mathcal K-5\psi^2<1047/100000$.
From (7) we have
$$
 \begin{aligned}
       R&=C/P-\xi U,\\
       W^2&=F_0(y)+O_2(10^{-h-\nu}L^2),\qquad
       F_0(y)=(C/P)^2-Q .
 \end{aligned} \tag{18}
$$
Here $F_0$ is quadratic with $\partial$-constant coefficients.
Its first and second ordinary derivatives at the sequence
satisfy
$$
         |F_0'(y)|\ll10^s,\qquad |F_0''|\ll10^{-2k}.
$$
Indeed $C_1/P=1+O(Z^{-2})$, $|c|\ll 10^s$,
$\gamma=O(Z^{-1})$ and $C/P=y+O(10^s)$.
Differentiating (18) once gives
$$
  |\partial W|\ll 10^{\ell_\infty+A_0},
       \qquad A_0=\max(2s-\nu+g,3g-r).
$$
We used $10^{-h-\nu}L^2/W\asymp10^{3g-r}$.

Write $\mathcal D(F)=(\partial y)(\partial^2F)-(\partial F)(\partial^2 y)$.
By (18)
$$
       2W\mathcal D(W)+2(\partial y)(\partial W)^2
          = F_0''(\partial y)^3+
               O(10^{3\ell_\infty+s-h-\nu}L^2).
$$
The linear part disappears. Consequently
$$
       |\mathcal D(W)|\ll 10^{3\ell_\infty+s+3g-r}.
$$
Here $2s-2k-\nu+g<0$ and
$2A_0-\nu+g\le 3g-r$ for large $g$, since
$2s-\nu+g\le0.1g+2$, $3g-r\le3g$ and
$\nu-g\ge3.9g$. The affine term $C/P$ in $R$ also
disappears under $\mathcal D$, and
$10^{-h-\nu}L\ll10^{3g-r}$. Thus
$$
           \log|\mathcal W|_\infty
              \le 3\ell_\infty+s+3g-r+O(1). \tag{19}
$$

<a id="finish"></a>

## 6. Combining the two signs and the Wronskian

We need the one-sided form of the
[signed area estimate](a1-js-angles.md#bounds),
$$
             \log J_-\le 2r+g+s+o(k). \tag{20}
$$
We check the changes for $k\ge5.9g$ and arbitrary $s$
on the shell. The proof of nonvanishing of
$\Omega_+$ by the [two angle maps](a1-js-angles.md#directions)
uses the stronger slope condition only when comparing
$P$ and $1+10B_0$ at 2. In that comparison it suffices
that
$$
          v_2(B_0)=k+r+i-\nu\ge k+r,\qquad i\ge\nu .
$$
In fact the difference of the two arguments still has
depth at least $1+\min(k+r,i)$, more than enough for
the coefficient bound $-a_2-1$ there.

At infinity [the radius identity (JS11)](a1.md#a1-04) gives
$$
     \mathcal K-5\psi^2
       =O(10^{4g-r-\nu}+10^{4g-2k})=O(10^{2g-k}).
$$
Here $r+\nu\ge k+2g$ since $r=3g$ or $s=4g+1$.
Therefore $d(W/y)$ gains $2k-O(1)$ modulo the torus
as in [the local calculation](a1-js-angles.md#bounds).
The gain from $\Omega_+$ at infinity is at least
$5k-2\nu-2g-O(1)$ and the two finite gains still total
at least $\nu-\alpha i-\beta f-O(1)$.

At primes of $J_-$ away from $P/J$, the pole of
$\Omega_+$ cancels. The outside cost is at most
$\log B+\log(P/J)+\log J_++o(k)$, since only simple
poles occur. The differential inequality thus gives
$$
        5k-\nu-2g\le 2h-\log J_-+o(k),
$$
which is (20).

Apply the product formula to the nonzero $\mathcal W$
using (14), (16), (17), (19). We get
$$
             M-2T_0\le s+3g-r+3\chi+\log J_-+o(k).
$$
Now (3), $\log D\ge2k-o(k)$ and (20) give
$$
 \begin{aligned}
        k+\nu/2
           &\le s+3g-r+3\chi+T_0+
                     \log J_--\tfrac12\log J+o(k)\\
           &\le \tfrac32s+\tfrac72g+3\chi+T_0+o(k)\\
           &\le \tfrac32 s+\tfrac{25}2g-3\alpha\nu+o(k),
 \end{aligned}
$$
where $\chi+T_0\le3g-\alpha\nu$.
Substituting $\nu=k-g+s-1$ yields
$$
    (3/2+3\alpha)k\le (13+3\alpha)g+(1-3\alpha)s+o(k)
           \le (17-9\alpha)g+o(g)
$$
since $3\alpha<1$, $s\le4g+1$ and $k\ll g$.
This proves (1).
