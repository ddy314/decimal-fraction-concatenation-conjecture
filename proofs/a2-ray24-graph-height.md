# An unconditional estimate for every three-dimensional lift

Consider the [two symmetric matrices](a2-ray24-intersection.md)
$U=AA^t$, $W=4(BB^t+31U)/z^2$ attached to an integral basis of
the quadratic congruence at $z=10^E$. In particular $A$ is primitive,
$[U,W]=4z^2$ and $\det W=496$. Assume
$$
 L=\log z,\qquad z^{.48}/3\le |A|_\infty\le3z^{.52}.
$$
These inequalities hold throughout the solution windows in the
intersection test. Let $T$ be the largest absolute primitive minor of
**any** rational three-dimensional space containing $(U,W,z)$ in the
seven coordinates of that test, and put $b=\log(10^5 T)$.

**Theorem.** Uniformly over the space and basis,
$$
                  L<10^{82}T^{12} b^8 .                         \tag{1}
$$
There is a stronger estimate except when the quadratic giving the
last coordinate on the graph is a repeated line and the determinant
quartic is irreducible. In all other cases
$$
                   L<10^{39}T b^3 .                            \tag{2}
$$
The proof below gives a power saving in $z$ for each fixed
nonsquare discriminant field. Its constant involves the regulator
and the order of a specific ideal class. The results here use
classical logarithm estimates. The [spectral bound](a2-ray24-kummer.md)
is stronger and conditional.

For intersection rank two, $T\le896 K^2gH$ in the notation of
[(3) of the joint estimate](a2-ray24-intersection.md). In particular
at fixed $K$ there is an effective saving tending to infinity in the
denominator of that count even on the exceptional graphs. It does
not give the power $z^{9/16}$ required there at radius $100z^{-3/16}$.

## The quadratic and the quartic

It suffices to treat $L>10^5 b$. A deficient projection on $U$
would give a nonzero quadratic of coefficient height at most $T$
vanishing on $A$, impossible by the primitive rational root bound.
As in the [graph argument](a2-ray24-intersection.md#the-bottom-two-ranks),
write
$$
 DW=M(A),\qquad Dz=F(A),\qquad f=\det M,\qquad f(A)=496D^2
$$
with $1\le D\le T$ and all three quadratic entries of $M$ and
the quadratic $F$ integral of coefficient height at most $T$.
In particular $\|f\|_1\le18T^2$ and its coefficient height is
at most $6T^2$. The same root bound implies the polynomial identity
$$
                   D[vv^t,M(v)]=4F(v)^2.                       \tag{3}
$$
Its difference has coefficient sum at most $48T^2$.
Write $F(x,y)=a x^2+d xy+e y^2$, $\Delta=d^2-4ae$.

If $\Delta$ is a nonzero square, factor $F$ into two distinct
primitive rational lines and a content. Their coefficient sums
and the content are at most $16T$ by the Mahler measure bound.
The smaller 5-adic order on $A$ is at most the order of the
two-by-two determinant, by primitivity. Thus one line has value
at least $5^E/(16T)^3$, greater than $48T z^{.52}$, impossible.

If $\Delta=0$, write $F=h\lambda^2$ with a primitive integral
line $\lambda$, $0<h\le T$. At its rational zero, $f\le0$
since by (3) the matrix has an isotropic vector. If $f$ is a
scalar times a squared quadratic, the scalar must be positive,
forcing vanishing at that zero. Then $\lambda(A)$ divides
$496D^2$, impossible since $|\lambda(A)|\ge\sqrt{z/T}$.
If $f$ has two coprime nonconstant factors, group them over
$\mathbb Z$ with their multiplicities. Each has coefficient sum
at most $300T^2$ by the same Mahler measure bound. Their values
on $A$ are nonzero and at most $496T^2$ in absolute value.
The adjugate of the homogeneous Sylvester matrix expresses a
nonzero integer times each pure cube as a combination of the
factors times monomials, with multipliers bounded by $6(300T^2)^3$.
It follows that
$$
              |A|_\infty\le24(300T^2)^3\cdot496T^2,
$$
also impossible. Here the matrix has four rows and the monomials
have degree at most two.

Only an irreducible quartic remains in the repeated-line case.
Divide out its content. Apply
[Bugeaud–Győry, Theorem 3, (3.3)](https://matwbn.icm.edu.pl/ksiazki/aa/aa74/aa7437.pdf#page=4)
with degree four, height bound $6T^2$ and right-side bound $496T^2$.
This gives
$$
 .47 L<\log |A|_\infty
 <3^{39}4^{90}(6T^2)^6(2b)^8,
$$
which proves (1) here.

## Two split primes are forced

Assume now $\Delta$ is nonsquare. Put $K_0=\mathbb Q(\sqrt\Delta)$,
with conjugation denoted by a bar, and for $A=(x,y)^t$ form
$$
       \alpha=2a x+(d+\sqrt\Delta)y,\qquad
             \alpha\bar\alpha=4aDz .
$$
Here $a\ne0$. The determinant of this pair of linear forms has
absolute value $|4a\sqrt\Delta|$. At either prime over $p=2,5$,
in the normalization $v(p)=1$, the smaller valuation on
$\alpha,\bar\alpha$ is at most $v(4a\sqrt\Delta)$ by primitivity.
The sum of the two valuations is at least $E$. Since the entries
are integral and $\log |4a\sqrt\Delta|\le 2b$, they have
different orders. Thus both rational primes split in $K_0$.

Choose $\mathfrak p_p$ where $\alpha$ has higher order and put
$\mathfrak a=\mathfrak p_2\mathfrak p_5$. Write $j$ for the order
of this ideal in the class group, $R$ for the regulator if $K_0$
is real, $R=1$ otherwise, and $J=jR$. We will show that
$$
               \boxed{L<10^{36} J b\,(1+\log(4J)).}             \tag{4}
$$
For a fractional ideal let its size in the next estimate be the
sum of the absolute exponents times the log prime norms. Then
$$
               \operatorname{size}((\alpha)\mathfrak a^{-E})
                           \le 10 b.                           \tag{5}
$$
Indeed the contribution is at most $\log|4aD|$ plus twice the
sum of the two smaller orders multiplied by $\log p$.
That sum is at most $\log|4a\sqrt\Delta|$ by squaring.
The same calculation applies to the conjugate ideal.

The [quadratic class number formulas](https://homepage.univie.ac.at/dietrich.burde/papers/burde_71_ant.pdf#page=57)
give $J\le20T b$. Indeed $|D_{K_0}|\le4|\Delta|\le20T^2$,
$j$ is at most the class number, and $L(1,\chi)\le2+\log |D_{K_0}|$
by periodicity and partial summation. This gives (2) from (4).
In particular (2) implies (1).

## A simultaneous archimedean approximation

Fix a complex embedding and put $\xi=\alpha/\bar\alpha$. Then
$$
  z^{.48}e^{-b}\le |\alpha|,|\bar\alpha|\le z^{.52}e^b,
  \qquad |\log |\xi||\le .04 L+2b.
$$
Apply the quartic to the inverse linear change,
$$
 Q(Y)=f\big((d+\sqrt\Delta)-(d-\sqrt\Delta)Y,2a(Y-1)\big).
$$
It is nonzero since the change is invertible, is integral over
$\mathbb Z$, and has coefficient sum at most $e^{6b}$ in either
embedding. Moreover
$$
        \bar\alpha^4 Q(\xi)=(4a\sqrt\Delta)^4\cdot496D^2 .
$$
Hence $0<|Q(\xi)|\le e^{16b-1.92L}$. The leading coefficient
has modulus at least $e^{-6b}$ by the norm, so there is a root
$\beta$ with
$$
     |\xi-\beta|<e^{-.46 L},\qquad h(\beta)\le6b,
     \qquad [K_0(\beta):\mathbb Q]\le8.                       \tag{6}
$$
Here $h$ is absolute logarithmic height. The root height estimate
uses the local root bound at all places, with cancellation of
the leading coefficient by the product formula. If $K_0$ is real,
$\beta$ is real too. Otherwise its difference from its complex
conjugate would have modulus at least
$\exp(-64(12b+\log 2))$ by the same product formula, contradicting
(6). In either case $\beta\ne0$ and
$$
             u=\xi/\beta,\qquad 0<|u-1|<e^{-.4L}.              \tag{7}
$$

## Reduction in two or three logarithms

Take $\tau$ generating $\mathfrak a^j$ and put
$\theta=\tau/\bar\tau$. In the real case choose a positive
fundamental unit $\varepsilon>1$ and write $R=\log\varepsilon$.
In the imaginary case omit $\varepsilon$ and the last coordinate
in the following lattice:
$$
 (l,m,n)\longmapsto
 \big(lb,\ (lE+mj)\log 10,\
         l\log|\xi|+m\log|\theta|+nR\big).                    \tag{8}
$$
Use the Euclidean norm $H$ on this image. With the same omission
in the product, one has
$$
      h(u^l\theta^m\varepsilon^n)\le30H .
$$
In fact (5) bounds the finite contribution for
$\xi^l\theta^m\varepsilon^n$ by
$10b|l|+|lE+mj|\log10$. The two infinite absolute values are
reciprocal, giving at most the absolute last coordinate in (8),
or zero in the imaginary case. The cost of $\beta^{-l}$ is at
most $6b|l|$.

The determinant in (8) equals $Jb\log10$. Every nonzero length
is at least $.48$, using the integral trace and norm $\pm1$ of a
real fundamental unit. Take independent vectors at the successive
minima, of lengths $H_i$. The product is at most twice the
determinant by Minkowski's second theorem in dimensions two and
three. Thus their index $m_0$ is at most two. By taking determinants
with the other columns, $m_0$ times the vector of $(1,0,0)$
has integral coordinates $c_i$ in these vectors with
$$
                    |c_i| H_i\le4L.
$$
Here the input vector has length below $2L$. If $u_i$ denotes the
multiplicative element of a chosen vector, then
$u^{m_0}=\prod_i u_i^{c_i}$. Among the active terms at least one
has $H_i\ge b$, since the first coordinate cannot be obtained
from vectors with $l=0$.

First suppose $u,\theta$ and, when present, $\varepsilon$ are
multiplicatively independent modulo roots of unity. Use principal
logarithms to write $m_0\log u$ as $\sum c_i\log u_i$ with an
integer multiple of $\log(-1)$ added if needed. In the real case,
square the equality of powers first and use positive real arguments
$u_i^2$ instead, so no extra logarithm is required. In the imaginary
case the coefficient of $\log(-1)$ has absolute value at most $20L$.
There are at most three independent logarithms in a field of degree
at most eight. The form is nonzero by (7). Its modulus is below
$e^{-.39L}$. A single logarithm of a nontrivial algebraic number
in this field gives no exception. Indeed if only one coefficient
is active and there is no logarithmic correction, the elementary
norm bound for the number minus one, of height at most
$60H_i+\log2$, gives $.39L<500 H_i$, with
$H_i\le 2Jb\log(10)/.48^2$.

For two or three logarithms use the
[Matveev estimate (6)](a2-ray24-rotated-gram.md#a-logarithmic-estimate-uniform-in-the-root)
with parameters $1000 H_i$ for the active terms and $4$ for the
correction if present. These dominate the degree times the height
and the absolute logarithm, since
$|\log \gamma|\le 8h(\gamma)+\pi$ for this determination.
Put the term of length at least $b$ last. Then
$$
            \prod A_i\le 10^{11} J b,\qquad
                         B_0\le 10 L/b .
$$
The product allows a factor $1/.48$ for each omitted vector.
We obtain
$$
        .39 L < 10^{29} Jb (1+\log(10L/b)).                   \tag{9}
$$

## Multiplicative dependence

The other generators alone are independent, by the valuations of
$\theta$ and the infinite order of $\varepsilon$ when present.
Thus a dependence puts a positive power of $u$ in $K_0$.
For each conjugate of $u$ over $K_0$, the quotient by $u$ is
a root of unity of degree at most 32, hence order at most 2048
by $\varphi(n)^2\ge n/2$. The product $d_0$ of these orders is
below $10^{10}$, with at most three nontrivial factors. Then
$u^{d_0}\in K_0$.

The original dependence now shows the fractional ideal of
$u^{d_0}$ has the shape $(\mathfrak a/\bar{\mathfrak a})^m$ for
an integer $m$, and no other exponents. Hence
$$
        (u^{d_0})^j=\zeta\,\theta^m\varepsilon^n
$$
with a root of unity $\zeta$ of order dividing 12 and a unit
factor omitted in the imaginary case. In particular $u$ cannot
be torsion, by (7) and the degree bound (or the order bound).
For $\theta$ alone and the optional unit, use the lattice (8)
with $l=0$ and the first coordinate deleted. Its covolume equals
$J\log 10$, also in dimension one. The vector of $(m,n)$ there
has length at most $10^{13} j L$. Indeed $h(u)\le60L$ from (8),
and each of its two coordinates has absolute value at most
$2d_0 j h(u)$. Use successive minima as before, with index at
most two. Multiply by 12 as well to remove torsion. The resulting
nonzero linear form is $12m_0d_0 j\log u$ (twice this in the
real case if squaring the arguments). If $L\le10^5(b+\log(4J))$
then (4) already holds. Otherwise this form still has absolute
value below $e^{-.39L}$.

The same parameters on this smaller lattice have product below
$10^{11} J$ and the coefficient ratio parameter is at most
$10^{18}jL$, including the correction. In the single-logarithm
case use the elementary argument above with the smaller covolume.
Otherwise the estimate gives
$$
           .39 L<10^{29} J (1+\log(10^{18}jL)).                \tag{10}
$$
Both (9) and (10) imply (4). Indeed for $x=L/(Jb)$ and
$y=1+\log(4J)>1$ one gets
$x<10^{31}(y+\log x)$ whenever $x\ge1$, using
$j\le J/.48$ and $(\log b)/b<1$. At $x=10^{36}y$ the right
side is smaller and its ratio to $x$ decreases thereafter.
This proves the theorem.

## A smaller constant in the imaginary quadratic case

If $\Delta<0$ the fixed determinant is effective directly at 5.
With $j$ as above one has
$$
                          L<4\cdot10^7 j b.                    \tag{11}
$$
We may assume $L>10^5 b$ as before. Use $v=v_{\mathfrak p_5}$.
The equation for $Q(\xi)$ gives
$$
 \eta=\frac{\bar\alpha^4 Q(0)}{(4a\sqrt\Delta)^4 f(A)},
 \qquad v(\eta-1)\ge E-20b>.42 L .
$$
Indeed each discarded term in the numerator has a factor $\alpha$
and the denominator has valuation at most $10b/\log5$. In
particular $Q(0)\ne0$. By (5) the ideal of $\eta$ differs from
$\bar{\mathfrak a}^{4E}$ by an ideal of size at most $72 b$.
Here the sizes of the two principal ideals from $Q(0)$ and the
denominator are at most $12b,20b$. This proves also $\eta\ne1$.

Take $\tau'$ generating $\bar{\mathfrak a}^j$. It is a unit at
our place. If $\eta,\tau'$ are multiplicatively dependent, then
$(\eta)=\bar{\mathfrak a}^h$ with $0<|h|<3L$, by the same ideal
argument. Thus $\eta^{12j}=(\tau')^{12h}$. The binomial formula
and the norm of $(\tau')^{12}-1$ give
$$
       v(\eta-1)\le \frac{12j\log10+\log4+\log(3L)}{\log5},
$$
proving (11).

Otherwise take a planar Gauss-reduced basis of
$$
            (72 b l,\ (4E l+j m)\log10),\qquad l,m\in\mathbb Z .
$$
In an imaginary quadratic field the height of a number is half
the larger log norm of its coprime numerator and denominator ideals,
so the length bounds the height of $\eta^l(\tau')^m$.
Writing the lengths as $H_1,H_2$ gives
$$
  H_i\ge\log10,\qquad
  72 b j\log10\le H_1H_2\le(2/\sqrt3)72 b j\log10<192 j b .
$$
Write $\eta$ as a power product with exponents $c_1,c_2$ in the
basis. Under failure of (11), both exponents are nonzero. Otherwise
the vector of $(1,0)$ is a basis vector up to sign, of length at
least $4L$, contrary to the last bounds. By the determinant formula
$|c_i|H_i<6 L$.

Apply [Bugeaud–Laurent as stated by Bugeaud, Proposition 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa80/aa8032.pdf#page=4)
with these two logarithmic height parameters. The generators
generate $K_0$ since $\tau'$ is not rational. The residue degree is
one. Inverting a generator as needed gives a difference of two
positive powers with valuation $v(\eta-1)$. Put $x=L/(jb)$.
The parameter $b'=(|c_1|H_1+|c_2|H_2)/(2H_1H_2)$ is below $x/25$.
Thus
$$
         .42 x<290\cdot192
                  \max\{\log(x/25)+1,9\}^2 .
$$
At $4\cdot10^7$ this fails, and the ratio of the right side to
$x$ is decreasing thereafter.

The [checker](../checks/ray24/graph_height.py) verifies the polynomial
identities, exercises the split-prime ideal orientations and both
reductions, and checks the numerical margins. It does not assume
the existence of a solution of the ray.
