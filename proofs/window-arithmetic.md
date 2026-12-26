# Finite quadratic checks for DD and A1

This note gives the integer enumeration used for the
[odd DD tails](dd-odd-windows.md#short),
[balanced A1 tails](a1-balanced-windows.md#conic) and
[first curvature shell](a1-contact-windows.md#curvature).
Each application uses **three** integer variables, homogenizing
the affine prefix in the curvature calculation.
The length and denominator loops, linear forms, quadratic and
final digit checks are specified in the respective proofs.

<a id="quadratic"></a>

## 1. Bounding all three coefficients

Let $x$ be a row vector in $\mathbb Z^3$, subject to linear congruences,
three independent rational linear forms of absolute value at most 1,
and $\mathcal Q(x)=0$ for a homogeneous quadratic $\mathcal Q$.

Start with the identity row basis $L$. To impose $xc\equiv0\bmod m$,
use ordinary integer row operations of determinant $\pm1$ on $L$
to turn the residues of $Lc$ into $(d,0,0)^t$ modulo $m$. This
is just the Euclidean algorithm on three representatives.
Multiply the first row by $m/\gcd(m,d)$, including the case $d=0$.
The resulting row lattice is exactly the intersection with the
new congruence. For a union of alternatives repeat this step on
each branch, taking all combinations.

Write the three forms as $xW/s$ with $W$ integral and $s$ a
common positive denominator. Choose any unimodular row change $T$.
For efficiency one may reduce $LW$ by LLL and verify
$\lvert\det T\rvert=1$ and the basis identity by integer arithmetic.
Put

$$
  V=TL,\qquad A=VW,\qquad G=AA^t,\qquad
  b_i=\left\lfloor\sqrt{\frac{3s^2\det G_{\widehat i}}{\det G}}\right\rfloor,
$$

where $`G_{\widehat i}`$ deletes row and column $i$.
For $x=zV$ the squared Euclidean norm of $zA$ is at most $3s^2$.
Column $i$ of $A^{-1}$ has squared norm
$`(G^{-1})_{ii}=\det G_{\widehat i}/\det G`$.
Cauchy–Schwarz therefore gives $|z_i|\le b_i$.
All floors can be computed by integer division followed by integer square root.

Reorder the rows and bounds so that $b_1\le b_2\le b_3$.
Here is the entire inner loop, with inclusive ranges.

```text
for u = -b1,...,b1 and v = -b2,...,b2:
    put X = u V1 + v V2
    C = Q(X)
    A = Q(V3)
    B = Q(X+V3) - A - C
    if A != 0:
        skip unless B^2 - 4*A*C is a nonnegative perfect square r^2
        take the integer values among (-B+r)/(2*A), (-B-r)/(2*A)
    else if B != 0:
        take -C/B if integral
    else if C == 0:
        take every integer from -b3 through b3
    else:
        skip
    for each value w taken with |w| <= b3:
        apply the digit and coprimality tests to X+w V3
```

Indeed the tested polynomial is identically
$\mathcal Q(X+wV_3)=Aw^2+Bw+C$. In particular the test also
covers a whole isotropic line. No estimate on the quality of a
reduced basis, numerical root tolerance or search cutoff is involved.

For reproducing the tables it is convenient to try the unsplit
lattice first. In the DD calculation use the sign refinements if
$(2b_1+1)(2b_2+1)>600$. In A1 use the $j$ refinements above
$2000$, then the norm refinements on any resulting branch above
$5000$. A long identically zero line can be split in the same way.
These numbers only select the method of enumeration. The tables
count rows **before** splitting, so overlaps between alternatives
do not affect them.

<a id="norm"></a>

## 2. Prime powers of a sum of two squares

In the A1 proof let $X,Y$ be the two integral linear forms with

$$
 X^2+Y^2=\Delta u^2,\qquad \Delta>0,\qquad u>0.
$$

At any $p^a\parallel\Delta$ the following refinements are exhaustive.

* At $2$ impose $2^{\lfloor a/2\rfloor}\mid X,Y$ and
  $2^{\lceil a/2\rceil}\mid X+Y$. After extracting the common
  power of 2 the norm has depth 0 or 1, the latter only for two odd entries.
* For $p\equiv3\bmod4$ reject the entire row if $a$ is odd.
  Otherwise impose $p^{a/2}\mid X,Y$. In fact $-1$ is a nonsquare
  and the valuation of a nonzero sum of squares is even.
* For $p\equiv1\bmod4$ choose $r^2\equiv-1\bmod p^a$.
  A root modulo $p$ lifts one digit at a time since $2r$ is a unit.
  Take the union, for $t=0,\ldots,a$, of

  $$
    p^t\mid X+rY,\qquad p^{a-t}\mid X-rY.
  $$

  The product is divisible by $p^a$, so at least one allocation
  of these $a$ powers exists even when both factors vanish modulo $p$.

One can use any subset of the prime powers. Omitting a refinement
only enlarges the region to check.
