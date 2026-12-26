# One scalar test for a shifted exponent

At the exact exponent, the solution vector in the [six-dimensional
lattice](a2-ray24-returns.md#the-exact-dual) has two identical blocks.
Restricting to this diagonal gives a three-dimensional lattice of
covolume $z$. Its dual has a single scalar test. A solution forces
a nonzero hit at radius $10^4 z^{-1/2}$, or more than $z^{5/8}$ hits
at radius $10^4 z^{-3/16}$. The same construction works away from the
centre by changing the link between the first and last coordinates.

The [uniform estimate](#uniform-estimate) below gives the expected
asymptotics for this test, even with independent shifts at $2$ and $5$
and a weakened link. Its starting exponent is **ineffective**.
The diagonal test changes the counting problem. It does not give an
upper bound on the original intersection.

## The lattice and the scalar test

Let $z=10^e$, $e\ge1$, $A=2639$, and choose one square root $s$ of
$-31$ in each of $\mathbb Z_2,\mathbb Z_5$. In congruences use the
corresponding simultaneous residue. Let
$$
 f,l,M\ge1,\qquad (f,l)=1,\qquad fl\mid M\mid z.
$$
Write $\Delta=\Delta(z,s;f,l,M)$ for the lattice of
$(a/z,b/z^2,c/z)$ with integer entries before scaling and
$$
 248a+sb-z^2c\equiv0\pmod{z^4},\qquad
 fc-Ala\equiv0\pmod M.                                      \tag{1}
$$
The first congruence determines $b$ modulo $z^4$ for every $a,c$.
The second has index $M$ on these pairs since $(f,Al,M)=1$.
Thus $\det\Delta=M$. For $f=l=1$, $M=z$, (1) is exactly the
restriction obtained by identifying the two blocks.

For $0<\epsilon<1/2$ define $N(\epsilon)$ as follows. Loop over integers
$|B|\le z^2\epsilon$ and put
$$
 u=s^{-1}B\bmod z^4,\qquad n=\left\lfloor248u/z^3\right\rceil,
 \qquad m=\left\lfloor u/z\right\rceil,\qquad d=z/M.
$$
Here the brackets denote nearest integers. Keep $B$ precisely when
$$
 |248u/z^3-n|,\ |u/z-m|\le\epsilon,\qquad
 d\mid n,\quad d\mid m,\quad fn-Alm\equiv0\pmod z.             \tag{2}
$$
Count each surviving integer once, including zero. Neither ties nor
the lift of $u$ affect the result. Then
$$
 N(\epsilon)=\#\{y\in\Delta^*:\|y|_\infty\le\epsilon\}.
$$
In fact the dual vectors have the form
$$
 (z\alpha+248u/z^3-dAlh,\quad z^2\beta+su/z^2,\quad
 z\gamma-u/z+dfh)
$$
with integral parameters. The two extra generators have successive
orders $z^4,M$ over the dual of the unconstrained scaled lattice.
The middle coordinate $B/z^2$ fixes $u$ modulo $z^4$. The other two
coordinates must equal $248u/z^3-n$ and $m-u/z$. They exist exactly
when $(n/d,m/d)\equiv h(Al,f)\pmod M$ for some $h$. The pair $(Al,f)$
generates the unit ideal modulo $M$, so the determinant condition in
(2) is sufficient and $h$ is unique modulo $M$. The
[checker](../checks/ray24/diagonal.py) compares (2) with basis inversion.

## Quantitative implication for a solution

Let $z'=10^E$ be a solution exponent in the
[integer system](a2-ray24.md#1-integer-recovery-first-pair-tests-and-the-finite-certificate),
$t=10^{|E-e|}$ and $t^2\mid z$. Set $M=z$ and $U'=Ak+14880z'$.
The matching signs give
$$
 z'^4\mid400(248k+8sX-z'^2 U').
$$
Indeed $X-sk$ is divisible locally by $z'^2/8$ at $2$ and by $z'^2$
at $5$ for appropriate signs, by factoring $X^2+31k^2$ and using
that $k$ is a unit. Multiply the expression in parentheses by $k$.
The result is $-4(X-sk)^2-4(744/5)^2z'^4$.
Use the same local roots at the centre and take
$$
\begin{array}{c|c|c|c}
 & f& l &(a,b,c)/400 \\ \hline
 E\ge e&1&t^2&(k,8X,t^2U') \\
 E<e&t^2&1&(t^4 k,8t^4 X,t^2 U').
\end{array}
$$
In the second row the first congruence follows after multiplication
by $t^4$. In both rows $(fc-Ala)/400=14880t^3z$. By the real box,
$|U'|<31000z'$, and we have a nonzero vector of norm at most
$K=2\cdot10^7 t^3$ in $\Delta$.

Replace it by its primitive lattice divisor $x$. In $x^\perp$ the
dual lattice has planar covolume $\|x\|_2/z\le\sqrt3 K/z$, by
completing $x$ to a basis and taking the dual basis. A translate
of a square of side $\epsilon/\sqrt2$ in this plane contains at least
its area divided by that covolume in points. Subtract one such point
from all of them. The diameter bound gives
$$
 N(\epsilon)\ge\frac{z\epsilon^2}{2\sqrt3 K}.                 \tag{3}
$$
In particular, for every $\alpha>0$ with $10^4z^{-\alpha}<1/2$,
$$
 N(10^4 z^{-\alpha})>z^{1-2\alpha}/t^3.
$$
For $|E-e|\le e/100$ the choice $\alpha=3/8$ forces more than
$z^{11/50}$ hits. One may take the union of the scalar lists for
all such shifts, retaining each $B$ only once. An upper bound
$z^{11/50}$ on the union for each choice of signs suffices to exclude
the whole window. At the exact centre, $\alpha=1/2$ already forces
a nonzero hit. These are sufficient exclusion tests, with no converse.

## Uniform estimate

For every fixed $\delta>0$ and all sufficiently large $e$, uniformly in
all parameters of (1), no nonzero vector of $\Delta$ lies in the box
of positive radii $L_a,L_b,L_c$ if
$$
 \begin{split}
 L_aL_bL_c&\le M z^{-\delta},\\
 \max(L_a,L_b,L_c,L_aL_b,L_bL_c)&\le z^{1-\delta}.          \tag{4}
 \end{split}
$$
Consequently all three successive sup-norm minima of $\Delta$ and
$\Delta^*$ respectively satisfy
$$
 \lambda_i=M^{1/3}z^{o(1)},\qquad
 \lambda_i^*=M^{-1/3}z^{o(1)}.                               \tag{5}
$$
For $M=z$ and fixed $C>0$, this gives, uniformly in $f,l,s$,
$$
 N(Cz^{-\alpha})=
 \begin{cases}
 1 & \alpha>1/3, \\
 8C^3 z^{1-3\alpha}(1+O(z^{\alpha-1/3+o(1)})) & 0<\alpha<1/3
 \end{cases}                                                 \tag{6}
$$
for sufficiently large $e$. At $\alpha=1/3$ the upper bound is
$z^{o(1)}$. The number of admissible pairs $f,l$ is at most
$(2e+1)^2$, so the upper bounds also control a union of lists, with
at most this factor and no loss at all in the first case.

### Proof of the box bound

Suppose there is a sequence of counterexamples with $e\to\infty$.
Pass to a subsequence fixing the two signs. We use the ordinary
[number-field Subspace Theorem](a2-ray24.md#step-1-passing-to-a-field-of-small-coefficients)
only for fixed forms. In each use the coordinates are rational
integers of height $z^{O(1)}$. If the product of the absolute values of
the forms at infinity and the decimal places is at most $z^{-\eta}$
for fixed $\eta>0$, there is a fixed rational linear relation on an
infinite subsequence. Indeed the other finite coordinate norms are
at most one. Use $\mathbb Q(\sqrt{-31})$ and choose the sign at each
place above $p$ giving the prescribed local root, so the two weights
above $p$ sum to one. A relation over this field splits into rational
relations. Bounded projective height is immediate.

From (1), $f\mid a,b$ and $l\mid c$. Put
$$
 u=a/f,\quad v=b/f,\quad w=c/l,\quad
 D=z^2 l/f,\quad Q=z^4/f,\quad m=M/(fl).
$$
Now $z\le D\le z^3$, $D\mid Q$ and
$$
 248u+sv-Dw\equiv0\pmod Q,\qquad w-Au\equiv0\pmod m,
 \qquad
 |u|\le zL_a/f,\quad |v|\le z^2 L_b/f,\quad |w|\le zL_c/l. \tag{7}
$$
Use the $3n$ integers $(D^i u,D^i v,D^i w)_{0\le i<n}$, with the
coordinate forms at infinity. At the decimal places take the rows
$$
 D^i u,\quad D^i(w-Au),\quad D^i(248u+sv-Dw).
$$
At the last index replace the third row by $D^{n-1}v$. These are
fixed forms since $D^{i+1}w$ is the next block's coordinate. They are
independent by block triangularity. As $D$ is supported on $2,5$,
its powers cancel between the finite and infinite products. The
combined bound is
$$
 \left(\frac{z^4 L_aL_bL_c}{f^2l}\right)^n m^{-n}Q^{-(n-1)}
 =Q\left(\frac{L_aL_bL_c}{M}\right)^n
 \le z^{4-n\delta}.                                        \tag{8}
$$
Choose $n>4/\delta$. We obtain a fixed relation
$$
 P(D)u+R(D)v+S(D)w=0
$$
with integral polynomials, not all zero. Cancel any common power of
the indeterminate.

**If $S(0)=0$**, reduce modulo $D$ and use $248u+sv\equiv0\pmod D$.
Taking the norm of the determinant gives
$$
 D\mid (248^2 R(0)^2+31 P(0)^2)u.
$$
The multiplier is fixed and positive, and $|u|/D\le L_a/(zl)$ tends
to zero. Thus $u=0$. Now $D\mid v$. Put $v'=v/D$. We have
$$
 |v'|\le L_b/l,\qquad |w|\le zL_c/l,\qquad
 sv'-w\equiv0\pmod{z^2/l}.
$$
Apply the same theorem to $(v',w)$ with the finite rows $v',sv'-w$.
The product is at most $L_bL_c/(zl)\le z^{-\delta}$, so a fixed
rational relation holds. Taking the norm of the determinant with
$(s,-1)$ gives a fixed nonzero multiplier of both coordinates divisible
by $z^2/l$. Both coordinates are $o(z^2/l)$ by (4), a contradiction.
This case applies in particular to any relation between $u$ and $v$
alone.

**If $S(0)\ne0$**, eliminate $w$ to get
$$
 (248S(D)+DP(D))u+(sS(D)+DR(D))v\equiv0\pmod Q.
$$
Let $h$ bound the degrees of the two coefficient polynomials. Take
$(D^i u,D^i v)_{0\le i<N}$, using the coordinate forms everywhere
except that at $2,5$ the second row at each $i<N-h$ is replaced by
$D^i$ times this last form. Its coefficient on $D^i v$ is $sS(0)\ne0$.
The product is at most
$$
 \left(\frac{z^3 L_a L_b}{f^2}\right)^N Q^{-(N-h)}
 = Q^h\left(\frac{L_a L_b}{zf}\right)^N\le z^{4h-N\delta}.
$$
For $N>\max(h,4h/\delta)$ we get a relation between $u$ and $v$ alone.
The preceding case finishes the proof.

To deduce (5), take equal radii $M^{1/3}z^{-\eta}$ with arbitrary
small fixed $\eta>0$, then apply Minkowski's second theorem and
integral pairing of opposite minima. For (6), three independent dual
vectors of length $z^{-1/3+o(1)}$ give a fundamental region of the
dual lattice of that order of diameter. One can choose representatives
inside their centred parallelepiped, even if they generate a proper
sublattice. Enlarge and shrink the cube by that diameter and use
$\det\Delta^*=1/z$. The first minimum handles radii below the scale
of the fundamental region.

## Height needed to detect a solution

The [fibre-linear argument](a2-ray24.md#removing-the-dependence-on-the-curve-degree-for-linear-relations-in-the-fibre)
applies directly in the new coordinates. In (8) for an actual solution we have $D=z'^2$ and $(u,v,w)$ is a
nonzero multiple of $(k,8X,Ak+14880z')$ in **both** rows of the shift
table. For such a triple any nonzero relation $(P,R,S)$ as above,
of any degree, has maximum absolute coefficient
$$
 H\ge \sqrt{z'}/2650.                                       \tag{9}
$$
Indeed cancel the common power first. Reducing modulo $z'$ and using
$X\equiv sk\pmod{z'}$ gives
$$
 z'\mid (P(0)+AS(0))^2+31\cdot64 R(0)^2.
$$
If (9) fails, the right side is smaller than $z'$, so
$R(0)=P(0)+AS(0)=0$. Reducing the relation modulo $z'^2$ now gives
$z'\mid14880S(0)$. The assumed bound and $z'\ge1000$ force $S(0)=0$,
contradicting cancellation.

Thus at a solution the first application in (8) suffices if it supplies
a relation below (9). The qualitative theorem has no explicit threshold
for doing this. Neither (6) nor (9) bridges the gap from the
[finite certificate](a2-ray24-gap.md#window-certificate) to all larger
exponents.
