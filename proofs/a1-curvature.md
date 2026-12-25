# A1. Both sides of the first curvature shell

<a id="result"></a>

## 1. Bounds with a pure second block

Assume [the height inequality (V)](window-torus.md#scope).
Use the [first curvature shell](a1-contact-windows.md#shells)
$$
 N=\max(r+g+1,s)=2k+1\le4g,\qquad
 k+r\ge g+1,\qquad k+s\ge2g+2.
$$
Suppose
$$
 b_1=b=10^{2k+r}-w,\quad b_2=10^\nu,\qquad
 \nu=k-g+s-1,\qquad i=v_2(b)<\nu,\quad f=v_5(b)<\nu .
$$
Then **the entire range $k\ge g$ is finite**, including
the side $s<2k+1$. More precisely there is an absolute
$\epsilon>0$ such that, apart from finitely many lifts,
$$
 \boxed{\begin{aligned}
 &d_2,d_5\le g,\qquad c=2g-n_3\ge1,\qquad \tau=\nu-g\ge1,\\
 &g-k\ge\tau+c+\epsilon k,\\
 &s=2k+1\quad\Longrightarrow\quad 3g\ge4k+\epsilon k.
 \end{aligned}} \tag{1}
$$
When $\mathcal K=3$ and $s<2k+1$, we also have
$3g\ge4k+2\tau+c-o(k)$. We do not claim
a numerical cutoff.
Here $d_p=v_p(b_3)-\nu$. In particular no bound on $r$
or assumption that $s$ realizes the maximum is needed for
the finiteness assertion. In the residual range the
[fixed plane curve argument](a1-js-polynomial.md#result)
reduces the two normalized denominators to finitely many
pairs of rational polynomials and forces rank one.

We retain $H=10^h$, $h=2k+r$, $G=10^g$, $Z=10^k$,
$E=10^\nu$, $P=10b+1$, $m=m_3$, $n=n_3=m-g$,
$T=10^n$, $L=10^{2k+s}=10EGZ$, and write
$$
 b_3=E2^{d_2}5^{d_5}j,\quad (j,10)=1,\qquad
 a_p=m-d_p,\quad X=2^{a_2}5^{a_5},\quad v=j/X=u/E .
$$
The [basic depth restrictions](a1-contact-windows.md#complement)
give $0<d_2<m$, $0<d_5\le m$, $X>E$ and $n\ge3$.
Here and below $x,y,z$ denote the actual numerators.
The parameters satisfy
$$
 2g+1\le3k,\qquad k\le2g-1,\qquad r\le2k-g,\qquad
 g+1\le\nu\le3k-g .
$$
All lengths are $O(k)$ by [C03](common.md#c03), so bounded
$k$ gives only finitely many lifts.

<a id="edges"></a>

## 2. The two exceptional depth patterns

The [two-prime curve argument](a1-js-torus.md#result) rules
out an infinite sequence with $d_2=m-1$. For this step only
the hypothesis $d_2=m-1$ itself is used. The sufficient
condition $s=2k+1$, $k\ge g$ for reaching that depth
plays no role in the argument once the depth is given.

We also get finiteness for $d_5=m$. Suppose otherwise,
and use [the sequence fields](window-torus.md#scale) with
length scale $k$. In this case $X=2^{m-d_2}$ and $X>E$,
so $m-d_2$ grows at least proportionally to $k$. From
[the 5-adic comparison](a1-contact-windows.md#complement),
$$
 v_5(v)=0,\qquad v_5(P+2v)=n.
$$
Here $n$ also grows at least proportionally to $k$
since $`m\log_{10}2>\nu\ge g`$.

The four affine coordinates
$$
 b,\quad v,\quad bP/v,\quad v(1+v)/b \tag{2}
$$
are integral outside 2 and 5. By
[the independence test on a curve](a1-js-torus.md#curve)
the two functions $b,v$ are independent over the small
field. Indeed $b$ has a pole and $v$ a zero at infinity,
$v$ has a pole at 2, and both functions are bounded at 5
where $P+2v$ is exponentially small. The two missing
points would be exhausted by infinity and 2. Now use the
[logarithmic form for common primes](a1-js-torus.md#differential),
this time replacing $d\log v$ by $d\log(P+2v)$ at 5.
With $`\alpha=\log_{10}2`$ and $\beta=1-\alpha$ we obtain
$$
 \beta n\le\log_{10}j+o(k)
 \le\alpha m-\nu+o(k)<\alpha n+o(k).
$$
Since $\beta>\alpha$ this is impossible. This argument
does not require an upper bound on $h/\nu$ beyond the
length bounds above.

<a id="ordinary"></a>

## 3. Ordinary depths

Suppose $d_2\le m-2$, $d_5<m$. Exactly as in
[the regular wall computation](a1-contact-windows.md#regular),
$d_2,d_5\le g$ since the two high formulas $m=3d_2-1$
and $m=3d_5$ are incompatible, and both cannot be below
$g$. In particular $c\ge1$, $a_p\le2g$,
$\min(a_2,a_5)=n$ and $`\log_{10}j\le2g-\nu`$.

We explain the changes needed to use the
[regular curve argument](a1-wall-curve.md#fibre).
If $b,v$ are independent over the decimal torus, apply
the [common-prime differential](a1-js-torus.md#differential)
with $d\log w$ at infinity, after wedging with the base form.
This time we do not use any approximation to $u$.
It would give
$$
 2k\le\log_{10} j+o(k)\le2g-\nu+o(k)\le g+o(k),
$$
which is impossible by $2g+1\le3k$. Thus the relative
dimension of (2) is at most one.

The scaled conic is exactly
[(4) of the regular curve argument](a1-wall-curve.md#fibre).
The gain at either finite place is $g$ by the
[calculation for $n<2g$](a1-wall-depth.md#conic).
At infinity it is $h+k+2g-r$ when the base includes
$db$ and $h+k+2g$ otherwise. Thus if the projective point
were free we would need
$$
 k+g-r+g\le\log_{10} j+o(k)\le 2g-\nu+o(k).
$$
This would imply $r\ge k+\nu-o(k)$, whereas
$k+\nu-r\ge2g-k+1$. To see a uniform margin also near
$k=2g$, use the stronger case distinction below.

* If $s=2k+1$, then $\nu=3k-g$, and $k+\nu-r\ge2k$.
* If $s<2k+1$, then $r=2k-g$. If $k+\nu-r=o(k)$ we
  must have $k=2g-o(k)$, $\nu=g+o(k)$. The real gain
  above also includes $i,f$ at 2 and 5 from $db$, or
  an extra $r$ when $b$ is algebraic. Thus only
  $i,f=o(k)$ with $b$ transcendental could remain.
  But the [first-block size test](a1-contact-windows.md#complement)
  $X^2>B E/(1+1/E)$, $B=b/(2^i5^f)$, now gives
  $4g\ge h+\nu-o(k)$ since $X\le10^{2g}$,
  contradicting $h=4k-g$.

This proves algebraicity of the projective solution.
The affine scale is determined by
[(7) of the JS argument](a1-js-torus.md#conic), with
$C_*=\tfrac12+10^{-r-1}(1-G^{-1})+\mathcal K10^{-N}$
and $\lambda=EZ/H$. Here $w/10^r\le1/2<C_*$, and again
$y>L(1-1/(2Z^2))$. Thus all the fibre arguments in
[Sections 2 and 3](a1-wall-curve.md#fibre) apply. They
use (2), the scaled conic and this affine formula, with
$Z$ nonconstant on the torus. Neither the split case
nor a pair of distinct real conjugate ends is possible.

Consequently we have the
[regular-function estimate](window-units.md#lemma) and
$i_p=v_p(b)\le r+o(k)$ by applying it to $w$, since
$h=2k+r$. In fact by
[the argument on the real circle](a1-wall-curve.md#circle)
there is an $\epsilon_0>0$ with
$$
 i_p\le r-\epsilon_0 k \qquad (p=2,5) . \tag{3}
$$
Indeed equality up to $o(k)$ would make $w/10^r$ either
a small coefficient or a function of the angle alone.
In both cases $b=10^r(Z^2-w/10^r)$ would be negative for
small positive $Z$ with the coefficient or angle fixed.

### Both local constraints

Apply the regular-function estimate to the positive function
$$
 F=\frac{v(1+v)}b-\frac vH=\frac{v^2+v w/H}{b} .
$$
Its real logarithm in base ten is at most
$-h-\nu-\min(\nu,2k)+O(1)$. At either prime its valuation
is at least $-\max(2a_p+i_p,a_p+h)$.
We claim that **both** primes must satisfy
$$
 2a_p+i_p\ge h+\nu+\min(\nu,2k)-o(k) .
$$
To prove it, suppose this fails for one prime by a positive
multiple of $k$. The other term must then give
$2g\ge a_p\ge\nu+\min(\nu,2k)-o(k)$.
Since $g\le3k/2$, $\nu\ge g+1$, we need
$\nu=g+o(k)<2k$ and $a_p=2g+o(k)$.

<a id="limit"></a>

### The one-prime equality case

Define the positive regular function $I=E^2 H F$.
It is bounded at infinity and satisfies
$$
 v_p(I)\ge-o(k),\qquad
 v_p(I+E^2v)=2\nu+h-2a_p-i_p\ge\delta k
 \tag{4}
$$
for some fixed $\delta>0$ by the assumed violation.
We have identically
$$
 b(v+I/E^2)=H v(1+v).
$$

If $I$ belongs to the small field and $b$ is transcendental
over the torus, then $v$ is transcendental too by this
identity and $0<I/E^2<1$. But $v+I/E^2$ cannot vanish on
the generic open curve. Its zero and pole distinguish the
two ends, whereas they must be nonreal conjugates.

In the Laurent case $I$ is a small coefficient by its
real and finite bounds. In the remaining nonreal case
with $I$ outside the small field, the
[one-prime equality lemma](window-units.md#equality)
makes $I$ a function of the angle alone. In either case
keep $I$ positive, fixing an angle if needed. By (4)
every torus exponent of $I+E^2v$ is strictly positive
in the direction of the length vector. Take a nearby
integral direction with the same strict inequalities
and let its parameter tend to zero through positive
values. This would give $E^2v\to-I<0$, contradicting
[positivity on the real product](a1-wall-curve.md#circle).
This proves the claim.

### Deducing the bounds

If $\nu\ge2k$, then $k\ge g$ since $\nu\le3k-g$,
and the claim would give $4g\ge6k-o(k)$ by (3).
Hence $\nu<2k$. Put $c_p=2g-a_p$. We obtain
$$
 2(g-k)\ge 2\tau+2c_p+r-i_p-o(k).
$$
Choose a prime with $c_p=c$ and use (3). This proves
the second line of (1) with a uniform positive $\epsilon$.
When $s=2k+1$, substitute $\tau=3k-2g$ to obtain
the last line. For $\mathcal K=3$, $s<2k+1$, the
[contact integer formula JS5](a1.md#a1-04) gives
$x\equiv2\bmod10$, so $i=0$ by reduction. Using
$r=2k-g$ and $2c_2\ge c$ at 2 gives the extra conclusion
in Section 1. This completes the proof.
