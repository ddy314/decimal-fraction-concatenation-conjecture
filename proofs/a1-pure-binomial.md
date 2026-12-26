# A1. Excluding the first displacement by a binomial cofactor

<a id="result"></a>

## 1. The first displacement is impossible

Use the [one-step pure family](a1-pure-next.md#result) with
$\delta=g+1$ and the polynomial identities obtained there.
In the notation of that proof suppose
$$
 R=L-\ell(e+1)=1,\qquad Z_0=k-\kappa(e+1) .
$$
We prove that **no such identities are possible**. The proof
after obtaining the identities is unconditional.
Applying them to arbitrary sequences uses
[(V)](window-torus.md#scope), and on fixed prescribed polynomial
rays one may instead use [the homogeneous reduction](a1-pure-rays.md#result).

By [the crossing argument](#negative), $Z_0>0$.
We first show that there must be integers $h\ge1$ and odd
$n\ge3$ such that
$$
 \boxed{\begin{gathered}
     Z_0=(1-2^{-h})/2,\qquad
     \ell=2-1/n,\qquad n\mid e+1,\\
     j=j_0\frac{1+10^{e+1}}{1+10^{(e+1)/n}} .
 \end{gathered}} \tag{1}
$$
Here $j_0$ is the positive rational constant term in the
polynomial identity, allowed to vary in the small field.
In addition
$$
 \boxed{\begin{gathered}
     N=2^{h+1}(n\kappa-n+1)\ \text{is an odd integer},\\
     1+X^{2n-1}+X^{2n}\mid X^{|N|}-1\quad\text{over }\mathbb F_2,\\
     |N|\ge 2n(2n-1)+1 .
 \end{gathered}} \tag{2}
$$
[Section 6](#finish) gives the contradiction. For $h\ge2$
we separate the two sides of the Laurent expansion, and
for $h=1$ we use (2) and the size of the second numerator.

These constraints use the first term inside a gap of one,
which was omitted only when it had valuation at least one
in the [first displacement test](a1-pure-next.md#boundary).

<a id="recursion"></a>

## 2. A single additional square

We work in the setting of
[the full gap test](window-dyadic-norm.md#residue).
Let $v(s)=a/(2m)$ in lowest terms, $T=2^{-a}s^{2m}$,
$\pi=2^v s^u$ with $au+2mv=1$, and $C=t^u$, where $t$
is the reduction of $T$. In this section $v$ in $2^v$
denotes an integer. Suppose a Gaussian norm of weight zero
has image
$$
                  P+\pi^{2b}W^2,\qquad 0<b<m,\quad
                  P,W\in K=\mathbb F_2(t)
$$
in the ring $K[\pi]/(\pi^{2m})$ used in that proof.
Assume $P$ has a simple root $\theta$ different from zero
and infinity, with $W$ regular and nonzero there. We prove
$$
 \boxed{\begin{gathered}
      b=m-m/2^h\quad\text{for some }1\le h\le v_2(m),\\
      W(\theta)^2=C(\theta)^{1/2^h}\,(\partial P)(\theta),
      \qquad \partial=(dC/dt)^{-1}d/dt .
 \end{gathered}} \tag{3}
$$
The second equality holds at every such root, with the same $h$.

By equation (6) of the full gap test, write
$$
   P+\pi^{2b} W^2=X^2+C Y^2+\pi^m XY .
$$
Put $S=XY$, $B^2=\partial P$, $A^2=P+C\partial P$.
These are squares because the constant terms of $X,Y$
are $A,B$, respectively. The functions $A,B$ are regular
and nonzero at $\theta$, since $B^2=\partial P$ and
$A^2=C B^2$ there. Differentiating with $\pi$ fixed gives
$Y^2=B^2+\pi^m\partial S$. Thus modulo $\pi^{2m}$
$$
  S^2=A^2 B^2+\pi^{2b}W^2B^2+
      \pi^m\big(B^2 S+P\partial S+\pi^{2b}W^2\partial S\big).
      \tag{4}
$$
Here the derivative of a square is zero, also when that
square has nonconstant coefficients in $K$.

### Comparing indices

Write $U_d=[\pi^{m-d}]S$ for $1\le d\le m$, and set $U_d=0$
for $d>m$. Put $\mathcal L(z)=B^2z+P\partial z$. Comparing
the coefficient of $\pi^{2m-d}$ for $1\le d\le2m$ gives
$$
 \begin{cases}
 U_{d/2}^2 & d\text{ even},\\
 0 & d\text{ odd}
 \end{cases}
 =
 [d=2m]A^2B^2+[d=2(m-b)]W^2B^2+
          \mathcal L(U_d)+W^2\partial U_{d+2b} . \tag{5}
$$
For even $d$ this determines the coefficients in descending
order of their indices. In particular all $U_d$ are regular
at $\theta$. In the propagation of coefficients a term
from $U_j$ can contribute to the equation of index $j$
or of index $j-2b$. For an even index the resulting
contribution is then passed to the index divided by two
on taking the square root. The only starting indices
of coefficients are $m$ and $m-b$. Contributions add
in characteristic two, since taking a square root is
additive on squares.

We give the argument ruling out a single contribution
at the first odd index reached. Starting at $m$ or $m-b$,
each path to an equation of odd index after $i$ halvings
has index of the form
$$
          (j-2b l)/2^i,\qquad
          j\in\{m,m-b\},\quad l\ge0\text{ an integer}.
$$
Here $l=0$ means that the path used only $\mathcal L$,
with no subtraction of $2b$. These paths can be followed
separately in $K$, since both $\mathcal L(z)$ and
$\partial z$ are squares in $K$. Indeed write
$z=z_1^2+C z_2^2$, possible since $u$ is odd. Then
$\mathcal L(z)=(Bz_1+Az_2)^2$ and $\partial z=z_2^2$.

Write $s_0=v_2(m)$ and $j_0'=v_2(b)$.

* If $j_0'\ge s_0$, an odd index requires at least $s_0$
  halvings. The largest possible odd index $m/2^{s_0}$
  is reached only from $m$, without subtraction.
* If $j_0'<s_0$ and $b<m/2$, an odd index from $m$ requires
  at least $j_0'+1$ halvings. From $m-b$ it requires at least
  $j_0'$ halvings. The largest possible odd index
  $(m-b)/2^{j_0'}$ is strictly larger than $m/2^{j_0'+1}$,
  and is reached only from $m-b$ without subtraction.

Either alternative contradicts the odd equation in (5).
Indeed the single contribution starts from $AB$ or $WB$,
nonzero at $\theta$. At this point $\mathcal L(z)$ evaluates
to $B^2 z$ for every regular $z$. Every step along that
path therefore preserves nonvanishing.

We must have $b\ge m/2$ and $j_0'<s_0$. Then no subtraction
of $2b$ is possible at a positive index. The two odd indices
$m/2^{s_0}$ and $(m-b)/2^{j_0'}$ must coincide by the same
argument. This gives $m-b=m/2^h$ with $h=s_0-j_0'\ge1$.

### Comparing the values

At $\theta$ the passage to the next coefficient by halving
is $z\mapsto B\sqrt z$. Starting at $AB$ and taking $h$
steps gives $B^2 C^{1/2^{h+1}}$ there, since $`A=\sqrt C\,B`$
at this point. The other contribution at index $m-b$ is
$WB$. They must cancel at $\theta$, since all subsequent
steps preserve nonvanishing and the final odd equation has
zero on the left. Squaring gives (3).

<a id="cofactor"></a>

## 3. The reciprocal cofactor

Return to the [first displacement](a1-pure-next.md#boundary).
Write $q=\gcd(a,d)$, $A=a/q$, $D=d/q$, $T=10^A s^D$,
$Q=1+T^q$, $l_0=\ell q$. Both $q$ and $l_0$ are odd,
and $D$ is even since $l=2f=l_0D$, where $f$ is the
degree of $G$. Write $J,H$ here for the normalized divisor
and cofactor in $T$ over the integers. Thus
$$
     Q=J H,\qquad \deg J=l_0-q,\qquad \deg H=2q-l_0>0 .
$$
Use the weight $-A/D$ on $s$. Assume $Z_0>0$ for now.
By the first displacement
test we have $0<Z_0<1/2$. Apply Section 2 with
$2m=D$, numerator $-A$ of the weight and $b=D Z_0$.
In (3) of the first displacement test, $1/G^2$ has
valuation one. The remaining terms reduce modulo valuation
one to
$$
       P(t)+\pi^{2b}W^2,\qquad
       P=Q^2+t^{-l_0}QJ,\qquad W=t^{q(1+\kappa)-u Z_0}.
$$
Here all the polynomial symbols in the reduced expression
are read in $t$. As before the odd unit $5^A$ makes no
difference. The exponent of $W$ is integral since
$MZ/\pi^b$ is a monomial of valuation zero, and the displayed
exponent follows from its degree in $s$.
The cofactor $H$ is squarefree and coprime to $J$ modulo
2 since $q$ is odd. All its roots are simple roots of $P$.

Thus (3) gives $Z_0=(1-2^{-h})/2$. Since $C=t^u$ and
$C\partial P=t P'(t)$, it gives at every nonzero simple
root $\theta$ of $P$
$$
        \big(\theta P'(\theta)\big)^{2^h}
                        =\theta^{2^{h+1}q(1+\kappa)} . \tag{6}
$$
The exponent on the right is an odd integer, by the
formula for $W$ and oddness of $u$.

### Roots of the cofactor

At a root $\theta$ of $H$ we have $\theta^q=1$ and
$\theta P'(\theta)=\theta^{-l_0}J(\theta)$.
Use (6) at both $\theta$ and $\theta^{-1}$. Since $J$ is
reciprocal, multiplication gives
$$
      J(\theta)^2=\theta^{\deg J},\qquad
      \big(\theta H'(\theta)\big)^2=\theta^{\deg H}.
$$
The second equality uses $\theta Q'(\theta)=1$ and
$\deg J+\deg H=q$. Put $h_0=\deg H$, which is odd,
and write $H=A_0^2+t B_0^2$ over $\mathbb F_2$.
At $\theta$ the two summands agree and equal $\theta H'(\theta)$.
It follows that
$$
                H\mid A_0 B_0+t^{(h_0-1)/2}.
$$
Indeed the square of the right side vanishes at every root
of $H$. But the degree on the right is at most $h_0-1$,
so $A_0B_0=t^{(h_0-1)/2}$. Since $A_0(0)=1$ this forces
$H=1+t^{h_0}$.

In particular $h_0\mid q$ by divisibility of the binomials.
The equality $H=1+T^{h_0}$ also holds over the integers by
uniqueness of the coprime monic lift of the factorization
of $1+T^q$ at 2. One can see uniqueness by subtracting two
lifts agreeing modulo $2^i$, dividing by $2^i$ and reducing.
Coprimality and the strict degree bounds on the differences
force agreement modulo $2^{i+1}$. Setting $n=q/h_0$ proves
(1), since $n=1$ was excluded by
[the short-divisor argument](a1-pure-next.md#short).

<a id="order"></a>

## 4. The other simple roots

Write $S=1+t^{l_0}+t^{2q}$. We have
$$
                 P=t^{-l_0}H J^2 S
$$
over $\mathbb F_2$. All the roots of $S$ are simple by
oddness of $l_0$, and none is a root of $Q$ since there
$S=t^{l_0}$. At a root $\theta$ of $S$,
$$
        H=\theta^{-l_0},\qquad Q^2=\theta^{l_0},\qquad
        \theta P'(\theta)=H J^2=Q^2/H=\theta^{2l_0}.
$$
Consequently (6) gives
$$
            S\mid t^{|N_0|}-1,\qquad
            N_0=2^{h+1}(q\kappa-q+h_0).
$$
Here $N_0$ is an odd integer by (6). Since $S$ is a
polynomial in $t^{h_0}$, its roots are stable under all
$h_0$-th roots of unity. Hence $h_0\mid N_0$. Passing to
$X=t^{h_0}$ gives the divisibility in (2), with $N=N_0/h_0$.

For its size take reciprocals, obtaining
$X^{2n}+X+1\mid X^{|N|}-1$. Put
$c=\lceil |N|/(2n)\rceil$ and $r=2nc-|N|$.
Then
$$
                  X^{2n}+X+1\mid (X+1)^c+X^r .
$$
The polynomial on the right is nonzero since $c>0$,
and $r<2n$. Thus $c\ge2n$, as required.

<a id="negative"></a>

## 5. Excluding the negative displacement

In fact, for $R=1$ one **must** have $Z_0>0$. Thus the
conclusions (1) and (2) apply throughout $R=1$. The case
$Z_0=0$ was [excluded separately](a1-pure-next.md#boundary).
We prove this assertion by moving the weight to the crossing
of the constant and highest terms.

Assume $Z_0<0$. Use Section 3 with $M=T^q$, $T=10^A s^D$,
$G^2=T^{l_0}/10$, $B=MGZ$ and $\gamma=\ell/2$.
We know $\ell>1$, so $l_0>q$.
At the [balanced point](a1-pure-norm.md#comparison) the real
exponent $\lambda_b=(1/2-Z_0)/(1+\gamma+\kappa)$ satisfies
$$
             10^{-1/2+\gamma\lambda_b}(1+10^{\lambda_b})
                         <\sqrt2 .
$$
In particular $\lambda_b<1/2$ by $\gamma\ge1/2$.
Give $M$ the dyadic weight
$$
             \lambda_c=-Z_0/(1+\gamma+\kappa)
                          \in(0,\lambda_b).
$$
Then $2B^2$ has weight zero. In the norm
$$
          F=2\Delta=2+2B^2-T^{l_0} Q^2/5-j_0 QJ/25
$$
only $2B^2$ and the constant term have weight zero.
The multiplier 2 is a norm.

### The crossing ring

Write the resulting weight on $s$ in lowest terms as $a'/d'$.
As $2B^2$ has even degree and its coefficient has odd dyadic
valuation, $d'$ is even and $b'=(\deg B^2)/d'$ is odd.
Put $d'=2m'$. As in the [full gap test](window-dyadic-norm.md#residue)
choose $u',v'$ with $a'u'+d'v'=1$, put
$\pi=2^{v'}s^{u'}$, and let $t$ be the reduction of
$2^{-a'}s^{d'}$. In the ring $\mathbb F_2(t)[\pi]/(\pi^{d'})$
we have
$$
 2B^2=t^{b'},\qquad T=\pi^E t^j,\qquad
 E=d'\lambda_c/q,\qquad j=(D-u'E)/d' .
$$
Indeed $E=d'A+D a'$ and $j$ are integers. All odd unit
multipliers disappear modulo valuation one. Hence
$$
   X^2+t^{u'} Y^2+\pi^{m'} X Y
       =t^{b'}+P_+(\pi^E t^j),\qquad
   P_+(T)=Q J+T^{l_0} Q^2 \quad\bmod 2 . \tag{7}
$$
Here $X,Y$ can be taken with Laurent polynomial coefficients
in $t$. To see this, take a Gaussian polynomial representing
the norm as in [the coefficient argument](a1-pure-reflection.md#odd).
Each integral polynomial entering the construction of (6)
of the full gap test has a finite expansion in powers of
$\pi$ with Laurent polynomial coefficients after reduction,
by writing each monomial separately.

Let $r$ be the first odd index with nonzero coefficient in
$P_+$. Since $QJ=H J^2$, $H$ has odd degree and $l_0>q$,
this is the first odd index of $H$ modulo 2. We obtain
$$
                 r\le q,\qquad rE<d'/2 . \tag{8}
$$

### A root with residue one

In $\mathbb F_2[[z]]$ take the unique series $\tau$ with
constant term one such that
$$
                      \tau^{b'}=P_+(z\tau^j).
$$
This is solvable coefficient by coefficient since $b'$ is odd.
The first odd index of $\tau$ is $r$, as is that of
$\tau^{u'}$. Indeed the even powers on the right have no
odd terms, and the term of index $r$ contributes one at
that index. An odd power of a unit with constant term one
preserves the first odd index, also for negative exponents.

In (7) first put $\pi=0$, differentiate with respect to $t$
and evaluate at $t=1$. This gives $Y(1,0)^2=1$ by oddness
of $b'$ and $u'$. Now substitute $t=\tau(\pi^E)$ into (7).
The right side is zero and $Y$ is a unit. Dividing by $Y^2$
and then by $\pi^{d'}$ gives the equality of negative-power
parts
$$
   \pi^{-d'}\tau(\pi^E)^{u'}=\zeta^2+\zeta
          \pmod{\mathbb F_2[[\pi]]},\qquad
   \zeta=\pi^{-m'}X/Y . \tag{9}
$$
Here one may use any series lift of $X/Y$.

For each odd positive integer $b_0$ the coefficients of the
right side at $\pi^{-2^i b_0}$ sum to zero over $i\ge0$,
since each negative term of $\zeta$ is counted twice.
Write $v_0=v_2(d')$. If $v_2(E)\ge v_0$, all positive
distances $d'-j'E$ of terms on the left from exponent zero
are multiples of $2^{v_0}$. Thus $d'$ is alone among them
with its odd part. Its coefficient is one, a contradiction.

If $v_2(E)<v_0$, the distance $d'-rE$ has valuation
$v_2(E)$, the least possible, and is greater than $d'/2$
by (8). It cannot be halved to another distance in the
support, nor doubled without exceeding $d'$. Its coefficient
is again one. This final contradiction proves the assertion.

<a id="finish"></a>

## 6. The opposite side of the weight zero

We now exclude **all** of $R=1$. The preceding sections
give (1) and (2) with $h\ge1$.

### A missing constant coefficient

Suppose $h\ge2$. Choose an irrational weight $-x$ on $M$,
with $x>0$ sufficiently small. Put
$$
     P_0=GQ,\qquad c_0=2j/(WQ),\qquad U=(MZ/Q)^2 .
$$
In the dyadic Laurent expansion at infinity we have
$$
 \begin{aligned}
   v(1/P_0^2)&=1+(2+\ell)x>1,\\
   v(c_0)&=2x>0,\qquad
   v(U)=2Z_0-2\kappa x=1-2^{-h}-2\kappa x>1/2 .
 \end{aligned}
$$
All powers in $c_0$ are strictly negative multiples of $D$,
using $W=10T^{l_0}$ and $\deg_T J=l_0-q$.
In particular $1/(1+c_0)$ is a convergent series with
exponents in $D\mathbb Z$. If $p=\deg_s Z$, all exponents
of $U$ are congruent to $2p$ modulo $D$. But
$$
             2p/D=2\kappa q\notin\mathbb Z ,
$$
since $q\mid e+1$ and $2\kappa q\in\mathbb Z$ would make
$2Z_0$ integral. Consequently $U/(1+c_0)$ has **no constant
coefficient**.

Now
$$
       \Delta/P_0^2=-(1+c_0)\left(1-\frac U{1+c_0}\right)
                          +1/P_0^2 .
$$
Split the fraction in the parentheses into its strictly
negative and strictly positive powers. Each has weight
greater than $1/2$, so their product can be absorbed into
an error of weight greater than one. Combine the resulting
negative-power factor with $1+c_0$. This gives a norm with
constant factor $-1$ in the
[one-sided factorization](window-dyadic-norm.md#split),
which is impossible.

### The last value of $h$

For $h=1$ use
[the second-coordinate gap (8)](a1-balanced-windows.md#pure).
It gives $`1\le H-10^\delta j\,a_2<6 b_3 G/Z`$ at the original
argument, where $H$ denotes the integral norm in that estimate.
Thus $\kappa\le\ell+2\gamma=2\ell$ since $\delta=g+1$.
Using (1) and (2),
$$
         -4(n-1)<N=4(n\kappa-n+1)\le4(3n-1),\qquad
         |N|\ge2n(2n-1)+1 .
$$
For $n\ge5$ these bounds are incompatible. For $n=3$ oddness
forces $N=31$. But modulo $X^6+X+1$ over $\mathbb F_2$ we have
$$
             X^{31}=X(X+1)^5=X^5+X^2+1\ne1 .
$$
This contradicts the reciprocal divisibility of (2) and
finishes the proof.
