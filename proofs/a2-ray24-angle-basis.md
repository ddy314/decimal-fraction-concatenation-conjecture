# Two independent sign tests on a unimodular angular basis

Fix a legal point on a fourth-precision branch, with $z=10^E$ and
$E\ge2418706$. In the notation of the
[root lattice](a2-ray24-fourth-root.md) put
$$
 \begin{gathered}
 v=(r,b)\in\Gamma_R,\quad V(v)^2=r^2+d b^2,\qquad
 q(v)=\frac{r^2-d b^2}{2H}=\frac Q2,\quad
 u=\frac{rk+bX}{G},\quad \mu=\frac{rX+bY}{H},\\
 n=-\frac{3r+d u}{m},\quad P=\mu^2+36q,\quad
 F=(3b)^2-4m u n,\quad J=6m-k .
 \end{gathered}
$$
Here $Y=dk+3G$, $m=H/G$, $d=2639z^2/4-31$, $h=25z/2$,
$S=d+h^2$, $C=744z^2/5$, $G=hC/3$ and $H=C^2/18$.
All the forms are integral, including $q$ since $R^2=d\bmod 2H$.
The Gaussian image has length $T=\sqrt P$ and covolume $225z$.
The two signs to be tested have different effects.

* Replacing $n$ by $-n$ in the second [square](a2-ray24-fourth-sieve.md)
  requires $F$ to be a square.
* Replacing $\mu$ by $-\mu$ in the [one-row inverse](a2-ray24-fourth-root.md#the-exact-test)
  always gives a rational conic point. Denote by $D(v)$ the least
  positive integer clearing its two functionals $u',\mu'$ on the
  **whole** lattice.

**Theorem.** Let $V_1\le V_2$ be the lengths in a Gauss-reduced
basis for $V$. There is a basis $x_1,x_2$ of $\Gamma_R$ with
$$
 \begin{aligned}
 V(x_i)&\le10^{48} E^4 V_2,&
 |q(x_i)|&>E^4 V_2^2/H,\\
 D(x_i)&>10^{-300} V_2^2/H>10^{-300}z,&
 \prod_{i=1}^2\gcd(q(x_i),\mu(x_i))&<10^{300}E^4 .
 \end{aligned}                                                    \tag{1}
$$
Moreover $P(x_1),P(x_2),F(x_1),F(x_2)$ are jointly independent
modulo rational squares. In particular neither row allows either
change of sign with integral data on the entire basis. These are
exact lifts, without a centring assertion on the altered basis.

There is also a version for a ball with no change of basis. The
[short-direction theorem](a2-ray24-angle-basis-ball.md) bounds
repetitions of square classes for both forms and permits at most
one direction with $F$ square in the ball $T\le z^{0.5005}$.

## The denominator and its common prime factors

Write $[v,w]=\det(v,w)/H$ in root coordinates. Complete any
primitive $v$ by $w$ with $[v,w]=1$ and put
$e=(r_v r_w-d b_v b_w)/H$. Then
$$
 e^2-4q(v)q(w)=d,\qquad
 q(w)\mu(v)^2-e\mu(v)\mu(w)+q(v)\mu(w)^2=9S.                   \tag{2}
$$
The second identity follows by evaluating $q$ at
$\mu(v)w-\mu(w)v=(-Y,X)$ and using $Y^2-dX^2=C^2S$.
In particular $q$ is anisotropic since $d\equiv8\bmod13$.

For the changed $\mu$ sign the point is
$$
  (k',X')=(k+\lambda b_v,X-\lambda r_v),\qquad
             \lambda=\mu(v)/q(v).
$$
Indeed the residual $X'^2-dk'^2-6Gk'+18H$ is
$2H\lambda(\lambda q(v)-\mu(v))$. At $w$ the changes of $u,\mu$
are $-m\lambda,-e\lambda$. As $(m,e,q(v))=1$ by (2) and
$(m,d)=1$, this proves the exact formulas
$$
 c(v)=\gcd(q(v),\mu(v)),\qquad D(v)=|q(v)|/c(v).               \tag{3}
$$
Equivalently $D(v)$ is the least positive multiplier putting
$(X-X',k'-k)$ in $\Gamma_R$. The zero value of $\mu$ gives the
original point and $D=1$.

Here is a joint divisor bound for any finite collection of distinct
primitive directions.
$$
             \boxed{\ \prod_i c(v_i)\ \mid\
                     9S\prod_{i<j}|[v_i,v_j]|.\ }             \tag{4}
$$
Each prime of a $c(v_i)$ other than 3 is $1\bmod4$.
Indeed (2) implies $c(v_i)\mid9S$ and, for a prime $p\mid S$
also dividing $q(v_i)$, $e^2\equiv-h^2\bmod p$ with $p\nmid 2h$.

To prove (4), let $g$ be the positive content of $\mu$ on the
lattice and $L=\mu/g$. Equation (2) gives $g^2\mid9S$.
At a prime $p\mid9S$ one has $p\nmid 2d$. If $q$ has a projective
zero modulo $p$, it is a product of two independent linear forms
over $\mathbb Z_p$, up to a unit. Indeed choose a basis with first
coefficient a unit and lift the two simple roots by Hensel's lemma.
Otherwise no primitive row contributes at $p$.

Use the two linear forms as coordinates $a,b$ at $p$. For
$L=Aa+Bb$ the smaller of the two coefficient orders is zero.
Applying $q$ to a primitive vector in the kernel of $L$ gives
$$
 v_p(A)+v_p(B)=v_p(9S/g^2)
$$
by (2), since a primitive generator is $(-Y,X)/g$ in root
coordinates. For a contributing primitive vector with $p\mid a$,
$b$ is a unit and the order of $c$ is at most $v_p(g)+v_p(B)$.
In fact when $v_p(a)>v_p(B)$ the order of $L$ is $v_p(B)$,
and otherwise the order of $q$ suffices. The analogous bound
for $p\mid b$ is $v_p(g)+v_p(A)$. The two bounds sum to
$v_p(9S)$. Within each group retain one row with largest order
of $c$. The order for each other row is bounded by that of its
determinant with the retained row, since both small coordinates
are divisible by that power of $p$. This proves (4).

For a progression of primitive vectors with
$|[v_i,v_j]|=B_0|i-j|$ on an interval of $N$ integers, the same
proof gives the sharper average
$$
 \left(\prod_i c(v_i)\right)^{1/N}
 \le (9S)^{1/N} B_0^2
          \exp\left(2\sum_{p\mid9S}\frac{\log p}{p-1}\right). \tag{5}
$$
In either group the product of the nonzero index differences from
the retained index divides $(N-1)!$. Use
$v_p((N-1)!)\le N/(p-1)$, counting only primes dividing $9S$.

For later use the sum in (5) is at most $\log E+12$.
For primes up to $E$, the sum of $(\log p)/p$ is bounded by
$(\log(E!)+\theta(E))/E$, where $\theta(x)=\sum_{p\le x}\log p$.
Summing $\theta(2n)-\theta(n)\le 2n\log2$ over dyadic intervals
up to the next power of two gives $\theta(E)<3E$. The correction
$\sum_{p\le E}(\log p)/(p(p-1))$ is below 3 by comparison with
$\sum_{j\ge2}2(\log j)/j^2$ and the integral from 2.
Larger prime divisors contribute at most $\log(9S)/E<5$.

## Prescribing the opposite signs locally

On a positively oriented basis one has
$\det(u,b)=mk$. Put $\ell=3kb-2Xu$. Direct expansion gives
$$
                   k^2 F=\ell^2+12GJ u^2 .                  \tag{6}
$$
In particular $F$ is positive definite since $J>0$.
The following conditions can be imposed on an oriented basis of
the lattice modulo $M=9\cdot31^2\cdot7\cdot11=665973$.

At 3 the coordinates $u,b$ are independent. Choose the first row
with $u=3\bmod9$ and $kb=2X\bmod3$. This is primitive since
$3\nmid Xk$. Complete it with determinant one in lattice coordinates.
Then $3\nmid u$ on the second row. Thus (6) gives orders 3 and 0
of $F$ on the two rows, since $v_3(12GJ)=1$ and $9\mid\ell$
on the first.

At 31 the coordinates $u,w=(3b-Ru)/31$ are independent, with
determinant $3mk/31$ a unit. Choose the second row with
$u=31\bmod31^2$ and $w=2X/k-R\bmod31$. This is primitive since
$X/k\equiv R\not\equiv0\bmod31$. Complete in the other row.
The same calculation, now using $v_{31}(12GJ)=1$, gives orders
0 and 3 of $F$.

The two valuations at 3 and 31 of every nonzero $P$ are even,
since $P$ is a sum of two squares. At 7 and 11 its Gaussian
coordinates are independent, by the index $225z$. At 7 choose
the first row with nonsquare norm and the second with square
norm, and at 11 choose the reverse. For example the two Gaussian
vectors $(1,0),(1,2)$ at 7 have norms $1,5$ and $(1,0),(1,1)$
at 11 have norms $1,2$. Interchange and scale the rows by units
as needed to obtain determinant one in lattice coordinates.
This proves the required independence by the Chinese remainder
theorem.

## Keeping the two vectors adjacent

Use an oriented reduced basis $v,w$ of lengths $V_1,V_2$.
The required matrix modulo $M$ lifts to an integral determinant-one
matrix with rows $(\alpha_i,\beta_i)$, $\beta_i\ne0$ and all entries
bounded by $B=4M^3<10^{19}$. To see this take $1\le\beta_1\le M$
and choose $0\le\alpha_1<M^2$ coprime to $\beta_1$ by adding
multiples of $M$ to the initial residue. For primes of $\beta_1$
outside $M$ avoid one class each, using the Chinese remainder
theorem. A Bézout completion of size at most $M^2$ differs from
the prescribed second row modulo $M$ by a multiple of the first.
Adding that multiple with coefficient between 0 and $2M$ gives
the claim, avoiding $\beta_2=0$.

Use $W=10^{20}M$ and consider
$$
       x_i(t)=\beta_i(w+s_i v),\qquad
       s_i=Wt+\alpha_i/\beta_i,\qquad t\in\mathbb Z .
$$
These remain an oriented basis with the specified local residues.
Let $N=\lceil E^4 V_2/V_1\rceil$. Among the three blocks
$[jN,(j+1)N)$ for $j=1,5,9$ one works for both rows in the
following sense. On that block both linear forms
$L_\pm(r,b)=r\pm\sqrt d\, b$ have absolute value at least $V_2/20$
on every $w+s_i v$.

Indeed $|s_i-Wt|\le B<W/100$. For one form $L$ two bad blocks
would give two arguments separated by more than $2WN$, hence
$|L(v)|<V_2/(20WN)$ and $|L(w)|<0.61 V_2$.
In coordinates $(r,\sqrt d\,b)$ the normal of $L$ has length
$\sqrt2$. The absolute sine of the basis angle would therefore
be at most $(|L(v)|/V_1+|L(w)|/V_2)/\sqrt2<\sqrt3/2$,
a contradiction. Each of the two forms rules out at most one block.

Throughout the good block
$$
 \tfrac12 WN V_1<V(w+s_i v)<12WN V_1 .
$$
The larger absolute $L_\pm$ is at least this length. Using their
product for $2Hq$ gives the first two bounds of (1).
For each row the progression in (5) has $B_0=W\beta_i^2$.
The geometric mean of $c(x_1(t))c(x_2(t))$ on the block is below
$$
        (9S)^{2/N}(WB^2)^4 e^{48} E^4<10^{300}E^4 .
$$
Select a value no greater than the mean. Now (3) gives the last
two bounds of (1), using $V_2^2\ge H\sqrt d>zH$.

The construction starts with one legal point. It separates the
other sign choices while preserving the index of the lattice.
It does not force a change of sign at the given point.

The [arithmetic check](../checks/ray24/angle_agent_basis.py)
covers the identities, local prescriptions, and divisor bounds.

## A three-point gap on the same branch

The dual norm in (2) also controls several integral points before
any angular reduction. Allow all integral $(k,X)$ satisfying
$$
 X^2=dk^2+6Gk-18H,\qquad RX\equiv dk+3G\bmod H,\qquad
                         (k,930)=1 .
$$
Keep the same $R$ throughout. On the sheet $Y=dk+3G>0$ write
$$
              Y=C\sqrt S\cosh\theta,\qquad
       \sqrt d X=C\sqrt S\sinh\theta .
$$
For **any three** points with $\theta_1<\theta_2<\theta_3$,
$$
                \boxed{e^{\theta_3-\theta_1}>290z.}           \tag{7}
$$
In particular there are at most two points with $0<k\le50 z^{3/2}$.
For a fixed sign of $X$ there are at most two with $0<k\le900z^2$.
This applies on any branch, even without a point in the original box.

Put $v_{ij}=(X_i-X_j,k_j-k_i)$, $q_{ij}=q(v_{ij})$ and
$\Delta=[v_{12},v_{13}]$. The vectors belong to $\Gamma_R$ since
$R$ is a unit modulo $H$. Using the first point for $\mu$ gives
$\mu(v_{1j})=q_{1j}$ by subtracting the conic equations.
The second identity of (2) on two arbitrary vectors acquires the
square of their relative determinant on the right, by the same
proof. Its left side is now
$$
                        q_{12}q_{13}q_{23}=9S\Delta^2.         \tag{8}
$$
All three factors are positive, since direct substitution gives
$q_{ij}=(9S/d)(\lambda_{ij}-1)^2/\lambda_{ij}$ with
$\lambda_{ij}=\exp(\theta_j-\theta_i)$ for $j>i$.

Every $k_i$ is positive since $C\sqrt S>3G$. Every prime dividing
$k_i$ is $1\bmod4$ since it is odd, prime to $C$ and divides
$X_i^2+C^2$. Thus all three $k_i$ are $1\bmod4$, and two agree
modulo 8. At 2 use a root $\rho^2=d$ lifting $R\bmod H$ as in
[the compact calculation](a2-ray24-compact.md#at-2-and-5).
Set $X_i=\rho k_i+3G/\rho+H l_i$ with $l_i$ 2-adically integral.
Substitution in the conic gives
$\rho k_i l_i\equiv-9\bmod64$ since the other terms contain
$h^2,G$ or $H/2$. Hence
$$
  q_{ij}\equiv \rho(k_i-k_j)(l_i-l_j)
     \equiv 9(k_i-k_j)^2/(k_i k_j)\pmod{64}.
$$
The product in (8) is divisible by $2^{4+4+6}$ and $9S$ is odd,
so $128\mid\Delta$. Equation (8) now gives
$$
  128\le|\Delta|
    =\frac{9S}{d^{3/2}}\,
      \frac{(\lambda_{12}-1)(\lambda_{23}-1)(\lambda_{13}-1)}
           {\lambda_{13}}
    <\frac{9S}{d^{3/2}}\lambda_{13}.
$$
Use $\sqrt d>25.6z$ and $S<816z^2$ for (7). Finally
$e^{|\theta|}\le 2Y/(C\sqrt S)<0.319 k/z+0.9$.
In the first box this is below $16\sqrt z$ and in the second
below $290z$. The first bound controls the sum of the two
absolute parameters and the second their difference for equal
signs, proving the two counts.
