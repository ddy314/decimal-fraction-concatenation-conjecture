# A2 Open Ray: $r = 24$

Following the reduction of two-digit significand second denominators in [a2-special-denominators.md](a2-special-denominators.md), the sole surviving double-minus family in $A_2$ is

$$
b_1 = 1, \qquad a_1 = 2, \qquad b_2 = 24 \cdot 10^{2E-1}, \qquad b_3 = 8 \cdot 10^{3E-1}, \qquad (m_2, m_3) = (2E + 1, 3E), \qquad E \ge 3.
$$

The [interval certificate](a2-ray24-gap.md#window-certificate) excludes $3\le E\le2418705$. For any exponent there are at most two solutions. Each branch has an [exact Euclidean test](#a-single-euclidean-stopping-test-for-the-first-pair) and an independent [shortest-vector test](#one-shortest-vector-obstruction-per-sign-branch) using a modulus proportional to $z^2$. The [six-dimensional reduction](#six-frame) excludes every hyperplane of sufficiently small height by a direct integer inequality. The [exterior-power calculation](a2-ray24-gap.md) reduces the remaining problem to five successive-minima gaps. Applying the stated intermediate height lemma from Sernau's rewrite gives $E<2^{2^{131}}$, still far beyond exhaustive search. The [dual counting test](a2-ray24-returns.md) gives an alternative to bounding all six minima. A solution in the window forces more than $z^{1/80}$ common residues of two explicit maps. The [polynomial avoidance argument](#stop-avoidance) applies even before the last equality at the Euclidean stop. It gives no explicit starting exponent.

The [intersection estimate](a2-ray24-intersection.md) bounds the count in terms of the dimension and height of a rational space. At the exact centre, the [angular determinant](a2-ray24-angular-rank.md) gives an unconditional lower bound $5^{E/2}/2000$ on the largest minor of any three independent angular congruences. For [two congruences](a2-ray24-pencils.md) the case of two distinct rational determinant zeros also has an elementary bound. The [successive minima](a2-ray24-minima.md), [Gaussian coordinates](a2-ray24-angular.md) and [trace projection](a2-ray24-root-projection.md) give additional restrictions, some using Theorem 10.2 of the spectral height preprint. A [rotation of the Gaussian pairs](a2-ray24-rotated-gram.md) gives
an unconditional degree-dependent bound on the height of polynomial
relations modulo the fixed determinant. The [local bounds on this
matrix](a2-ray24-gram-congruences.md) apply to two independent linear
congruences at 5 or a single congruence at 2 under a discriminant
condition. Given a [second equation on the original coordinates](a2-ray24-gram-elimination.md),
one congruence at 5 suffices for an unconditional height bound for
arbitrary discriminant and degree. For one fixed non-trace row at
both primes the [local square test](a2-ray24-gram-local.md)
is periodic and bounds the number of candidate integers independently
of the exponent. At intersection rank two, the
[exceptional graphs](a2-ray24-graph-height.md) have an unconditional
height bound depending on the ideal class of two decimal primes.
The uniform intersection bound
remains open. A [three-dimensional restriction](a2-ray24-diagonal.md)
gives a separate test using one integer. Its box estimate is uniform
over changes of exponent and divisors of the link modulus, with an
ineffective starting exponent. A [block construction](a2-ray24-digit-gap.md)
guarantees 13 independent short polynomial columns. At a solution
their minors have a common exceptional factor of degree at most
five that vanishes at the block radix. With [additional rational
columns](a2-ray24-digit-plane.md), the only possible factor at a
solution is the simple linear factor at that radix. A [four-point
gap](a2-ray24-digit-window.md) limits each interval
$[e,25e/24-9]$ to six solutions in total.
For [three occurrences](a2-ray24-rank-three-height.md#three-exponents)
in one pair of branches there is an unconditional bound for the first
exponent in terms of the two gaps. It comes from a height estimate
for every four-dimensional lift in the intersection count.
Starting with just one point, [rational changes of its Gaussian basis](a2-ray24-digit-single.md)
at three further scales force a large trace error. A construction at
[seven decimal scales](a2-ray24-digit-single-chain.md) gives a lower bound
$10^{E/2-13262}$ on the maximum weighted error. No matching upper
bound at an integer point is known.
At [fourth precision](a2-ray24-fourth-root.md)
a single shortest vector gives a centred residue and a square test.
The residue has size $z^{1-o(1)}$ on every branch, while a solution
requires it below $5\sqrt z/2$. This estimate too is ineffective.
An [all-exponent sieve](a2-ray24-fourth-sieve.md) proves that a
solution forces every nonzero vector to have length above $512z^2$
in that metric. This allows a direct reconstruction by centring
two residues and testing the original box and coprimalities.
In a [ternary lattice of fixed covolume](a2-ray24-compact.md) even
a relaxation that allows the branch offset to vary has at most one
point in the target region per sign branch and odd offset class.
Only one such class is needed for the original problem.
Rotating the scalar $X+sk$ gives a [fixed projective quadric](a2-ray24-compact-direction.md).
On it every additional homogeneous equation at a solution obeys
an unconditional power lower bound for its coefficient height at
fixed degree. There is also a two-exponent bound for all bilinear
forms on the three rotated coordinates.
For angular vectors the [two-logarithm bound](a2-ray24-angular-effective.md)
grows effectively with $E$. A [binary quartic](a2-ray24-angular-thue.md)
removes $E$ from the equation for the Gaussian pair and gives an
unconditional power bound when this quartic splits. In a ball of
radius $z^{0.5005}$ at most [seven angular directions](a2-ray24-angle-directions.md)
split. A bounded list of basis combinations also forces an
irreducible quartic with dihedral Galois group at every solution.
For the resulting family over the direction line, the
[Mordell–Weil group](a2-ray24-angle-joint-rank.md) determines
[all rational sections of the two squares](a2-ray24-angle-joint-sections.md).
The parameter degrees are exactly $6j(j+1)$ for integers $j\ge0$.
Only the initial point and its sign changes give constant sections.
One can choose a [family of directions](a2-ray24-angle-integral-isolation.md)
in which the first square alone forces the original decimal exponent
for all but a small fraction of directions. The second square then
determines the sign of the first root. This isolates the original
exponent and still allows its constant section.
On a [unimodular basis](a2-ray24-angle-basis.md) both sign
changes are excluded on each of the two rows. In the entire
[ball of radius $5^E/20$](a2-ray24-angle-basis-ball.md) at most
one primitive direction up to sign permits the opposite first
root in the second square. [Rational approximation](a2-ray24-angle-basis-height.md)
also restricts the original signs.
A [two-scale estimate](a2-ray24-angle-approx.md) cancels the cubic
correction and separates exceptionally short vectors on each pair
of sign branches. It leaves a possible first exceptional exponent.

The unconditional reductions bound the large-GCD subdomain and give algorithms on each specified curve of genus at most one and on each specified cubic section. In a multiplicative window $\bigl[E_1,\frac{38}{37}E_1-4\bigr]$, candidates on each sign branch lie on a common cubic section. The [joint count on two marked lines](#joint-count) excludes small polynomial relations and gives an algorithm for the entire ray assuming Theorem A of the December 2026 Vojta preprint. The [quartic sieve](#quartic-sieve) excludes the first remaining shape when $\|c\|_\infty\le6$ or $\|c\|_1\le32$ for all exponents. The equations of the full exceptional set have not been computed.

Verification scripts: [cayley_vojta.py](../checks/ray24/cayley_vojta.py), [contact_subspace.py](../checks/ray24/contact_subspace.py), [quaternion_lifts.py](../checks/ray24/quaternion_lifts.py), and [lattice_scan.py](../checks/ray24/lattice_scan.py).

---

## 1. Integer recovery, first-pair tests and the finite certificate

Write $z = 10^E$, $M = (12/5) z^2$, $b = (4/5) z^3$, $q = 3 b$, and denote the second and third numerators by $N$ and $a$. The double-minus gap forces $v_2(H - 3 a) = 2E - 1$ and $v_5(H - 3 a) = 2E$, so $H - 3 a = (z^2 / 2) k$ with $`k \in \mathbb{Z}_{>0}`$ and $\gcd(k, 10) = 1$. Substituting into the word and sphere equations gives the equivalent two-variable integer system ([A2-G16](a2-special-denominators.md#a2-g16)):

$$
P(N, k, z) := 31 N^2 - 60 z N k + \left(1 + \frac{31}{4} z^2\right) k^2 - 120 z^3 k + \frac{17856}{25} z^4 = 0,
$$

$$
L := 120 z^3 + 60 N z - \left(1 + \frac{31}{2} z^2\right) k = 93 a, \qquad \gcd(N, 30) = \gcd(k, 310) = 1,
$$

$$
\frac{24}{25} z^2 < N < z^2, \qquad 5 z < k < \frac{174}{31} z, \qquad z^3 \le a < \frac{21}{20} z^3.
$$

Because $N^2 + (24 z^2 / 5)^2$ has coprime summands on the right-hand side of the sphere equation, every prime factor of $k$ satisfies $p \equiv 1 \pmod{4}$. Putting $X = 31 N - 30 z k$, $a_0 = 2639/4$, $b_0 = 3720$, $c_0 = (744/5)^2$, $d = a_0 z^2 - 31$, $J = b_0 z^3$, and $c = c_0 z^4$ transforms the quadratic into

$$
X^2 = d k^2 + J k - c \qquad \bigl(5 z < k < 6 z,\quad -139 z^2 < X < -119 z^2\bigr).
$$

Setting $S_E = 816 \cdot 100^E - 31$, $\Delta = 2639 z^2 - 124$, $Y = \Delta k + 7440 z^3$, and $V = (2976/5) z^2$ produces the sum-of-squares identity

$$
Y^2 + (50 z X)^2 = S_E \bigl(V^2 + (4 X)^2\bigr), \qquad \Delta_{\mathrm{dec}} = \left(\frac{4}{5} z^4\right)^2 S_E.
$$

Consequently:
1. **Rational arc and local equivalence.** For every $E \ge 3$, the strict open real arc centered near $N / z^2 = 49/50$ admits a rational solution if and only if $S_E$ is a sum of two rational squares, if and only if $v_p(S_E) \equiv 0 \pmod{2}$ for all primes $p \equiv 3 \pmod{4}$, if and only if the system (with coprimality) is solvable in $`\mathbb{Z}_p`$ for every prime $p$.
2. **Four infinite arithmetic progressions excluded.** Whenever a prime $p \equiv 3 \pmod{4}$ satisfies $E \equiv r_p \pmod{d_p}$ and $`E \not\equiv r_{p^2} \pmod{d_{p^2}}`$, we get $v_p(S_E) = 1$, closing four infinite residue families: $`(p; d_p, r_p; d_{p^2}, r_{p^2}) = (19; 9, 6; 171, 96)`$, $(71; 35, 9; 2485, 1549)$, $(79; 13, 9; 1027, 815)$, and $(139; 23, 5; 3197, 189)$.
3. **Exhaustive closure of $3 \le E \le 200000$.** While $`S_{13} = 83674539967313^2 + 273127390353400^2`$ passes all local norm and real-arc checks (admitting rational parameter witnesses such as $t = -4/9$), all integer solutions on $3 \le E \le 12$ are eliminated by odd-prime trial division and window search, and all $13 \le E \le 200000$ are eliminated unconditionally by the lattice scan below.

---

<a id="a2-f13"></a>
## A2-F13. Truncated Fixed-Square-Root Lattice Certificate Through $E = 200000$

Dependencies: [A2-G14](a2-special-denominators.md#a2-g14), [A2-G15](a2-special-denominators.md#a2-g15), [A2-G16](a2-special-denominators.md#a2-g16).

Verification script: [lattice_scan.py](../checks/ray24/lattice_scan.py) wrapping [lattice_scan.cpp](../checks/ray24/lattice_scan.cpp) (UBSan + `-DVERIFY_SLOPE` on $13 \le E \le 2000$ and the $E = 1285$ boundary, and `--full` across $13 \le E \le 200000$).

This finite certificate establishes that the surviving $r = 24$ ray ($b_1 = 1$, $a_1 = 2$, $b_2 = 24 \cdot 10^{2E-1}$, $b_3 = 8 \cdot 10^{3E-1}$) has zero solutions across all $199{,}988$ exponents $13 \le E \le 200000$, pushing the open region to $E \ge 200001$.

### Shared Truncated Square Root and Lattice Box Coverage

Fix one truncated square root $s$ of $-31$ modulo $10^{3E + e_0}$ ($e_0 \ge 0$, $E \ge e_0 + 7$) simultaneously at $2$ and $5$, and set $D = 2639(z^2 / 8) k + 1860 z^3$. From

$$
\left(s k + \frac{D}{s}\right)^2 = d k^2 + 3720 z^3 k - \frac{D^2}{31},
$$

the right-hand side of the [A2-G16](a2-special-denominators.md#a2-g16) quadratic matches $X^2$ modulo $2^{4E-6}$ and $5^{4E-2}$. Because odd roots agree modulo $2$ and differ by $2 \pmod{4}$, any integer $X$ satisfies the congruence

$$
X \equiv \left(s + 2639 \frac{z^2}{8} s^{-1}\right) k + 1860 z^3 s^{-1} \pmod{M}, \qquad M = 10^{3E + e_0},
$$

for one of the $4$ sign choices at $2$ and $5$, preserving $2$-adic depth at least $4E - 7$ and $5$-adic depth $4E - 2$ (with $E \ge e_0 + 7$ guaranteeing $3E + e_0 \le 4E - 7 \le 4E - 2$). Sign flips produce paired opposite slopes and shifted boxes, so a single Newton lift and CRT inversion at $`E_{\max}`$ reuses truncated powers downwards along `RootSequence` without per-exponent inversion.

Dividing slope and intercept modulo $M$ by $z$ writes $r = z a + r_a$, $c = z b + r_b$ ($0 \le r_a, r_b < z$) and $X = \pm\bigl(z(y + b) + r_a k + r_b\bigr)$. On the $2$-dimensional lattice generated by $(1, a)$ and $(0, M/z)$ modulo $M/z = 10^{2E + e_0}$, the box $5 z < k < 6 z$, $-139 z^2 < X < -119 z^2$, and $0 \le r_a k + r_b < 6 z^2 + z$ enlarges conservatively to the integer rectangle

$$
5 z \le k \le 6 z, \qquad
\begin{cases}
-145 z - 1 - b \le y \le -119 z - b & (\text{plus sign}), \\
113 z - 1 - b \le y \le 139 z - b & (\text{minus sign}).
\end{cases}
$$

Using GMP arithmetic, `euclid_batch`, and $2$-dimensional Gauss reduction, all coprime lattice points $(k, y)$ in the reduced parallelogram bounding this rectangle are enumerated via exact determinant inverse bounds and verified against $X^2 = d k^2 + 3720 z^3 k - (744 z^2 / 5)^2$, integrality of $N, a$, coprimality, and all digit windows.

### Self-Certified Norm Sieve and Independent Cross-Checks

For any $E$ in range, whenever a prime $p \le 300000$ ($p \equiv 3 \pmod{4}$) divides $S_E$ to exact power $1$ ($v_p(S_E) = 1$), [A2-G15](a2-special-denominators.md#a2-g15) eliminates $E$. The C++ verifier independently re-checks primality of $p$ by trial division and computes $v_p(S_E) = 1$ via $128$-bit modular exponentiation; all uneliminated exponents undergo the full lattice scan.

At the boundary $E = 1285$, `extra = 0` (modulo $z^3$) still leaves $38$ coarse box points (relaxed points satisfying $N, L/93$, and real windows while missing $1$ valuation layer at $2$ or $5$), whereas `extra >= 4` drops the count to $0$. Moreover:
- `lattice_scan.py` under UBSan and `-DVERIFY_SLOPE` checks $13 \le E \le 18$ (`extra = 6`) and $19 \le E \le 2000$ (`extra = 12`), matching independent high-precision checks at $E \in \lbrace 13, 26, 1000 \rbrace$;
- positive definite $`B_{377}`$ Gram matrices in [quaternion_lifts.py](../checks/ray24/quaternion_lifts.py) independently confirm zero solutions on $3 \le E \le 100$;
- `--full` and partitioned scans cover all $13 \le E \le 200000$ with zero primitive lattice candidates.

**Supplementary finite check.** The same C++ scanner compiled with `-DVERIFY_SLOPE` on $200001\le E\le200008$ at precision $3E+12$ returned four norm obstructions, zero primitive lattice points on the remaining fibres, and zero original solutions. The four witness pairs $(E,p)$ were $(200001,79),(200004,19),(200005,683),(200007,67)$. For $E=200009$, one has $816\cdot100^E-31\equiv33\cdot311\pmod{311^2}$. Since $311$ is prime and $311\equiv3\pmod4$, this also excludes that exponent.

### Four local sign choices

For every $E\ge3$, each choice of the two local signs at $2$ and $5$ admits at most one pair $(k,X)$ in the stated box. Put $C=744z^2/5$, $h=25z/2$, $Y_0=dk+hC$, and $m=(C/3)^2/2=(30752/25)z^4$. Completing the square gives $Y_0^2-dX^2=C^2S_E$.

The unit $d$ has square roots at $2,5,31$: it is $1\bmod8$, $4\bmod5$, and $z^2\bmod31$, respectively. At $5$ and $31$, $X$ and $Y_0$ are units, so precisely one factor $Y_0\pm\sqrt d\,X$ is divisible by the prime and absorbs the whole valuation of $C^2$. At $31$ the sign is fixed since $X\equiv zk$ and $Y_0\equiv z^2k\pmod{31}$. At $2$ both factors are even and their difference has valuation one, so one factor absorbs at least $2v_2(C)-1$. Thus for each of the four sign choices there is a unit $r\bmod m$, with $r^2\equiv d\pmod m$, such that every candidate on that branch satisfies $rX\equiv dk+hC\pmod m$.

For two pairs on the same branch, subtraction and squaring give $m\mid(\Delta X)^2-d(\Delta k)^2$. The box gives $|\Delta X|<20z^2$, $|\Delta k|<z$, so this multiple lies strictly between $-660z^4$ and $400z^4$. It is zero, and $d\equiv8\pmod{13}$ is a nonsquare. Hence both differences vanish. This leaves the existence of the first pair on any branch open.

---

### A single Euclidean stopping test for the first pair

Fix $E\ge3$. Put $D=20z^3$, $h=25z/2$ and $B=h^2$. For each of the four sign choices take $r\bmod D$ satisfying $r^2\equiv d\pmod{2D}$, and compute

$$
0\le t<D,\qquad 31t\equiv r+30z\pmod D,\qquad
125t=16zA+e,\quad 0\le e<16z.
$$

Here $r$ is determined by its residues modulo $4$ and $5$. Indeed $d\equiv1\pmod8$ and $d\equiv4\pmod5$. The roots at $5$ are simple. For odd $u,v$, one of $u-v,u+v$ has $2$-adic valuation exactly one. Consequently the two dyadic signs modulo $D$ are distinguished by reduction modulo $4$, using the extra bit in $2D$.

Run Euclid on $(B,A)$ until the first remainder $R<h$, tracking coefficients of $A$ starting at $0,1$. Discard the branch if the coefficient at the stop is nonpositive. Otherwise call it $k$ and the preceding coefficient $-k_-$. The only possible numerator is

$$
N=\frac{16zR+ek}{125}.
$$

Check integrality, the three windows, $93\mid L$ and the coprimalities of Section 1. On passing these checks, **the branch has a solution if and only if**

$$
\boxed{R+9k_-=jk\quad\text{for some }j\in\{1,\ldots,10\}.}
$$

**Why this step is forced.** In $31P=X^2-dk^2-3720z^3k+C^2$, both trailing terms are multiples of $2D$. Since $k$ is a unit modulo $D$, every solution has $N\equiv tk\pmod D$ on one branch. Conversely this congruence implies $2D\mid P$. Put $u=(tk-N)/D$. Reduction of $P$ at any common prime of $N,k$ shows $\gcd(N,k)=1$, so $\gcd(u,k)=1$. The transformed remainder satisfies

$$
Y=Ak-Bu=\frac{125N-ek}{16z},\qquad
(7.5-174/31)z<Y<125z/16<h.
$$

Let $a\ge h>b\ge0$ be the consecutive remainders at the stop, with signed coefficients $c,d'$ of $A$. The vectors $(c,a),(d',b)$ form a basis of the lattice $w\equiv Av\pmod B$ in coordinates $(v,w)$, with $cd'\le0$ and determinant of absolute value $B$. A combination with $|w|<h$ using the first vector must use the second with opposite sign, giving $|v|\ge|d'|$. Thus $|d'|\le k$ is necessary. The determinant of $(k,Y)$ and $(d',b)$ is divisible by $B$ and has absolute value at most $2kh<B$. Hence the vectors agree up to sign by primitivity in the lattice, and $Y>0$ forces them to coincide.

**Why one divisibility suffices.** At a surviving stop $Rk_-\equiv B\pmod k$ by the determinant and $R\equiv-Bu\pmod k$, hence $uk_-\equiv-1\pmod k$. Now

$$
P\equiv31\left(N^2+\frac{576}{25}z^4\right)
\equiv\frac{31\cdot64z^4}{25}(Bu^2+9)\pmod k.
$$

All outside factors are units. Multiplication by $-k_-$ gives $k\mid P$ exactly when $k\mid R+9k_-$. Since $0<R/k<125/80$ and $0\le k_-<k$, this gives the ten possible integers above. Also $\gcd(2D,k)=1$. On the original box $|P|<50z^4<2Dk$, by checking the two extreme corners of $P/z^4$, which decreases in both $N/z^2$ and $k/z$. Thus $2Dk\mid P$ forces $P=0$, giving the original solution by [A2-G16](a2-special-denominators.md#a2-g16).

### Reconstruction at quadratic precision by a reduced Gaussian basis

A second test uses only roots modulo $w=24z^2/5$. Take the eight residues $t_0\bmod w$ satisfying

$$
(31t_0-30z)^2\equiv d\pmod{2w}.
$$

They correspond to the four signs at $2,5$ and two signs at $3$, since $d\equiv1\pmod3$. In the lattice $\Lambda=\{(x,y)\in\mathbb Z^2:y\equiv t_0 x\pmod w\}$ take a shortest nonzero vector $(a,c)$ and a shortest vector $(b,f)$ independent of it for the metric $z^2x^2+y^2$. Use a Gauss-reduced basis of $(1,t_0),(0,w)$. Set

$$
k=a^2+b^2,\qquad N=ac+bf,\qquad M=c^2+f^2.
$$

After the original window, integrality and coprimality checks, the only equality to test is

$$
\boxed{\frac{31M-60zN+(1+31z^2/4)k}{w}=25z.}
$$

The numerator is divisible by $w$ by the root congruence. For any basis $kM-N^2=w^2$, so multiplying the equality by $kw$ gives precisely $P=0$.

For necessity, $P=0$ gives $k\mid N^2+w^2$ and $\gcd(k,w)=1$ (modulo $3$, $P\equiv N^2-k^2$). Since $2w$ divides both $3720z^3$ and $C^2$, $t_0=N/k\bmod w$ is among the eight roots. The Gaussian integers $N\pm iw$ are coprime away from $2$ by $\gcd(N,w)=1$. Thus there is an $a+ib$ of norm $k$ such that $(N+iw)(a+ib)/k=c+if$ is integral. Now $af-bc=w$ and $(a,c),(b,f)$ form a basis of $\Lambda$.

For this basis let $G$ be the Gram matrix in the stated metric divided by $zw$. Then $\det G=1$ and, writing $x=k/z$ and $n=N/z^2$,

$$
\operatorname{tr}G=\frac5{24}\left(x+\frac{n^2+(24/5)^2}{x}\right)<\frac{25}{12}.
$$

Indeed set $n=1$ and bound the convex function by its endpoint values $613/300$ and $1334461/647280$ at $5,174/31$. Both eigenvalues lie strictly between $3/4$ and $4/3$. The two basis vectors therefore have normalized squared lengths below $4/3$. Every other nonzero vector apart from their negatives has normalized squared length above $3/2$ since its integer coordinate vector has squared length at least two. This forces the two directions selected by reduction. Signs and interchange of the columns preserve $k,N,M$.

### Opposite sign branches cannot both contain a solution

For each exponent there are **at most two solutions**. First sharpen the window to $5.39<k/z<5.49$. The decreasing polynomial $P/z^4$ at $(n,x)=(1,5.39)$ exceeds $0.19$. For $x\ge5.49$, $L\ge93z^3$ gives $n\ge(15.5x-27)/60\ge0.96825$, where $P/z^4$ is already below $-0.85$ at $x=5.49$.

Suppose two solutions use opposite signs at both primes. Put $U=X_1k_2+X_2k_1$, $V=X_1k_2-X_2k_1$, $p=k_1k_2$, $q=k_1+k_2$. Then $D\mid U$ and the sharpened window gives $70<-U/D<75$. Subtraction gives

$$
UV=(k_2-k_1)(3720z^3p-C^2q).
$$

Both $k_i$ are $1\bmod4$ by the primitive sum of squares in [A2-G15](a2-special-denominators.md#a2-g15). Also $v_2(V)=1$ since $V=U-2X_2k_1$. The parenthesis has valuations $3E+3$ at $2$ and $1$ at $3$, since $k_i$ are units at both primes. Thus $4\mid U/D$ and necessarily $U=-72D=-1440z^3$. The same identity now gives $v_2(k_2-k_1)=3$ and $3\mid k_2-k_1$.

A common prime of $k_1,k_2$ would divide $1440z^3$, so they are coprime. Modulo $k_1$, squaring $U$ gives $1440^2z^6\equiv-C^2k_2^2$. Since $1440z^3/C=300z/31$, and symmetrically modulo $k_2$, we obtain

$$
p\mid 961(k_1-k_2)^2+90000z^2.
$$

The quotient is divisible by $24^2=576$ since $24\mid k_1-k_2$ and $\gcd(p,6)=1$. Yet it lies strictly between $90000/5.49^2>2880$ and $(90000+961/100)/5.39^2<3456$, consecutive multiples of $576$. This rules out each opposite pair. Combined with uniqueness at the Euclidean stop it proves the bound.

---

### One shortest-vector obstruction per sign branch

The extra choice at $3$ can be removed. Put $m=w/3=8z^2/5$. For each of the **four** residues $t_0\bmod m$ with $(31t_0-30z)^2\equiv d\pmod{2m}$, use the lattice and squared length

$$
\Lambda_0=\{(x,y)\in\mathbb Z^2:y\equiv t_0x\pmod m\},\qquad
\Phi(x,y)=\frac{x^2}{K}+\frac{K}{w^2}(y-\theta x)^2,\quad
K=\frac{136}{25}z,\quad \theta=\frac9{50}z.
$$

Take a shortest nonzero vector $u$ and a shortest independent vector $v$ in this metric. Negate $v$ if necessary to make their inner product nonnegative. The following rule is necessary for a first solution. All interval endpoints are exact.

| $9\Phi(u)$ | Columns of the only possible Gaussian basis $Q$ up to signs and order |
|---|---|
| $(0.988,1.012)$ | $3u,\ v$ |
| $(1.976,2.024)$ | $u+v,\ 2u-v$ |
| All other values | Branch excluded |

For either surviving row, read $k,N,M$ from $QQ^{\mathsf T}=\left(\begin{smallmatrix}k&N\\N&M\end{smallmatrix}\right)$. The original windows and coprimalities together with $31M-60zN+(1+31z^2/4)k=120z^3$ are sufficient by $\lvert\det Q\rvert=3m=w$.

**Proof.** A genuine solution gives the basis $Q$ constructed above, spanning an index-three sublattice of $\Lambda_0$. Its Gram matrix $G$ in $\Phi$ has determinant one. Writing $x=k/z$, $n=N/z^2$,

$$
\operatorname{tr}G-2
=\frac{(x-5.44)^2}{5.44x}
 +\frac{5.44}{x}\frac{(n-0.18x)^2}{4.8^2}
<\frac1{8000}.
$$

The expression is convex in each variable separately. The four corner values on $[5.39,5.49]\times[0.96,1]$ are below $1/8000$. Thus the eigenvalues of $G$ lie in $(0.988,1.012)$, since $2+1/8000<1.012+1/1.012$ and $1/1.012>0.988$.

In coordinates of $Q$, the larger lattice is $\mathbb Z^2+\mathbb Z e/3$ for a nonzero class $e\bmod3$. After signed permutation there are just two cases.

* For $e=(1,0)$, the shortest direction is $(1,0)/3$. The shortest independent direction is $(0,1)$, as any alternative has ordinary squared length at least $10/9$ and $0.988\cdot10/9>1.012$.
* For $e=(1,1)$, the shortest direction is $(1,1)/3$. The next independent vectors have ordinary squared length $5/9$, represented by $(2,-1)/3$ and $(-1,2)/3$ up to sign. All further choices have squared length at least $8/9$. These gaps persist under $G$. With the shortest vector oriented as above, each displayed representative has positive inner product with it, since $1-0.012\sqrt{10}>0$. Addition and subtraction as in the table recover the two axes.

Thus both intervals and both reconstruction rules hold for every $E\ge3$. For an exact check, Gauss reduction can use the ordinary squared norm of $(6000zx,136(50y-9zx))$ divided by $136\cdot62500w^2/z$. On $3\le E\le2000$ without a prime sieve, $7806$ of $7992$ branches miss both intervals, $69$ fall in the first and $117$ in the second. Only the first case at $E=877$, $r\equiv1\bmod4$, $r\equiv3\bmod5$ survives the sharpened $k$ and original $N$ windows. It has $k\equiv8101$, $N\equiv4923\pmod{10000}$ and $L\equiv60\pmod{93}$, excluding it.

---

<a id="first-pair-certificate"></a>
### Finite first-pair certificate through $E=225000$

The [interval method](a2-ray24-gap.md#window-certificate) now extends this range through $E=2418705$. The following is the original check by individual exponents.

For $200010\le E\le220000$, the [first-pair verifier](../checks/ray24/first_pair.py) excludes $11203$ exponents by independently checking a prime $p\le300000$, $p\equiv3\bmod4$, with $v_p(S_E)=1$. The other $8788$ exponents give $35152$ sign tests. Only $24$ reconstructed pairs meet the original two inequalities for $k,N$. None passes all the coprimality, $93\mid L$ and third-block window checks. For $220001\le E\le225000$ there are $2818$ norm obstructions and $2182$ remaining exponents. Of the $8728$ sign tests, seven enter the two-variable box and none survives the other checks. Together with A2-F13 and the supplementary check through $200009$, this closes the interval $3\le E\le225000$.

For reproducibility the implementation uses a smaller modulus for the Euclidean step. Write $3t=zA'+e'$ with $0\le e'<z$. The same integer $u=(tk-N)/D$ satisfies

$$
Y'=A'k-60z^2u=(3N-e'k)/z,\qquad |Y'|<3z.
$$

Use the first remainder below $3z$ for $(60z^2,A')$ and choose the sign giving positive denominator. The same determinant proof works with $2(6z)(3z)<60z^2$. Recover $N=(zY'+e'k)/3$. For primitive candidates, the final test uses $k_-=-u^{-1}\bmod k$ from the original stopping test. The full run used PARI half-GCD through the optional cypari2 package to accelerate Euclidean division. The verifier checks both basis congruences, the determinant and the coefficient signs, so correctness uses only integer equalities and inequalities.

For the root lift take $s^2\equiv-31\pmod{2D}$ and $r=s+(z^2/8)c$ with $c\equiv-2639s/31\pmod{160z}$. Expansion gives $r^2\equiv d\pmod{2D}$ for $E\ge9$. Each tested exponent is checked for this equality and for all four sign residues. For $E\ge225001$ it remains to exclude the Euclidean equality or, equivalently, the reduced-basis trace on every admissible branch.

---

## 2. Effective Subdomains, Low-Genus Curves, and Elementary Determinant Degeneration

<a id="a2-g24"></a>
## A2-G24. Effective Subdomains, Uniform Multiplicity Bound, and Siegel-Free Cubic Subspace Filtering

Dependencies: [A2-G15](a2-special-denominators.md#a2-g15), [A2-G16](a2-special-denominators.md#a2-g16), [A2-G19](a2-special-denominators.md#a2-g19), [A2-G20](a2-special-denominators.md#a2-g20), [A2-G22](#a2-g22), [A2-G23](#a2-g23); external inputs [Calegari–Dimitrov–Tang Theorem 1.1](https://arxiv.org/abs/2510.04156), [Bérczes–Evertse–Győry Theorem 2.2](https://arxiv.org/pdf/1301.7168), and the [p-adic Subspace Theorem](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf).

Verification script: [contact_subspace.py](../checks/ray24/contact_subspace.py) (verifying $19$-dimensional filtration dimensions, $F_6/F_7$ identities, deletion weight surpluses, higher-degree savings, and short-vector bounds).

Write $z = 10^E$ ($E \ge 3$), $C_z = 62 - (2639/4) z^2$, $T = C_z k - 3720 z^3$, and $q = \gcd(X, T) > 0$. Across all $r = 24$ integer candidates:

1. **Effective closure of the large-GCD subdomain.** Combining the [A2-G22](#a2-g22) height identity with [Calegari–Dimitrov–Tang Theorem 1.1](https://arxiv.org/abs/2510.04156) yields computable constants $C, \varepsilon > 0$ such that every sufficiently large $E$ satisfies $E \le C(1 + h(\rho))$ and $q < z^{1 - \varepsilon}$, effectively closing every unbounded family with $q \ge z^{1 - \varepsilon}$. (Conversely, pigeonhole counting of $`\mathcal{O}_K`$-integers of size $O(z)$ yields $\asymp z$ small-GCD pseudo-points per $E$, blocking linear-form methods alone at small $q$.)
2. **Uniform single-exponent multiplicity bound.** At most two pairs survive at any fixed $E$ by the [opposite-sign argument](#opposite-sign-branches-cannot-both-contain-a-solution). The following difference estimate also bounds the minimum of each congruence lattice.
3. **Siegel-free cubic subspace descent and effective closure of explicit relations.** On the $19$-dimensional cubic quotient space $V$ of [A2-G19](a2-special-denominators.md#a2-g19), the generic contact filtration and double-branch polygon force $`R_{\infty} \ge R_p`$ on every possible annihilating subspace, terminating Subspace descent in at most $5$ proper steps without invoking Siegel's theorem; furthermore, any explicitly given $F_6$ cubic or $F_7$ conic relation admits an effective exponent upper bound.

---

### Moving-Coset Bound and the Small $q$ Pigeonhole Obstruction

With $\rho = \xi / \bar{\xi}$ and $`\gamma = (\pi_2 / \bar{\pi}_2)^{m_2} (\pi_5 / \bar{\pi}_5)^{m_5}`$ as in [A2-G22](#a2-g22), splitting of $2$ and $5$ in $K = \mathbb{Q}(\sqrt{-31})$ gives $h(\gamma) = \frac{3}{2}(m_2 \log 2 + m_5 \log 5) = 2 \log z + O(1)$. At $\infty$, $\lvert 1 - \rho \gamma \rvert \asymp z^{-1}$, so $\lvert 1 - \rho \gamma \rvert \le H(\gamma)^{-1/3}$ holds for sufficiently large $E$. Applying [Calegari–Dimitrov–Tang Theorem 1.1](https://arxiv.org/abs/2510.04156) across all four sign choices of $2$- and $5$-adic primes yields a common effective constant $C$ such that

$$
\boxed{E \le C\bigl(1 + h(\rho)\bigr), \qquad h(\rho) = \log z - \log q + O(1).}
$$

Hence $q < z^{1 - \varepsilon}$ for an effective constant $\varepsilon > 0$.

Conversely, inside $`\mathcal{O}_K = \mathbb{Z}[(1 + \sqrt{-31})/2]`$, a disk of radius $C_0 z$ contains $\asymp z^2$ lattice integers $\xi$, producing $\asymp z^2$ angles $\xi / \bar{\xi}$ on the unit circle. Partitioning the unit circle into $\asymp z$ arcs of length $z^{-1}$, the pigeonhole principle produces $\asymp z$ lattice elements $\xi$ per exponent $E$ with $q = O(1)$ and $\lvert \gamma(\xi / \bar{\xi}) - 1 \rvert \le z^{-1}$. Thus linear forms and moving-coset bounds alone cannot exclude small $q$ points without using $X^2 = F$.

---

### Uniform Single-Exponent Multiplicity Bound

Fix any $E \ge 3$ and one of the eight square roots $r$ modulo $M = z^4 / 25$. Two lattice solutions $(k, X)$ and $(k', X')$ inside the box $5 z < k < 6 z$, $-139 z^2 < X < -119 z^2$ satisfying $X \equiv r k + c_r \pmod{M}$ have difference $(k_1, X_1) = (k - k', X - X')$ obeying $X_1 \equiv r k_1 \pmod{M}$. If $\lvert k_1 \rvert < z / 150$ and $\lvert X_1 \rvert < z^2 / 10$, then using $0 < d = 2639 z^2 / 4 - 31 < 660 z^2$,

$$
\lvert X_1^2 - d k_1^2 \rvert < \left(\frac{1}{100} + \frac{660}{22500}\right) z^4 = \frac{59}{1500} z^4 < \frac{z^4}{25} = M,
$$

forcing $X_1^2 = d k_1^2$. Since $d \equiv -31 \equiv 8 \pmod{13}$ is never a square modulo $13$, we get $k_1 = X_1 = 0$. Covering the $z \times 20 z^2$ rectangle by cells of size $(z/150) \times (z^2/10)$ bounds solutions on each congruence at $150 \cdot 200$, capping total solutions at a given $E$ uniformly at $O(1)$.

---

### $19$-Dimensional Cubic Quotient Filtration, Termination, and Explicit $F_6, F_7$ Effective Bounds

Using homogeneous coordinates $(X, k, z^2 k, z^3)$, set $(u, w, t) = (X/k, z^2, z^3/k)$ and $q = u^2 + 31 - A w - B t$, so $w q + c t^2 = 0$. Every element of the $19$-dimensional cubic quotient space $V$ writes uniquely as

$$
A_0(w, t) + u B_0(w, t) + q(c_0 + c_1 t + c_2 u), \qquad \deg A_0 \le 3, \quad \deg B_0 \le 2.
$$

Ordering by formal $z$-valuation $j$ along the positive branch $u = s + O(z^2)$, the annihilating subspaces $F_j \subset V$ have graded drops of dimensions $2, 2, 2, 4, 2, 3, 2, 1, 1$ at orders $0, 2, 3, 4, 5, 6, 7, 8, 9$ respectively. Let $A_W \subset V$ be the annihilator of any nonzero subspace $W \subset V^{\ast}$ supporting infinitely many solutions. Compactness at $p \in \lbrace 2, 5 \rbrace$ gives $A_W \subset F_4$, $A_W \cap F_5 = A_W \cap F_6$, and $A_W \cap F_8 = 0$, with graded dimensions at orders $4, 6, 7$ satisfying $n_4 \le 2$, $n_6 \le 1$, $n_7 \le 1$ (so $\dim A_W \le 4$).

With infinity weights $(2, 1, 3, 3)$ deleting $w u^2$ (sum $128$) and $p$-adic weights $(4, 0, 2, 3)$ on $(u', v, w, t)$ deleting $v t^2$ (sum $129$), the greedy deleted weight sums $`R_{\infty}`$ and $R_p$ satisfy:
- for $n_4 \le 1$: $`R_{\infty} \ge 6 n_4 + 9(n_6 + n_7) \ge R_p`$;
- for $n_4 = 2$ and $n_6 + n_7 = 0$ (highest weight $M \in \lbrace 6, 7, 8, 9 \rbrace$ in $A_W$): $`R_{\infty} \ge M + 6`$, while the [A2-G23](#a2-g23) polygon $`3 v_{\pm}(g) + v_{\mp}(g) \le 4 M`$ with $`v_{\mp}(g) \ge 4`$ caps the local deleted weights at $\lfloor (4M - 4)/3 \rfloor \le M + 1$, giving $`R_p \le M + 5 < R_{\infty}`$;
- for remaining $n_4 = 2$ cases: $`R_{\infty} \ge 12 + 9(n_6 + n_7) \ge 14 + 6 n_6 + 7 n_7 \ge R_p`$.

Thus every quotient $V / A_W$ retains product $O(z^{-1})$, terminating Subspace descent in at most $5$ proper steps without Siegel's theorem. Moreover, in degree $d$, deleting $w u^2$-divisible vs. $v t^2$-divisible monomials maintains total weight gap $`W_{\infty}(d) - W_p(d) = -\binom{d}{3}`$.

Furthermore, any explicitly known $F_7$ relation $\alpha z^2 + \beta z k + \gamma k^2 = \delta c$ (via $S$-unit equations for $(2 \gamma k + \beta z)^2 - (\beta^2 - 4 \alpha \gamma) z^2 = 4 \gamma \delta c$, or line substitution $k = m z + b$ into $X^2 = F(z)$ via [Bérczes–Evertse–Győry](https://arxiv.org/pdf/1301.7168) and [Calegari–Dimitrov–Tang](https://arxiv.org/abs/2510.04156)) or $F_6$ relation $h X + P_3(z, k) + L_1(z, k) = 0$ (writing $x = k/z, Y = z^2$ to reduce to $V^2 = \Delta(x)$ sorted by squarefree degree of $\Delta$) yields an explicit upper bound on $E$.

---

### Any Explicitly Given Non-Vanishing Cubic Relation Is Effectively Solvable

**Theorem.** Put $\mathbf{v} = (X, k, z^2 k, z^3)$. Given any rational homogeneous cubic $G$ not identically zero on $X^2 = F(z, k)$, all $r = 24$ solutions satisfying $G(\mathbf{v}) = 0$—including a computable bound on $E$—can be found algorithmically.

**Step 1 (Eliminating $X$).** Put $D(z, k) = (a_0 z^2 - 31) k^2 + b_0 z^3 k - c_0 z^4$. Reducing $G(\mathbf{v}) \equiv U(z, k) + X V(z, k) \pmod{X^2 - D}$ and dividing out the highest common power $z^j$ leaves $\deg_k U \le 3$, $\deg_k V \le 2$, with $R = U^2 - D V^2 \neq 0$, since $D$ has nonzero $k$-discriminant over $\mathbb{Q}(z)$. Since $(z, k, X) \mapsto (-z, -k, -X)$ negates $\mathbf{v}$, $R(-z, -k) = R(z, k)$ and $U(0, k)$ and $k V(0, k)$ have identical parity. Because

$$
R(0, k) = U(0, k)^2 + 31\bigl(k V(0, k)\bigr)^2 \neq 0,
$$

if both polynomials are odd then the right-hand side has degree at most $6$ and factor $k^2$, while if both are even their degrees are at most $2$; in both cases $R(0, k)$ has at most $4$ nonzero roots counted with multiplicity.

**Step 2 (Components through $O = [0 : 0 : 1]$ or $I = [0 : 1 : 0]$ in $`\mathbb{P}^2_{[z : k : t]}`$).** Coordinate lines $z k t = 0$ carry no solutions. For any irreducible component of $R = 0$ passing through $B \in \lbrace O, I \rbrace$, construct by Riemann–Roch on its smooth projective normalization a nonconstant rational function $f$ whose poles lie strictly over $B$. Taking two affine coordinate charts at $B$ — $(z, k)$ at $O$ and $(z, t)$ at $I$ — the function $f$ satisfies explicit monic polynomials over the regular rings of both charts. Since at least one chart coordinate is an $S$-integer at infinity ($k/z, 1/z$ bounded) and at every finite prime ($t = 1$ at $I$, or one of $z, k$ a unit at $O$), root bounds give an explicit bound on $\lvert f \rvert$ and the fixed denominator of $f$, allowing finite fiber enumeration; singularities and $\mathbb{Q}$-irreducible but geometrically reducible components are handled by direct intersection.

**Step 3 (Remaining components have total degree $\le 4$).** Let $H(z, k)$ be the product of all remaining distinct $\mathbb{Q}$-irreducible factors avoiding both $O$ and $I$. Then $H(0, 0) \neq 0$ and $\deg H = \deg_k H(0, k) \le 4$ since $H(0, k) \mid R(0, k)$. Symmetry under $(z, k) \mapsto (-z, -k)$ gives

$$
H = h_4(z, k) + h_2(z, k) + h_0, \qquad h_0 \neq 0,
$$

with $h_i$ homogeneous of degree $i$. Putting $x = k/z$ and $y = z^{-2}$ produces $h_0 y^2 + h_2(1, x) y + h_4(1, x) = 0$ ($x \in \mathbb{Z}[1/10]$, $y \in \mathbb{Z}[1/10]^{\times}$) whose discriminant $h_2(1, x)^2 - 4 h_0 h_4(1, x)$ has degree at most $4$, so each geometrically irreducible component has normalization genus at most $1$.

**Step 4 (Solving genus $1$ and genus $0$ components).** Genus $1$ curves have $3$ or $4$ distinct odd-multiplicity roots in the discriminant square, yielding computable $S$-integer bounds via [Bérczes–Evertse–Győry](https://arxiv.org/pdf/1301.7168). For genus $0$, removing all poles of $x, y, 1/y$ either deletes at least $3$ geometric points—reducing over the splitting field via three points at $0, 1, \infty$ to an effective $S'$-unit equation as in [Bilu (2014)](https://msp.org/ant/2014/8-3/ant-v8-n3-p05-s.pdf)—or deletes exactly $2$ rational points (the unique zero and pole of $y$), parametrizing $y = c t^m$ ($m > 0$) and $x \in \mathbb{Q}[t, t^{-1}]$. Writing $E = m n + e$ ($0 \le e < m$, $T = 10^n$) and checking $\beta^m = 10^{-2e}/c$ gives $k = K(T) \in \mathbb{Q}[T, T^{-1}]$; if its lowest term $a_j T^j$ has $j \neq 0$, then $v_2(k) = 0$ bounds $n$ effectively, leaving $K \in \mathbb{Q}[T]$ with $K(0) \neq 0$. Substituting into $X^2 = F(T) := D(10^e T^m, K(T))$ satisfies $F(0) = -31 K(0)^2 < 0$, forcing at least one nonzero odd-multiplicity root (else $F \le 0$ on $\mathbb{R}$, contradicting $X \neq 0$). Putting $n = 3 l + b$ ($0 \le b < 3$) makes $F(10^b W^3)$ have at least $3$ distinct odd-multiplicity roots, closing $W = 10^l$ effectively via hyperelliptic $S$-integer bounds. $\square$

**Explicit coefficient range $\lvert c \rvert \le 4$.** Across the $20$ cubic monomials in $(X, k, z^2 k, z^3)$, no nonzero rational cubic $G$ with integer coefficients of absolute value at most $4$ vanishes at any $r = 24$ solution with $E \ge 9$: setting $`r = X / k \in \mathbb{Z}_5`$ with $r^2 \equiv -31 \pmod{5^E}$ and expanding $G / k^3$ in powers of $z^2$ and $z^3 / k$ at $z$-orders $0, 2, 3, 4, 5$ yields at each step $p(r) \equiv 0 \pmod{5^E}$ with $\deg p \le 3$ and coefficients in $[-4, 4]$. Reducing $p(T) \equiv a T + b \pmod{T^2 + 31}$ satisfies $\lvert a \rvert, \lvert b \rvert \le 128$ and $5^E \mid (b^2 + 31 a^2) \le 524288 < 5^9$, forcing $a = b = 0$ iteratively so all five $z$-groups vanish identically. The leftover remainder takes the form $z^3 P(k/z) + \lambda X + \mu k = 0$ ($\deg P \le 3$, coefficients $\le 4$ in magnitude); for $k/z > 5$, any nonzero $P$ satisfies $\lvert P(k/z) \rvert \ge 1$ while $\lvert \lambda X + \mu k \rvert \le 556 z^2 + 24 z < z^3$, forcing $P = 0$, hence $\lambda = \mu = 0$ and $G = 0$, a contradiction.

---

### Conditional Absolute Bound from the Announced Effective Subspace Statement

Alpöge's December 2026 [statement archive](https://alpo.ge/statements_only.tar.gz) gives a number-field, nonarchimedean formulation in `EffectiveSubspace.lean`. The original archive contains statements only. [Sutherland’s verification report](https://math.mit.edu/~drew/alpoge-anon-claude/) records the subsequent proofs and independent checks. The calculation below uses the original statement in the usual normalization of number-field heights. The [direct lattice calculation](a2-ray24-gap.md#gap-test) uses a different intermediate lemma.

Let $`K = \mathbb{Q}(\sqrt{-31})`$ and let $\mathbf{x}$ be the vector of the $19$ infinity-basis cubic monomials at $\mathbf{v}=(X,k,z^2k,z^3)$. Both $k^3$ and $z^9$ occur, so $\mathbf{x}$ is primitive and $`M = \lVert \mathbf{x} \rVert_{\infty}`$ satisfies $z^9 \le M \le 139^3 z^9$. Its absolute logarithmic height is $\log M$. Use the coordinate forms at infinity and the two adapted cubic bases, formed with $s=\pm\sqrt{-31}$, as the list of $R=57$ forms. At each of the four places over $2,5$, select the sign that matches $X/k$ in that completion. Write $h_L$ for the maximum absolute height of the coefficient vectors augmented by $1$.

The infinity product before normalization is at most $139^{57}z^{128}$ over the ordinary real absolute value. At each place over $p=2,5$, the adapted basis has weight sum $129$ and total exponent $15$ of $u'$. The valuation offsets for $u'$ are $7$ and $2$, respectively. All finite norms of $\mathbf{x}$ equal $1$, and the complex place of $K$ has weight $2$. Thus the product of normalized forms in `EffectiveSubspace.lean` is bounded above by

$$
(139^{57}2^{105}5^{30})^2 z^{-2} M^{-38} \le M^{-38-1/5}
$$

for $E\ge2000$, using $M\le139^3z^9$. This is the hypothesis with dimension $19$, field degree $2$ and parameter $n=9$. The large-height condition holds whenever

$$
9E\log 10 > 2^{1232^{127}3^7 10^6 5^7}\bigl(1+h_L+\log 31+2\log 10\bigr).
$$

Above both thresholds, the announced statement supplies a hyperplane over $K$ with coefficient height at most $H_1=4^{19}\cdot20^2(1+h_L)$. Divide its coefficient vector by a nonzero entry and average with its conjugate. Since $\mathbf{x}$ is rational, this gives a rational relation with the chosen entry still $1$. The other entries have logarithmic height at most $2H_1+\log 4$, so clearing denominators gives an integer coefficient vector of sup norm at most $\exp(18(2H_1+\log 4))$. Its relation is a nonzero cubic class because the $19$ monomials form a basis of the cubic quotient.

The coefficient bound gives a finite, computable list of cubic sections. Applying the explicit-cubic theorem above to that list gives a computable absolute upper bound on $E$ conditional on the announced subspace statement alone. Even if the large-height threshold could be removed, the fibre itself supplies the cubic $v_1^2v_2-z^2v_1^3=0$ of coefficient height $2E\log 10$. For every $E\le 2.3\cdot10^{13}$ this height is below $400\cdot4^{19}\le H_1$. Thus in this range the stated hyperplane conclusion already holds for every point of the fibre, independently of the numerator window.

### A numerical bound uniform over all exceptional cubics

Assume also the $S$-integral point inequality in the announced `EffectiveMordellSharp.lean` (the conjunct named `Arithmetic.IntegralPoints.AllDegrees.Siegel`). Write $B=2^{1232^{127}3^7 10^6 5^7}$. Every candidate satisfies

$$
E<6B<2^{2^{1352}}.
$$

This excludes the entire tail above the height threshold without enumerating any exceptional cubics. The interval starting at $E=2418706$ is still too large to search.

**Why one integral-point estimate covers every horizontal curve.** On the original surface, with $C=744z^2/5$, one has

$$
(X/k)^2+(C/k-25z/2)^2=816z^2-31.
$$

Take the smooth projective normalization of a geometrically integral curve over $\mathbb Q$ through a candidate, with $z$ nonconstant. No real point lies above $z=0$. At a real place there, poles in a sum of two squares cannot cancel, so both terms on the left would be regular and their squared residues would sum to $-31$. Complex conjugation therefore pairs the zeros of $z$, and $z$ also has at least one pole. The function $u=z+1/z$ has poles at all of them. Any birational plane model retaining $u$ as a coordinate has at least three geometric places at infinity, even in genus zero. At a candidate $u\in\mathbb Z[1/10]$ and $h(u)=\log(z^2+1)>2E\log 10$.

**A plane model with controlled coefficients.** Let $G$ be any nonzero class in the integral 19-monomial cubic basis, with coefficient sup norm $M$. In a generic fibre over $u$ there are at most twelve geometric points on its section. There are two choices of $z$, and a conic cut by a cubic gives at most six points for each. Choose $1\le j\le200$ so that $v=z+jk+j^2X$ separates these points. Each distinct pair rules out at most two values of $j$, and $2\binom{12}{2}<200$. In characteristic zero this gives a birational plane image for each horizontal component and distinguishes their generic points. Both plane coordinates are $S$-integral for $S=\{2,5\}$.

Substitute $X=(v-z-jk)/j^2$ into $100(X^2-D(z,k))$ and $G(X,k,z^2k,z^3)$, where $D(z,k)=d k^2+3720z^3k-C^2$. Clear denominators with $j^4,j^6$, respectively. The resulting polynomials have total degrees at most $4,9$, degrees in $k$ at most $2,3$, and coefficient $\ell^1$ norms at most $10^{18},10^{18}M$. Their resultant in $k$ is a nonzero $R(z,v)$ since the generic conic is integral and $G$ is a nonzero class. The Sylvester determinant gives $\deg R\le30$ and $\|R\|_1\le5!\,10^{90}M^2$. Taking the resultant of $R$ and $z^2-uz+1$ in $z$ gives a nonzero $T(u,v)$ with $\deg T\le90$ and $\|T\|_1\le32!\,3^{30}\|R\|_1^2<10^{245}M^4$.

Each primitive irreducible plane image equation $H$ divides $T$ over $\mathbb Z$. Its coefficients satisfy $\|H\|_\infty<10^{4000}M^4$. Indeed, substituting $(u,v)=(t,t^{91})$ preserves its individual coefficients. The resulting polynomial divides $T(t,t^{91})$, of degree at most $8190$. The univariate factor bound from Mahler measure gives $\|H\|_\infty\le2^{8190}\|T\|_1$.

**Exceptional points and the exponent.** A vertical component through a candidate is its whole smooth conic at that $z$, so $v$ varies on it and its plane equation depends only on $u$. The rational-root theorem gives $h(u)\le\log\|H\|_\infty$. For a horizontal $\mathbb Q$-irreducible image that splits geometrically, a rational point belongs to conjugate components and is singular. Its $u$ is a root of the nonzero $\mathrm{Res}_v(H,\partial_v H)$, of coefficient norm at most $180!(90\cdot91^2\|H\|_\infty)^{180}$. This bounds $h(u)$ by the logarithm of the same quantity. For all other images the three places above give $2g+n>2$, so the announced Siegel inequality over $\mathbb Q$ gives directly

$$
h(u)\le 90^{2^{420}}\bigl(\log\|H\|_\infty+\log 10+1\bigr).
$$

For the subspace forms above, $h_L<100$. Multiplication by $100\cdot248^3$ clears all coefficient denominators: the adapted linear form has coefficients $1,-s,-a_0/(2s),-b_0/(2s)$, and reducing the single omitted cubic monomial introduces only $31,a_0,b_0,c_0$. At either embedding the sum of absolute values before cubing is below $402$, and reduction multiplies the norm by at most $30000$. These bounds give $\log M\le18(2H_1+\log 4)<10^{18}$ for the rational cubic produced above. Thus $\log\|H\|_\infty<10^{19}$. In each of the three cases $h(u)<2^{2^{424}}$. If $E\ge6B$, then $9E\log 10>B(1+h_L+\log31+2\log10)$, so the subspace statement supplies precisely such a cubic, whereas $h(u)>2E\log10>2^{2^{424}}$. This proves the asserted bound.

---

### Effective Closure of Algebraic Curves of Any Degree and Genus $\le 1$

**Theorem (Effective low-genus curve closure).** Let $C \subset \mathcal{S}$ be any $\mathbb{Q}$-irreducible algebraic curve of arbitrary degree ($C \not\subset \lbrace v_1 v_2 v_3 = 0 \rbrace$) whose smooth projective normalization $\widetilde{C}$ has geometric genus $g(\widetilde{C}) \le 1$. Then all $r = 24$ solutions on $C$ can be found algorithmically, with a computable bound on $E$.

*Proof.* Geometrically reducible curves over $\overline{\mathbb{Q}}$ confine rational points to finite conjugate intersections, and singular points are solved directly. Assuming $C$ is geometrically irreducible, put $y = v_1 / v_2 = z^{-2} \in \mathbb{Z}[1/10]^{\times}$ and $x = v_2 / v_3 = k / z \in \mathbb{Z}[1/10]$ on $\widetilde{C}$. Constant $y$ immediately fixes $E$. For nonconstant $y$ with divisor support $D_y$ ($\lvert D_y \rvert \ge 2$), $`y : \widetilde{C} \setminus D_y \to \mathbb{G}_m`$ is finite, so $\mathcal{O}(\widetilde{C} \setminus D_y)$ is integral over $\overline{\mathbb{Q}}[y, y^{-1}]$.
- **Genus $1$ ($g(\widetilde{C}) = 1$).** Choosing a point $O \in D_y$ over a computable number field $K_C / \mathbb{Q}$ yields a smooth Weierstrass model $Y^2 = X^3 + A X + B$ regular outside $O$. Since $X, Y \in \mathcal{O}(\widetilde{C} \setminus D_y)$ satisfy explicit monic polynomials over $K_C[y, y^{-1}]$ and $`y(P) = 10^{-2E} \in \mathcal{O}_{K_C, \lbrace 2, 5 \rbrace}^{\times}`$, clearing fixed denominators yields $`X(P), Y(P) \in \mathcal{O}_{K_C, S'}`$ for a computable finite set $S'$, effectively bounded by [Bérczes–Evertse–Győry Theorem 2.2](https://arxiv.org/pdf/1301.7168).
- **Genus $0$ ($g(\widetilde{C}) = 0$).** Putting $`D_{x, y} = D_y \cup \mathrm{supp}(\mathrm{div}_{\infty}(x))`$, if $`\lvert D_{x, y} \rvert \ge 3`$ then sending three points to $0, 1, \infty$ gives a coordinate $t$ with $`t^{\pm 1}, (1 - t)^{\pm 1} \in \mathcal{O}(\widetilde{C} \setminus D_{x, y})`$, reducing to an effective $S'$-unit equation $t(P) + (1 - t(P)) = 1$. If $`\lvert D_{x, y} \rvert = 2`$, the two punctured points are uniquely the zero and pole of $y$ (both $\mathbb{Q}$-rational), reducing via $y = c t^m$ and the same parity/hyperelliptic $S$-integer step as above. $\square$

---

### Elementary Determinant Degeneration on Multiplicative Windows

**Theorem (Subspace-free multiplicative-window degeneration).** For any degree $d \ge 3$, let $N_d = \dim V_d = \frac{3 d^2 + 3 d + 2}{2}$. Let $`\mathrm{inf\_keep}`$ be the monomial basis of $V_d$ omitting $v_2 v_0^2$-multiples, and $`\mathrm{p\_keep}`$ the $p$-adic normalized basis in $(u', v_1, v_2, v_3)$ omitting $v_1 v_3^2$-multiples, where

$$
u' = v_0 - s v_1 - \frac{a_0}{2 s} v_2 - \frac{b_0}{2 s} v_3 = \frac{e}{2 s}.
$$

Then the change-of-basis matrix $`A_d \in \mathrm{GL}_{N_d}(K)`$ satisfies the exact identity

$$
\det(A_d) = \pm c_0^{\binom{d}{3}} = \pm\left(\frac{744}{5}\right)^{2 \binom{d}{3}} \in \mathbb{Q}^{\times}.
$$

Order the infinity weights $2 a + b + 3 c + 3 e$ on $`\mathrm{inf\_keep}`$ increasingly as $`w_{\infty}^{\uparrow}(1) \le \dots \le w_{\infty}^{\uparrow}(N_d)`$ and the $p$-adic weights $4 a + 2 c + 3 e$ on $`\mathrm{p\_keep}`$ decreasingly as $`v_{+}^{\downarrow}(1) \ge \dots \ge v_{+}^{\downarrow}(N_d)`$, setting $`d_i = v_{+}^{\downarrow}(i) - w_{\infty}^{\uparrow}(i)`$ ($`\sum_{i=1}^{N_d} d_i = \binom{d}{3}`$) and $`S_{\mathrm{neg}}(d) = \min_{2 \le k \le N_d} \sum_{i=k}^{N_d} d_i < 0`$. On any of the four $\lbrace 2, 5 \rbrace$-sign branches $(\epsilon_2, \epsilon_5) \in \lbrace \pm 1 \rbrace^2$, every $N_d$-tuple of solutions $`E_1 \le E_2 \le \dots \le E_{N_d}`$ whose coordinate matrix determinant $\det(M) \neq 0$ satisfies

$$
\sum_{i=1}^{N_d} d_i E_i \le C_d.
$$

In particular, at degree $d = 3$ ($N_3 = 19$):
- $\det(A_3) = -c_0 = -553536 / 25$, $`\sum_{\mathrm{p\_keep}} a = 15`$, $`v_{\mathfrak{p}_2}(u') = 4E - 7`$ and $`v_{\mathfrak{p}_5}(u') = 4E - 2`$ for every $E \ge 3$, giving $2,5$-adic offset $`111 \log_{10} 2 + 28 \log_{10} 5 \approx 52.9855`$ and archimedean offset $`\log_{10}\bigl(19! \prod_{\mathrm{inf\_keep}} 139^a 6^{b+c}\bigr) \approx 67.5107`$, allowing **$C_3 = 121$** (exact $120.4962\dots$).
- Summation by parts with $`S_{\mathrm{neg}}(3) = -37`$ yields $`\sum_{i=1}^{19} d_i E_i \ge 38 E_1 - 37 E_{19}`$. Hence for every $E_1 \ge 3$ (and specifically $E_1 \ge 200001$), all solutions on a given sign branch lying in the multiplicative window $\bigl[E_1,\quad  \frac{38}{37} E_1 - 4\bigr]$ force $\det(M) = 0$ for every $19$-tuple, trapping all such solutions purely elementarily on at most one nonzero cubic section per sign branch.

The identity $\det(A_d) = \pm c_0^{\binom{d}{3}}$ follows from unitriangular substitution $v_0 \mapsto u'$ together with triangular replacement $v_2 (u')^2 m \leftrightarrow -c_0 v_1 v_3^2 m$ via $F = 0$, while the inequality combines the rearrangement inequality at $\infty$ and $\lbrace 2, 5 \rbrace$. For higher degrees, the window multiplier $`\theta_d = 1 + \binom{d}{3}/(-S_{\mathrm{neg}}(d))`$ grows from $\theta_3 = 38/37 \approx 1.0270$ through $\theta_6 \approx 1.0901$, $`\theta_{10} \approx 1.1319`$, to $`\theta_{40} \approx 1.1957`$. All identities are verified in [cayley_vojta.py](../checks/ray24/cayley_vojta.py).

---

<a id="joint-count"></a>
## 3. Two marked lines and the first pair

Write
$$
x=X/k,\qquad y=z/k,\qquad
p(Y)=65975+372000Y-2214144Y^2,\qquad
J_0=k^2p(y)/25.
$$
Here $J_0$ is an integer since $5\mid z$. The key identity and bounds are
$$
X^2+31k^2=(z/2)^2 J_0,\qquad
50000z^2<J_0<100000z^2. \tag{1}
$$
The identity is equivalent to $P=0$. The bounds follow by evaluating the increasing quadratic in $k$ at $5z$ and $6z$. Both pairs of projective coordinates are primitive. Indeed, $\gcd(z,k)=1$ and a prime dividing $X,k$ would divide $N$ since $31\nmid k$, contrary to $\gcd(N,k)=1$. In particular $k$ is a unit modulo $(z/2)^2J_0$, and $J_0$ is prime to $10$ by its formula.

### An exact joint count

On $\mathbb P^1\times\mathbb P^1$ mark $\infty$ and the roots of $x^2+31$ on the first line, and $0,\infty$ and the roots of $p$ on the second. Their pullbacks form a reduced geometric normal crossings divisor $D$. Its log canonical bundle is $\mathcal O(1,2)$. Use $A=\mathcal O(1,1)$ and the ordinary product heights. With $S=\{2,5,\infty\}$ and the indicated homogeneous equations on the product model, the product $R$ of the counted primes is exactly
$$
R=\operatorname{rad}(k J_0).
$$
Indeed, the two infinities meet the same primes of $k$, and the two quadratic marks meet the same primes of $J_0$ outside $S$ by (1). The zero mark contributes none. This simultaneous count is the saving in the marked-line argument of [OpenAI, *Vojta's conjecture and strong Bombieri–Lang*, §§2.6, 6, 8](https://raw.githubusercontent.com/openai/math/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf). The two quadratic markings are defined as divisors over $\mathbb Q$. We use Theorem A on the product directly, so no splitting field or genericity assumption on a particular pair is needed.

For every $E\ge6$, even the upper bound $R\le kJ_0$ gives
$$
\boxed{R^6 (|X|k)<(|X|k^2)^6.} \tag{2}
$$
It suffices that $J_0^6 < (|X|k)^5$, which follows from $100000^6 < 595^5 z^3$. Thus $h_{K+D}-N^{(1)}_S=\log(|X|k^2/R)\ge\log z+\log(595/100000)$. In particular (2) violates the inequality with $\varepsilon=1/6$ and additive constant zero. This works for a single pair on any sign branch. [JointCount.lean](../checks/ray24/JointCount.lean) checks the integer identity, bounds, prime divisibility equivalence outside $S$ and (2) with Lean 4.36.0 and Mathlib. Primitivity, the translation to heights and the geometric arguments are given here.

<a id="marked-weights"></a>
### Sharp weight bounds for projections to marked lines

How much of (2) could one obtain from a **single** rational function, allowing arbitrary degrees and repeated factors? There is a sharp distinction between one and two functions. We measure only the powers of $z$ in the upper bounds supplied by factorization on the surface. This does not estimate extra common factors or unusually small values at individual integer points.

Work over $\mathbb Q$ in
$$
 R=\mathbb Q[z,k,X]/(X^2-F),\qquad
 G=a_0 k^2+b_0 kz-c_0z^2,\qquad F=z^2G-31k^2 .
$$
Write $w$ for weighted degree with weights $(1,1,2)$ in the normal form linear in $X$. It is additive on products since $X^2-z^2G$ is irreducible. Use coprime representatives $[A_i:B_i]$ in $R$, put $W_i=\max(w(A_i),w(B_i))$, and take a squarefree binary form $P_i$ of degree $r_i\ge3$ over $\mathbb Q$ to specify the marks. Write $p_i=P_i(A_i,B_i)$ and
$$
 H=\prod_{\pi\ne z,\ \pi\mid\prod_i p_i}\pi,
$$
with one representative per prime up to associates. At an integral candidate off the marks, all counted primes outside a fixed finite set divide the numerator of $H$. This follows by clearing the fixed denominators in the factorizations, including the units. Making the specialized pairs primitive can only remove primes. Thus the log count is at most $w(H)\log z+O(1)$, and the height of each map is at most $W_i\log z+O(1)$.

**Theorem.**
* For one nonconstant map that varies on the generic fibre of $z$,
  $$w(H)\ \ge\ (r_1-2)W_1+1.$$
  For a nonconstant map in $\mathbb Q(z)$ the same holds with $+1$ omitted.
* For two algebraically independent maps,
  $$w(H)\ \ge\ (r_1-2)W_1+(r_2-2)W_2-1.$$

Both bounds for fibre-dependent maps are attained by the data in (1). For $[k:X]$ alone, take $p_1=k(X^2+31k^2)=z^2 kG$. For $[k:z]$ alone, take $p_2=zkG$. Here $G$ is prime in $R$ since its two slopes are real quadratic conjugates and $-31$ is not a square over their field. Thus each separate count costs weight $3$ against log canonical weight $2$. The joint count still costs $3$ against $4$. Even allowing arbitrary rational changes of maps and mark sets, one cannot raise this formal saving above $1$. The bound for a base map is attained by $[1:z]$ with marks $0,1,\infty$.

**Factorization over the ground field.** The ring $R$ is factorial. For clarity, localize at the nonzero polynomials in $z$. The resulting affine conic over $\mathbb Q(z)$ is a smooth projective conic with one degree-two point deleted. Indeed $a_0z^2-31$ is nonsquare, and the discriminant in $k$ is $4c_0 z^4(816z^2-31)$. The projective conic has no rational point over $\mathbb Q(z)$, by real specialization at sufficiently small nonzero $z$. Its Picard group is generated by the degree-two hyperplane section. Degree zero classes are trivial by Riemann–Roch, and an odd degree class would give a degree-one class and hence a point. The affine conic therefore has trivial class group.

Every irreducible in $\mathbb Q[z]$ stays prime. At $z=0$ the fibre is integral over $\mathbb Q$. At $816z^2=31$ the double root in $k$ has negative leading coefficient $a_0z^2-31$ in a real field, so the two lines are conjugate. All other fibres are geometrically integral, including the linear case $a_0z^2=31$. Factoriality follows by the localization criterion, or by clearing vertical prime factors in the localized factorizations. Additivity of $w$ shows that the only units are constants.

**Logarithmic differentials.** Put
$$
 D=2X\partial_k+F_k\partial_X,\qquad
 D_0=2Xz\partial_z+zF_z\partial_X,\qquad
 \omega_i=(A_i\,dB_i-B_i\,dA_i)/p_i.
$$
The two derivations raise weight by at most $1,2$ respectively. At a prime $\pi\mid p_i$ at least one of $A_i,B_i$ is a unit. In that chart take the ratio $u$ with unit denominator. The dehomogenized mark polynomial has unit derivative there by separability. Differentiating its value $\pi^m$ times a unit shows that $\omega_i$ is a regular multiple of $d\pi/\pi$ plus a regular differential. This works also for a mark at infinity. At other primes $\omega_i$ is regular. The surface is smooth in codimension one, as the only possible singularity is the origin, by the discriminant and its simple nonzero roots.

For a single map, $Q=H\omega_1(D)$ and $B=H\omega_1(D_0)$ belong to $R$. The omitted prime $z$ causes no pole since $Dz=0$, $D_0z=2Xz$. If $w(H)\le (r_1-2)W_1$, then $w(Q)\le1$ and $w(B)\le2$. Indeed, factor $P_1$ over a splitting field. At most one factor evaluated on the pair has weight $W_1-e<W_1$, since two independent linear combinations recover both entries. Use it as one coordinate in the alternating numerator. This saves the same $e$ there as in the denominator. The weight is still additive over this extension since $G$ has distinct roots.

Reduce $F_k B-zF_z Q$ modulo $X$. It vanishes there since $F_kD_0-zF_zD$ is a multiple of $2X$ as a derivation into $R$, and $H\omega_1$ is regular at the generic points of $X=0$. Write $B_*$ for the part of $B$ free of $X$. By $kF_k+zF_z=4F+62k^2$ we get the polynomial identity
$$
 F_k T-62k^2 Q=L F,\qquad T=B_*+kQ,\quad
 \deg T\le2,\quad\deg Q,\deg L\le1.
$$
Subscripts now denote homogeneous parts. Degrees five and four give $G_k T_2=L_1G$ and $G_k T_1=L_0G$. Since $\gcd(G_k,G)=1$, we have $T_2=cG$, $L_1=cG_k$ and $T_1=L_0=0$. Degree one gives $T_0=0$. Degree three forces $k\mid T_2$, hence $c=0$. This gives $Q=0$, impossible for a map varying along the smooth generic conic, since $D$ is a nonzero tangent derivation there. For a base map use a coprime univariate pair of degree $W_1$. On the projective $z$-line the inverse images of the marks have at least $r_1 W_1-(2W_1-2)$ distinct points by Riemann–Hurwitz. Discarding zero and infinity proves the claim.

For two maps the function
$$
 J=H\,(\omega_1\wedge\omega_2)(D,D_0)/(2X)
$$
belongs to $R$. At a common factor the double pole disappears by $d\pi\wedge d\pi=0$. At $z=0$ the same logarithmic argument works. Division by $2X$ is harmless since on the coordinate pairs $(k,z),(k,X),(z,X)$ the determinant of the derivations divided by $2X$ is $2Xz,zF_z,-zF_k$, respectively. Algebraic independence gives $J\ne0$. Applying the same weight estimate to both numerators gives
$$
 0\le w(J)\le w(H)+1-\sum_i(r_i-2)W_i .
$$
For the two original pairs $J=2$ exactly. The [symbolic check](../checks/ray24/marked_weights.py) verifies the discriminant, the full rank of the coefficient calculation and this equality.

**Scope of the December 14 results.** The [absolute spectral height manuscript](https://raw.githubusercontent.com/openai/math/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf) estimates local approximation, with higher layers and shared inputs. Theorem 2.1 treats marks at disjoint frequency intervals on a projective line. It does not state a simultaneous truncated count on a product. In Theorem 8.4 the nonscalar blocks in Definition 8.3 use symmetric powers of two-dimensional flags. In particular the six finite weights in Section 3a cannot form a single such block. Even after translation and rescaling, $0,2,3,4,4,6$ is not an arithmetic progression. Lemma 8.6 uses that hypothesis to construct the auxiliary rows from two short rows. The [formalization scope](https://github.com/openai/math/blob/main/lean/docs/385.md) distinguishes the Lean proof of Beal from the other main theorems.

The weight bounds above are unconditional. They address the factorization count for fixed rational projections. They leave open estimates with extra arithmetic cancellation, covers with algebraic points, other block decompositions, and direct bounds using higher local layers.

A [separate check of the arbitrary-rank proposal](a2-ray24-spectral-frame.md) tests the six forms directly. The candidate line alone cannot give semistable data with these finite flags. A coordinate filtration restores stability, but the overlap at additional primes costs more than the gain for the tested intervals.

The [pivot comparison](a2-ray24-spectra-pivots.md) covers a larger
class of coordinate filtrations, even with gaps between intervals.
An [eleven-dimensional shift](a2-ray24-spectra-shift.md) achieves
strict stability but incurs losses beginning at the second layer.
The [seven-dimensional construction](a2-ray24-spectra-k.md) uses
the primes of $k$ instead. Under the stated spectral inputs it gives
$\operatorname{rad}(k)>z^{1/750}$ and a separate lower bound
on prime factors of $J_0$ outside twelfth powers. The comparison
still permits squarefree $k$.
A [third-order comparison](a2-ray24-spectra-threshold-pell.md)
under the absolute spectral height inequality gives an angular
minimum greater than $z^{1/8}$ and a joint restriction on the
prime multiplicities in $k,J_0$.
The [two radicals](a2-ray24-spectra-both-harmonic.md) share part
of the ramification. The [four-dimensional calculation](a2-ray24-spectra-both.md)
and its [symmetric powers](a2-ray24-spectra-both-powers.md) give a
limitation on comparisons with both contacts at once.

A [height comparison at one point](a2-ray24-spectra-both-shape.md)
forces the exceptional shape unconditionally below an explicit
coefficient threshold depending only on the degree in $x$.
Assuming Theorem 10.2 of the absolute spectral height preprint,
the [quadratic case](a2-ray24-spectra-both-overlap.md) then excludes
all primitive irreducible equations of first degree one through
three with $15100(40+2\log\|F\|_1)\le\log z$.

A [division argument](a2-ray24-spectra-shape-compression.md)
allows reducible equations of any $y$-degree and uses only the
largest coefficient. With the [square-value test](a2-ray24-spectra-shape-square.md)
on the same spectral input this raises the lower bound to
$10^{1087}$ through first degree two and $10^{392}$ through first
degree three in the remaining range. Under Chen's Theorem 2.1
and its local rules, [eliminating the moving coefficients](a2-ray24-spectra-shape-power.md)
gives a power bound for **each fixed first degree**, including
the full family (6) below. The constants depend on that degree.
One sufficient [additional contact](a2-ray24-spectra-shape-contact.md)
is approximation to $k$ of order $1.086E$ at both decimal primes
by bounded-degree polynomials in a fixed root of the scale.
With [two conjugate centres](a2-ray24-spectra-threshold-centres.md)
the same conditional argument requires only the first block at one
prime and any fixed positive extra fraction at the other.
No such approximation is known for a general candidate.

### A lower bound for small relations

The following test is unconditional. For an integral polynomial $F(x,y)=\sum c_{ij}x^iy^j$ put $W(F)=\sum |c_{ij}|6^i$. If a nonzero $F$ vanishes at a solution and $\deg_y F\le3$, then
$$
\boxed{10000 W(F)^2\ge z.} \tag{3}
$$
This allows arbitrary degree in $x$. For $\deg_x F\le1$ the bound $4W(F)^2\ge z$ holds with arbitrary degree in $y$.

To prove (3), divide out all factors $x^2+31$. This preserves vanishing and cannot increase the weight since $W((x^2+31)G)\ge(36-31)W(G)$. Reduce the remaining polynomial modulo $x^2+31$ to $U(y)+xV(y)\ne0$. For $s=\sqrt{-31}$ the sum of the absolute values of the coefficients of $U+sV$ is at most the original $W=W(F)$. By (1), $U(y)+xV(y)$ vanishes modulo $(z/2)^2J_0$, with all fractions interpreted using $k^{-1}$.

Suppose $10000 W^2<z$. If the first nonzero coefficient pair $(u_j,v_j)$ of $U,V$ has index $j=0$ or $1$, cancel $y^j$ in the congruence. The remaining constant term $u_j+xv_j$ vanishes modulo $z/4$, since $z/4$ divides both $z$ and $(z/2)^2/z$ for $j=1$. Hence $z/4$ divides $u_j^2+31v_j^2$, a positive integer at most $W^2$. For a polynomial linear or constant in $x$ we can first remove all powers of $y$ from $F$ itself, proving the stronger assertion.

Thus $U=y^2U_1,V=y^2V_1$ with $U_1,V_1$ of degree at most one. As $y$ is a unit modulo $J_0$, the integer $J_0$ divides $\mathrm{Res}(p,U_1^2+31 V_1^2)$ by the resultant identity. This resultant is nonzero. The two roots of $p$ are real irrational numbers in $(-1,1)$ (the discriminant has square class $51$), and a common root would annihilate both rational linear polynomials. The product formula for the resultant gives
$$
50000 z^2<J_0\le 2214144^2 W^4 < 50000 z^2,
$$
a contradiction. For example, beyond $E=225000$ every such relation of $y$-degree at most three must have $W>10^{112498}$.

### Which fixed curves still require a height theorem?

For a [uniform coefficient estimate](a2-ray24-signed-fibre.md)
separate the zeros of $T$ at $x=\pm\sqrt{-31}$ with their multiplicities.
When the difference has bounded order in the Jacobian, one obtains
an unconditional power lower bound for the coefficient height at
fixed first degree. This includes every geometrically integral curve
of genus zero. The following argument instead asks for an algorithm
on a specified equation.

The [order test](a2-ray24-signed-order.md) removes the need to
supply a torsion order. On a curve of genus $g$ with torsion
signed class and $b_0=1+\log\|F\|_1$, it gives
$\log z\ll_a b_0^{g+1}(1+\log b_0)^2$ unconditionally.
Both finite and infinite orders occur in genus two.

Let $F$ be a specified irreducible equation in these coordinates, of bidegree $(a,b)=(\deg_x F,\deg_y F)$. There is an unconditional algorithm on this curve unless
$$
a\ge4,\qquad a\text{ even},\qquad b=2a. \tag{4}
$$
The word “specified” matters. The algorithm's bound can depend on the coefficients. First handle singular points and intersections of distinct geometric components directly. A rational point on a geometrically reducible $\mathbb Q$-irreducible curve belongs to such an intersection. Work henceforth on the smooth geometrically integral projective normalization. Constant coordinates bound $z$ by the given windows or the denominator of $y$. Ignore components on the marks.

Define rational functions
$$
T=100(x^2+31)/p(y),\qquad W_0=T/y^2.
$$
At a candidate we have the coprime integer pair $(T,W_0)=(z^2,k^2)$ with $25<W_0/T<36$. A constant $T$ or $W_0$ bounds $z$ immediately. Consider the morphism to the plane extending $[T:W_0:1]$. If its image contains any of
$$
[0:0:1],\quad [0:1:0],\quad [1:0:0],\quad
[1:r:0]\quad (r=1/\rho^2,\ p(\rho)=0),
\tag{5}
$$
the candidates are effectively bounded.

Indeed, none of the indicated points at infinity has slope in $[25,36]$, since the negative root of $p$ lies in $(-1/6,0)$ and the positive one exceeds $1/5$. For a closed point in (5) on the image, take by Riemann–Roch a nonconstant rational function over $\mathbb Q$ with poles only over that closed point. The normalization maps finitely to the image. On any affine open of the image missing that point the function therefore satisfies a computable monic polynomial over the coordinate ring. For a point at infinity take the entire finite chart to bound denominators at all finite primes. For the origin use the two principal opens in that chart inverting $T$ or $W_0$, one of which has integral coordinates at each prime by coprimality. At infinity take the chart $[1:W_0/T:1/T]$, inverting also the polynomial in $W_0/T$ cutting out the forbidden slopes when necessary. All coordinates used there are bounded on the candidate window. Monic root bounds now give a fixed denominator and an absolute bound for the function. Enumerate those rational values and their finite fibres.

If the image avoids (5), the poles of $T,W_0$ coincide with identical orders, and their zeros are disjoint. The zeros of $y$ are exactly those of $T$, with half the orders. At each of them $x^2=-31$. Hence every closed point in that fibre has even degree over $\mathbb Q$, so $a=\deg(y)$ is even. The poles of $y$ are the zeros of $W_0$ with half their orders. At these points $x$ has the same pole order as $y$ by $100(x^2+31)=T p(y)$. At the poles of $T$, the value of $y$ is finite, nonzero and not a root of $p$, so $x$ has half the pole order of $T$. There are no other poles of $x$. Consequently
$$
b=\deg(x)=\deg(y)+\tfrac12\deg(T)=2a.
$$

For $a=2$ put $u=1/y=k/z$, an $S$-integer. Clearing powers of $u$ gives a quadratic in $x$ over $\mathbb Q[u]$. Completing the square and removing square factors yields $v^2=f(u)$ for a squarefree integral polynomial, after a constant rescaling. The finitely many exceptional fibres in this conversion are checked separately. The rational $v$ is an $S$-integer since its square is one. For $\deg f\ge3$ use [Bérczes–Evertse–Győry, Theorem 2.2](https://arxiv.org/pdf/1301.7168). In lower degree the normalization has genus zero, and $T$ has at least two geometric zeros and a pole, so the three-puncture unit argument of Section 2 applies. This proves (4).

### Shape of the remaining equations

There is an additional restriction on every curve avoiding (5). Write $a=2m$, $b=4m$, $d_x=x^2+31$, $j(y)=y^2p(y)$. Up to a nonzero rational scalar its equation has the form
$$
F=\sum_{i=0}^{m} d_x^i j(y)^{m-i}\big(A_i(y)+x B_i(y)\big),
\quad \deg A_i\le2i,\quad \deg B_i\le2i-1,\quad B_m=0,\quad A_0\in\mathbb Q^\times. \tag{6}
$$
In particular the first remaining bidegree $(4,8)$ requires only
$$
C_4(k,z)+X C_1(k,z)+C_2(k,z)+C_0=0,\qquad C_0\ne0,
$$
where the $C_i$ are homogeneous of degree $i$. Indeed $d_x/j=k^2/100$, and one clears constant denominators. This space has $11$ coefficients before scaling, compared with $45$ for unrestricted bidegree $(4,8)$.

**Proof.** At a pole of $y$, the ratio $x/y$ is finite. At every other point of the normalization where $x$ has a pole, $y$ is finite. To compute the total degree, the pole divisor of a generic affine linear form in $x,y$ therefore equals the pole divisor of $x$. The plane model is birational, so its total degree is $4m$.

For each root $\alpha$ of $j$ let $e$ be its multiplicity, either two at zero or one at a root of $p$. On the fibre over $\alpha$, $W_0$ is finite and nonzero. Since $100d_x=W_0j$, the $2m$ roots of $F$ in $x$ near $y=\alpha$, counted with ramification, specialize to $s$ and $-s$ with $s^2=-31$. Exactly $m$ go to each sign by complex conjugation. None goes to infinity. Each root specializing to $s$ differs from $s$ by a quantity of order at least $e$ in $y-\alpha$, and likewise at $-s$. By multiplying these linear factors over Puiseux series, the coefficient of $(x\mp s)^i$ in the expansion at either sign is divisible by $(y-\alpha)^{e(m-i)}$ for $0\le i<m$.

Now expand $F$ uniquely in powers of $d_x$ with coefficients linear in $x$. At either sign, $d_x$ is a local parameter. Starting at $i=0$ and proceeding upwards, the lower powers already have coefficients divisible by higher powers of $y-\alpha$. The two signs therefore give the asserted divisibility for both entries of the $i$th linear coefficient. Multiplication over $\alpha$ supplies $j^{m-i}$. Total degree gives the stated degree bounds since replacing $x^2$ by $d_x-31$ does not raise degree. The $x$-degree gives $B_m=0$, and $A_0=0$ would make $F$ divisible by $d_x$. This proves (6). The [SageMath check](../checks/ray24/joint_count.py) independently imposes the two-sign derivative conditions on all monomials of total degree at most $4m$ and $x$-degree at most $2m$. For $m=1,2,3,4$ the kernels have dimensions $4,11,22,37$, respectively, and equal the spans in (6).

When $m=2$, the case $C_1=0$ can also be handled unconditionally. Divide by $z^4$ and set $u=k/z$, $v=1/z^2$. This gives
$$
C_0v^2+C_2(u,1)v+C_4(u,1)=0.
$$
The discriminant has degree at most four. After factoring and normalization one is exactly in the genus-zero or genus-one cases of Steps 3–4 of the explicit cubic argument in Section 2, including the two-puncture case. Thus the first remaining shape needs a nonzero linear coefficient of $X$.

<a id="quartic-sieve"></a>
### Uniform exclusion of small quartic relations

**Theorem.** Suppose a first pair on any sign branch satisfies
$$
 C_4(k,z)+C_2(k,z)+X C_1(k,z)+C_0=0,\qquad
 C_4(1,0)\ne0,\quad C_1\ne0,\quad C_0\ne0. \tag{7}
$$
Clear denominators and take the primitive integral coefficient vector $c$ with positive first entry, in the order
$$
(k^4,k^3z,k^2z^2,kz^3,z^4,\ k^2,kz,z^2,\ Xk,Xz,\ 1).
$$
Then **both** $\|c\|_\infty\ge7$ and $\|c\|_1\ge33$. The result applies to all $E\ge3$ and does not require irreducibility or a second solution. In (6) with $m=2$, $C_4(1,0)\ne0$ follows from $A_2(0)\ne0$, since otherwise $y$ divides $F$.

**Real and decimal tests.** Section 1 handles $E<9$. Otherwise put $u=k/z$, so $5.39<u<5.49$. In either proposed coefficient range, division by $z^4$ gives
$$
 |C_4(u,1)|\le32\left(139\cdot7/z+43/z^2+1/z^4\right)<10^{-4}.
$$
Use interval Horner evaluation on twenty subintervals of width $1/200$, retaining intervals that meet $[-10^{-4},10^{-4}]$. The verifier scales the endpoints after step $i$ by $1000^i$. The two nonzero lower terms require at least two units of the remaining coefficient budget.

At $M=256$ and $625$, $z\equiv0$ and $(z/2)^2\equiv0$. Since $k$ is a unit, the contact identity gives $s=X/k$ with $s^2=-31$ modulo $M$. Write $w=k^2$. Each modulus must admit a unit square $w$ and one of the roots $s$ with
$$
 c_0 w^2+(c_5+c_8s)w+c_{10}\equiv0\pmod M
$$
using zero-based indices. The two root choices can be independent. This test retains every sign branch.

**One exponent across all other primes.** For $p\nmid10$ set $t=100^E$, $h=X/z$ and use $u=k/z$ in $\mathbb F_p$. Equations (1) and (7) imply
$$
\begin{aligned}
 h^2 &= (t/100)(65975u^2+372000u-2214144)-31u^2=:q_t(u),\\
 0 &=t^2 C_4(u,1)+t(C_2(u,1)+h C_1(u,1))+C_0.
\end{aligned}
$$
If $p\equiv3\pmod4$, skip $u=0$ by Section 1. At $31$, require also $h=10^E u$ since $X=31N-30zk$. The order of $10$ here equals that of $100$. For the larger primes the second equation divided by $t$ reads $A+hB=0$. Test $A^2=q_t B^2$ and if $B=0$ also test that $q_t$ is a square, including zero.

Start with the unique class modulo one. At each period $m$ in the table, lift every surviving class modulo the preceding period to **all** its classes modulo $m$. Retain a lift only if each new prime has a local point for that same exponent class. The [C++ verifier](../checks/ray24/quartic_sieve.cpp) checks primality and $100^m\equiv1$ for every prime added at that stage. Thus if a solution exists its class survives by induction. The two runs overlap and their counts are separate. From period one onwards the entries count pairs of a coefficient vector and an exponent class.

| Test or period | $\|c\|_\infty\le6$ | $\|c\|_1\le32$ |
|---|---:|---:|
| Leading quartics after real test | 185 | 4320 |
| Full coefficient vectors | 819393120 | 800361336 |
| Both decimal tests | 47210150 | 47762974 |
| 1 | 25723398 | 26495040 |
| 3 | 19800566 | 20551796 |
| 30 | 8168839 | 8543132 |
| 180 | 7312502 | 7732881 |
| 1260 | 37384 | 44299 |
| 2520 | 13501 | 18164 |
| 27720 | 109 | 110 |
| 360360 | 0 | 0 |

The final row proves the theorem. [JointCount.lean](../checks/ray24/JointCount.lean) checks the rescaling identities. The enumeration uses C++17 integer arithmetic. From the repository root run

```sh
g++ -std=c++17 -O3 -fopenmp checks/ray24/quartic_sieve.cpp -o /tmp/ray24-quartic
OMP_NUM_THREADS=12 /tmp/ray24-quartic
```

### A restriction independent of coefficient size

For a specified curve (6) put $a=2m$ and $G(U)=U^a A_m(1/U)$. Unless $G$ is a scalar times a power of a single irreducible polynomial over $\mathbb Q$, the curve is effectively solvable. For (7), $G$ is proportional to $C_4(U,1)$. Thus the quartic cases left by this test have an irreducible quartic, a squared irreducible quadratic or a fourth power of a linear polynomial.

To see this, stay on the normalization after the tests in (5). The poles of $T$ must form one closed point over $\mathbb Q$ for an unresolved curve. Indeed, given two different closed poles, use Riemann–Roch to construct two nonconstant rational functions $f,g$ over $\mathbb Q$, each with poles only at its respective point. They are integral over $\mathbb Q[T]$ since $T$ is a finite morphism and both functions are regular over the finite chart. At an integral value of $T$ this bounds their denominators by fixed integers. The image in $\mathbb P^1\times\mathbb P^1$ avoids $(\infty,\infty)$. Hence its affine equation has a nonzero coefficient of the monomial of simultaneous maximal degrees. Comparing this term with all other terms bounds $\min(|f|,|g|)$ effectively. Enumerating the finitely many possibilities for the bounded coordinate and its finite fibres suffices.

The poles of $T$ are precisely the points with $x=\infty$ and $y$ finite. Their $y$-coordinates are exactly the roots of $A_m$, by bihomogenizing (6) and using surjectivity of normalization. The sum of the pole orders of $x$ at these points is $\deg(T)/2=a$. On the product model it equals the sum of intersection multiplicities with $x=\infty$ at finite $y$, which is $\deg A_m$ since the leading coefficient in $x$ is $A_m(y)$. Also $A_m(0)\ne0$ by irreducibility. Therefore the roots of $G$ are precisely the reciprocals of these finite values of $y$. A single closed pole gives only one Galois orbit.

**An additional square test.** When $G$ is irreducible, write $\lambda$ for a root and $K=\mathbb Q(\lambda)$. The single pole $P$ of $T$ then has residue field $K$, since all the above intersection multiplicities are one. At $P$, $x$ has a simple pole and $T$ has a double pole. In the function field of the normalization,
$$
 T/x^2=100(1+31/x^2)/p(y),\qquad
 (T/x^2)(P)=100/p(1/\lambda).
$$
If $T$ is not a square in that function field but $p(1/\lambda)$ is a square in $K$, the curve is effectively solvable. Indeed the normalization in the field obtained by adjoining $Z^2=T$ has two different closed points above $P$. The local equation for $Z/x$ has two distinct simple residue roots. Every candidate lifts rationally with $Z=z$, so the preceding two-pole argument applies on this cover. A nontrivial extension of the constant field would itself preclude rational points. In the reverse mismatch, a square $T$ and a nonsquare residue are impossible by specialization. This leaves the cases where the two square tests agree.

**A second fibre.** The [decimal fibre test](a2-ray24-fibres.md)
also handles any specified curve for which the zeros of $T$ include
two closed points. On (6) this gives a second irreducible-power test,
over $\mathbb Q(\sqrt{-31})$, and a square test on its residue field.
For (7) the [uniform coefficient estimates](a2-ray24-fibres.md#consequences-for-the-quartic-relation)
apply whenever a factor of the eliminant through the point has a
split zero or infinity fibre. They apply in every coefficient range
and leave the case with both fibres supported on single orbits open.
For an irreducible simple zero fibre of degree at least four, a
[conditional local expansion bound](a2-ray24-jets.md) uses flags
of dimension at most six. Its exponent bound is quadratic in the
logarithmic coefficient height at fixed degree. A
[power substitution and a separate quadratic argument](a2-ray24-ramified.md)
give the same dependence, with larger effective constants, for
**every** nonzero polynomial relation on the surface. This last
estimate is conditional on Chen's spectral inequality and allows
ramification in both fibres. It does not produce the relation.

### Consequence of the December 2026 preprint

Assume Theorem A of the [December 11 manuscript](https://raw.githubusercontent.com/openai/math/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf). Use $K=\mathbb Q$, degree bound one and the product data in (2). The theorem explicitly permits prescribing the constant in positive dimension. Taking it to be zero computes a proper closed set containing every candidate for $E\ge6$. Enumerate its isolated points and apply the preceding curve tests. On each remaining normalization let $D_T$ be the reduced zero and pole divisor of $T$. It has at least three geometric points. The bundle $L=K_C+D_T$ has positive degree. Enlarge $S$ effectively to extend the morphism $T$ and its marked fibres. Then $N_S^{(1)}(D_T)=0$ on candidates since $T=10^{2E}$.

Apply **the same Theorem A** on the curve with $A=L$, identical height presentations on both sides, $\varepsilon=1$ and prescribed constant $-1$. The height presentations can be obtained by writing $L$ as the difference of consecutive sufficiently high powers. Off the resulting finite set one would have $h_L\le h_L-1$. Thus the algorithm produces only finitely many rational points to check, with no separate effective Mordell hypothesis. Recover $z$ from $T$, then $k=z/y$ and $N=(kx+30zk)/31$, and check Section 1.

This proves conditional computability of the complete list. It gives no numerical degree or coefficient bound for the first exceptional set. In §§2–7 the manuscript searches for proofs and uses auxiliary congruences to handle a single target. The adelic tensor comparison in §5 controls the increase from adjoining that target, and §§6–7 use simultaneous contacts and a nonvanishing test. The explicit thresholds of Lemma 5.4 concern this intermediate obstruction. Appendix A treats the three-marked line. Neither supplies the equations of the product exceptional set here. In particular the fixed-$E$ equation $100(x^2+31)-10^{2E}p(y)=0$ illustrates why degree alone would not settle the first pair.

**Scale check for a direct tensor implementation.** The local-to-global comparison used in §5.1 comes from [*Adelic comparison for tensors and Hodge filtrations*, Theorem A.1](https://raw.githubusercontent.com/openai/math/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf). The single-target construction in Vojta Theorem 3.1(iii) needs at least $\exp(900\xi)$ distinct simulation primes with $\log\ell\le e^{-399\xi}H$, writing $\xi=nB$ for the paper's parameter. Counting even all positive integers up to that cutoff forces
$$
H\ge900\xi\exp(399\xi).
$$
For the direct choice $H=h_A=\log(|X|k)$ this already fails at $E=225001$ even with $\xi=1$, since $H<3E\log 10+\log 834<1.6\cdot10^6$. This is a constraint on that implementation only. The saving in (2) comes from shared prime support and holds without simulation primes.

---

<a id="six-frame"></a>
## 3a. A six-dimensional test for a single solution

The following reduction does not require a solution to belong to any of the curves in Section 3. It uses two overlapping triples at scales $1,z^2$. The overlap produces a gain of one full power of $z$ and leaves a space of relations in which *every* fixed hyperplane can be removed by an explicit linear bound.

Write $Z=z^2$, $U=2639k+14880z$ and
$$
 v=(k,X,Zk,z^3,ZX,Z^2U),\qquad
 g_s=248k+8sX-ZU,\quad s^2=-31.
$$
The sign of $s$ is chosen separately at each place above $2$ and $5$. The identities
$$
 4(X^2+31k^2)=ZkU-4c_0Z^2,\qquad
 k g_s=-4\big((X-sk)^2+c_0Z^2\big)
$$
use $c_0=(744/5)^2$. By the first identity and $k$ a unit, one can choose $s$ so that $v_2(X-sk)\ge2E-3$ and $v_5(X-sk)\ge2E$. At $2$ the two factors are even and one has valuation one, and at $5$ at most one is a nonunit. Hence
$$
 v_2(g_s)\ge4E-4,\qquad v_5(g_s)\ge4E-2.
$$
Replace $X,ZX$ by $g_s,Zg_s$ in the coordinate list, using $ZU=2639Zk+14880z^3$. These are fixed linear forms in the six entries. The determinant of this replacement is $(8s)^2=-1984$. The weights are

| Place | Ordered list | Weights | Sum |
|---|---|---|---:|
| Real | $k,X,Zk,z^3,ZX,Z^2U$ | $1,2,3,3,4,5$ | 18 |
| Above $2,5$ | $k,g_s,Zk,z^3,Zg_s,Z^2U$ | $0,4,2,3,6,4$ | 19 |

In particular the three entries $k,X,ZU$ alone would balance at $1+2+3=0+4+2$. In the combined space $ZU-2639Zk=14880z^3$ raises one finite weight from two to three at unchanged real weight. Neither of the single-polynomial and two-dimensional obstructions of Section 6 precludes this gain.

[SixFrame.lean](../checks/ray24/SixFrame.lean) verifies the deep-form identity and (8) from the indicated divisibility and windows. [six_frame.py](../checks/ray24/six_frame.py) checks the changes of coordinates, numerical constants and the two local charts of Section 3b.

### Uniform nonvanishing and the scale of the relation lattice

For every nonzero $b\in\mathbb Z^6$,
$$
 b\cdot v=0\quad\Longrightarrow\quad \|b\|_\infty\ge z/100. \tag{8}
$$
Suppose $H=\|b\|_\infty<z/100$. Write the relation as
$$
 a k+b' X+Z(c k+d z+e X+f ZU)=0.
$$
Squaring $ak\equiv-b'X\pmod Z$ and using $X^2+31k^2\equiv0\pmod{Z/4}$ gives $Z/4\mid a^2+31(b')^2$. But $32H^2<Z/4$, so $a=b'=0$. After division by $Z$ the last term, if present, has absolute value at least $14880z^3$, while the others have sum of absolute values at most $H(7z+139z^2)$. Thus $f=0$. Then $|X|>119z^2$ forces $e=0$. Finally $z\mid c$ by coprimality, so $c=d=0$.

This scale is sharp up to absolute constants. The vector $v$ is primitive since $\gcd(k,z)=1$, and $\|v\|_\infty<31000z^5$. Its rank-five integral annihilator has Euclidean covolume $\|v\|_2$ by extending a basis with a vector pairing to one. Minkowski's second theorem with the Euclidean ball and (8) bound every successive minimum above by a fixed multiple of $z$. In particular a bound of mere order $z$ on the coefficients, with no control of the constant, would not suffice. The relation $z(Zk)-kz^3=0$ already has that order.

**Unconditional consequence.** The ordinary nonarchimedean Subspace Theorem now proves finiteness in a single application with no descent on the exceptional loci. The normalized product estimate is given below. Any finite list of exceptional hyperplanes can be taken over $\mathbb Q$ by taking components in a field basis on rational inputs. If the list is given, (8) gives the entire search range directly. Qualitative finiteness alone supplies no such list.

### Removing the dependence on the curve degree for linear relations in the fibre

There is also a nonvanishing statement with no restriction on the degree in $Z$. Let $P,Q,R$ be integral polynomials of any degrees, not all zero, and $H$ the maximum absolute value of their coefficients. Then
$$
 P(Z)k+Q(Z)X+zR(Z)=0\quad\Longrightarrow\quad 32H^2\ge z. \tag{9}
$$
Cancel the largest common power of the indeterminate. Modulo $z$ one obtains $z\mid P(0)^2+31Q(0)^2$. If $32H^2<z$ then both constants vanish. Reduction modulo $Z$ now gives $z\mid R(0)$, also impossible. In the coordinates of Section 3 this applies to $P(T)+xQ(T)+yR(T)$ since $T=Z$. Thus all sections linear in $(1,x,y)$ over the base admit a common coefficient bound, even as the degree on the base grows. General equations (6) may have higher fibre degree.

One can also repeat the two-triple construction. For $n\ge1$ take $Z^i k,Z^i X$ for $0\le i\le n$, $Z^i z^3$ for $0\le i<n$ and $Z^{n+1}U$. The $3n+3$ coordinates are independent as functions on the surface by the nonsquareness of the quadratic in $k$ defining $X^2$ and comparison of coefficients. Replace the $Z^iX$ by $Z^ig_s$. The transformation has determinant $(8s)^{n+1}$, using $Z^{i+1}U=2639Z^{i+1}k+14880Z^i z^3$ for $i<n$. The $k$ columns lose $n+1$ units, the $X$ columns gain $2(n+1)$, the $z^3$ columns balance and the last column loses one. The net gain is $n$. Any relation of coefficient maximum $H$ gives a nonzero triple in (9) with coefficient maximum at most $14880H$. Increasing $n$ preserves nonvanishing but raises the dimension of the subspace input.

The [minimal dimension theorem](a2-ray24-minimal-frame.md) rules out
positive gain through dimension five for fixed functions of arbitrary
degree on the surface. At dimension six it forces exactly the frame
of Section 3a up to a common power of $z$ and a change of basis.

The [optimal chain theorem](a2-ray24-optimal-chains.md) shows that
a positive gain $D$ in any rational space linear in $1,k,X$ over
$\mathbb Q[z]$ requires at least $3D+3$ coordinates. Equality forces
the list above up to a common power of $z$ and a constant change of
basis, including for spaces mixing even and odd parts in $X$.

### A quantitative single-target transference statement

Here is an explicit specialization of the lattice step of [OpenAI, *Vojta's conjecture and strong Bombieri–Lang*, Lemma 7.1](https://raw.githubusercontent.com/openai/math/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf). For $v$ as above and any integer $t\ge 10^4z^6$, there are six independent integral rows $r_i$ satisfying
$$
 r_i\equiv u_i v\pmod t,\qquad \|r_i\|_2\le 100\cdot6^6 t/z.
$$
Indeed the dual of $\Lambda=\mathbb Z v+t\mathbb Z^6$ consists of $b/t$ with $t\mid b\cdot v$. If $\|b\|_2<z/100$, Cauchy–Schwarz gives $|b\cdot v|<t$ and (8) forces $b=0$. The first dual minimum is at least $z/(100t)$. The transference bound $\lambda_6(\Lambda)\lambda_1(\Lambda^*)\le 6^6$ follows by multiplying the two Minkowski second-theorem estimates and using $\lambda_j(\Lambda)\lambda_{7-j}(\Lambda^*)\ge1$ for the other five pairs. In particular at every prime not dividing the nonzero row determinant these rows detect every nonzero linear coefficient vector by at least one nonzero pairing.

The distinction from the polynomial test in §§6–7 of that proof is essential. Products of the six entries already satisfy quadratic relations, for example $v_1v_5=v_2v_3$ in one-based indexing. No transference assertion with a growing saving can hold for the full list of quadratic monomials with this relation present. Projecting to independent classes requires control of the eliminated equation on that quotient. The linear argument alone does not supply the Witt-jet certificate of Proposition 7.3.

### A fixed list with height zero and the remaining threshold

Put $K=\mathbb Q(s)$ and change coordinates to
$$
 w=(248^2 k,\ 248\cdot 8sX,\ 248\cdot2639 Zk,\ 248\cdot14880z^3,\ 2639\cdot 8sZX,\ 2639Z^2U).
$$
At infinity use all six coordinates. At a place above $2$ or $5$ keep coordinates $1,3,4,6$ and replace $2,5$ by
$$
 w_1\pm w_2-w_3-w_4=248g_{\pm s},\qquad
 w_3\pm w_5-w_6=2639Zg_{\pm s}.
$$
Use the matching sign for both. Thus the whole list consists of ten forms with entries $0,1,-1$. Both replacement matrices have determinant one, and the list height in [Alpöge's announced statement](https://alpo.ge/statements_only.tar.gz) is exactly zero.

Let $L=\log z$ and $h$ denote absolute logarithmic projective height. Every coordinate is integral. The norm of the common coordinate ideal is at most $(248\cdot14880)^2$ by the first and fourth entries and $\gcd(k,z)=1$, since $248\mid14880$. The last coordinate exceeds $2639\cdot14880z^5$. Every coordinate is bounded in absolute value at infinity by $10^9 z^{w_i'}$, using the real weights in the table. Consequently
$$
 5L\le h(w)\le5L+9\log10.
$$
For the product $\mathcal P$ of the normalized forms in the announced statement (complex place counted twice, both places above each decimal prime), the raw archimedean product is at most $(10^{54}z^{18})^2$, the raw finite product at most $(400^2z^{-19})^2$. Normalizing gives the factor $e^{-12h(w)}$ times a product of twelfth powers of the finite coordinate norms outside the decimal primes, hence at most $e^{-12h(w)}$. Thus for $E\ge225001$,
$$
 \mathcal P\le 10^{120} z^{-2}e^{-12h(w)}
 \le \exp\big(-2(6+1/6)h(w)\big). \tag{10}
$$

**No small exceptional hyperplane.** Every nonzero $y\in K^6$ annihilating $w$ has
$$
 h(y)\ge L-12\log10. \tag{11}
$$
Indeed put $I=\sum_i y_i\mathcal O_K$. The inverse fractional ideal has complex lattice area $\sqrt{31}/(2N I)$. By the planar Minkowski theorem there is a nonzero $\beta\in I^{-1}$ with $|\beta|\le 4/\sqrt{N I}$. Thus the entries of $\beta y$ are integral and of size at most $4e^{h(y)}$. Multiply them by the respective diagonal coefficients of $w$ in terms of $v$, each of modulus less than $10^7$. Taking coordinatewise traces, if necessary after multiplying by $s$, gives a nonzero integral relation on $v$ with maximum coefficient below $10^9e^{h(y)}$. The two traces separate elements of $K$. Apply (8).

It follows that the coefficient conclusion $h(y)\le4^6\cdot7^2=200704$ of the announced statement is already impossible over the **whole** unverified range. This calculation is unconditional. The missing input is the implication from (10) to a short relation at these heights. More precisely it suffices to prove that implication on this fixed list and these inputs with $h(w)\ge 5\cdot225001\log10$ and even the weaker conclusion $h(y)\le (h(w)-200)/5$.

**Conditional numerical consequence.** Assuming only the statement in `EffectiveSubspace.lean`, with its threshold as printed, take dimension $6$, list length $10$, field degree $2$, parameter $5$. Put
$$
 B_6^*=2^{272^{88}\cdot3^7\cdot6^6\cdot5^7}.
$$
The strict threshold holds when $5L>B_6^*(1+\log31+2\log10)$. Combining (10), (11) and the finite certificate gives $E<B_6^*<2^{2^{755}}$. This removes both the high-dimensional cubic and the separate integral-point bound from the conditional reduction. It does not give a practical search interval. The later verification record is linked in Section 2.

### An elementary constraint across exponents

On a fixed sign branch take six candidate exponents $E_1\le\dots\le E_6$. If their rows $v$ have nonzero determinant, the weight table gives
$$
 5E_1+2E_2+E_3-2E_5-5E_6\le 30.
$$
Indeed the determinant at infinity is at most $6!\cdot6^2\cdot139^2\cdot31000$ times ten to the increasing real weight sum paired with the increasing exponents. After the two replacements the determinant at each decimal prime has valuation at least the decreasing finite weight sum paired with the increasing exponents, less offsets $8$ at $2$ and $4$ at $5$. Undo the determinant factor $1984=2^6\cdot31$, losing six more at $2$. These bounds give the displayed inequality by the product formula. In particular $8E_1-7E_6>30$ forces a common hyperplane. This improves the elementary cubic window of Section 2 while leaving the possible first exponent unconstrained.

---

<a id="stop-avoidance"></a>
## 3b. Polynomial avoidance at the Euclidean stop

This argument concerns points **before** the last equality in Section 1. It uses the ordinary number-field Subspace Theorem, independently of the December 2026 announcements. All thresholds in this section are qualitative unless stated otherwise.

Call $(E,k,X)$ a preliminary point if $z=10^E$, $\gcd(k,10)=1$, $5z<k<6z$, $|X|<139z^2$ and
$$
 X^2\equiv (A z^2-31)k^2\pmod{z^3},\qquad A=2639/4.
$$
The right side is integral. Each reconstructed Euclidean pair in the original box with the required coprimalities satisfies this congruence, since $N\equiv tk\pmod{20z^3}$ in the notation of Section 1. Equivalently one can start from the modular roots and the box, without a continued fraction. Neither $P=0$ nor the third-block window is used.

**Theorem.** For every fixed $d$ there is a $\delta_d>0$ such that, for all sufficiently large preliminary points, any nonzero integral polynomial $H$ of degree at most $d$ vanishing at $(z,k,X)$ has maximum coefficient at least $z^{\delta_d}$. In particular there is no fixed exceptional curve or surface containing infinitely many preliminary points.

There is a local version. Put
$$
 t=z^{-1},\quad x=k/z,\quad y=X/z^2,\qquad
 u_s=y-stx,\quad v_s=t u_s+\lambda_s x,\qquad
 s^2=-31,\quad \lambda_s=-A/(2s).
$$
These $x,y,t$ are local notation for this proof. Use $(x,y)$ at infinity and $(u_s,v_s)$ at a place above $2,5$, choosing the matching sign of $s$. On any sequence with $E\to\infty$, a nonzero polynomial in the corresponding pair of fixed bounded degree with coefficients in $K=\mathbb Q(\sqrt{-31})$ of individual logarithmic heights $o(\log z)$ has absolute value at least $z^{-o(1)}$ there. Use absolute values extending the rational ones. The coefficients may depend on the point.

### Two consequences for the first-pair tests

For the reconstructed pairs of Section 1 put $m=P/(40z^3)\in\mathbb Z$. For every $\epsilon>0$ and all sufficiently large such pairs,
$$
 |m|\ge z^{1-\epsilon},\qquad \gcd(m,z)\le z^\epsilon. \tag{12}
$$
Indeed
$$
 1240m/z=y^2-Ax^2-3720x+c_0+31t^2x^2.
$$
Apply the archimedean assertion to the polynomial independent of $t$ and absorb $O(z^{-2})$. At the finite places $X-sk$ has valuation at least $2E-3$ at $2$ and $2E$ at $5$, by factoring $X^2+31k^2$. The exact identity
$$
 k(8s v_s-14880)=4960m-4\big((X-sk)^2+c_0z^4\big)/z^3
$$
has an error of valuation at least $E-O(1)$. Since $k$ is a unit, the local assertion gives $\min(v_p(m),E)=o(E)$ at each prime, proving the second claim. In particular even a power saving on the size of the residual, or a positive fraction of the remaining decimal precision, can occur only finitely often.

More explicitly, in the notation of the original Euclidean test,
$$
 125 k_-m\equiv248z(R+9k_-)\pmod k.
$$
This follows from $uk_-\equiv-1$, $R\equiv-Bu$ and the formula for $P\bmod k$ in Section 1. The exact stop equality forces $m=0$ by the box bound. The obstruction in (12) is simultaneous across all choices of $j$. It supplies no numerical starting exponent.

### Step 1. Passing to a field of small coefficients

We give the details of the use of moving coefficients to specify the quantifiers. Take any sequence of preliminary points with $E\to\infty$ and pass to a subsequence fixing the signs. Work modulo a nonprincipal ultrafilter on the indices. Write $L=\log z$. Let $F$ be the subfield of rational sequences of logarithmic height $o(L)$ along the ultrafilter. It is a field by the height inequalities for sums, products and inverses. The small $K$-valued sequences form $F(s)$, by taking the two rational coordinates using conjugation. The element $t$ is transcendental over $F(s)$, since the root height bound for a nonzero fixed-degree polynomial with small coefficients would give $h(t)=o(L)$, whereas $h(t)=L$. All uses of $o(L)$ below are along this ultrafilter. A finite list of asserted equalities and strict inequalities holds simultaneously on a set in it.

Here is the precise Subspace Theorem consequence that we use. Suppose $b_1,\ldots,b_l$ are $K$-valued sequences independent over $F(s)$, each of height $O(L)$. Assume their coordinate maximum contributes $o(L)$ to the sum of positive log norms outside the archimedean and decimal places. At each of those distinguished places take an invertible frame of $l$ linear forms with coefficients in $F(s)$. With the ordinary absolute values and weights $n_v=[K_v:\mathbb Q_v]/[K:\mathbb Q]$, one has
$$
 \sum_v n_v\sum_{j=1}^l\log|L_{vj}(b)|_v\ge -o(L), \tag{13}
$$
where the sum is over the distinguished places.

For completeness, suppose there is a loss $-\eta L$ for some fixed $\eta>0$. Let $D_i$ be the dimension over $K$ of the span of products of at most $i$ of the finitely many frame coefficients, including $1$. It grows at most polynomially, so $D_{i+1}/D_i$ can be taken arbitrarily close to one. Extend a basis through degree $i$ to one through $i+1$, and use the $lD_{i+1}$ products of the latter basis with the $b_j$ as coordinates. These products are independent over $K$. At each place the $D_i$ basis multiples of the original frame are fixed $K$-linear forms on the enlarged coordinates, jointly independent by invertibility of the frame over $F(s)$. Complete with coordinate forms. The log product is at most $-D_i\eta L+O(l(D_{i+1}-D_i)L)+o(L)$, with the constant in the $O$ term independent of $i$ because for each fixed $i$ all basis factors have height $o(L)$. The outside contribution is still $o(L)$, and the projective log height is at most $C L+o(L)$ for fixed $i$. Choosing the ratio first, this contradicts the ordinary [number-field Subspace Theorem](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf). In normalized form, division by the local coordinate maxima contributes the negative of the dimension times the projective height up to $o(L)$ from outside. A finite union of fixed proper subspaces would give a fixed relation along the ultrafilter. Dimension one follows directly by the product formula. This proves (13).

### Step 2. The two polynomial changes of basis

At a chosen finite place the congruence gives $X-(s-\lambda_s z^2)k$ valuation at least $3E-O(1)$. Indeed the square of $s-\lambda_s z^2$ agrees with $Az^2-31$ modulo $z^3$ up to bounded denominators, and the opposite factor has valuation at most one. Thus $u_s=(X-sk)/z^2$ and $v_s=(X-sk+\lambda_s z^2k)/z^3$ are bounded there. The real pair is bounded as well. Crucially
$$
 \binom{u_s}{v_s}=B_s(t)\binom{x}{y},\qquad
 B_s(t)=\begin{pmatrix}-st&1\\ \lambda_s-st^2&t\end{pmatrix},
 \qquad \det B_s=-\lambda_s\ne0.
$$
Both $B_s$ and its inverse are polynomial in $t$. Let $M$ be the column of all monomials in $(x,y)$ of total degree at most $d$, including one, with $r$ entries. Write $M_s=B_{s,d}M$ for the corresponding monomials in $(u_s,v_s)$. Both transformation matrices in either direction have degree at most $D=2d$ in $t$.

### Step 3. The degree lost by taking a quotient

Let $W\subset F(s)(t)^r$ be the row space of all relations on $M$, of dimension $q$. It is defined over $F(t)$ since $t,x,y$ are rational sequences. Set $W_s=W B_{s,d}^{-1}$, the relations on $M_s$. For a row space $V$ use a polynomial basis of $V\cap F(s)[t]^r$ with independent leading coefficient rows. Such a basis exists by starting with a module basis over the polynomial PID and cancelling any dependent leading row by polynomial multiples of the others, lowering the sum of degrees. Its rows at zero are independent too, since a combination divisible by $t$ can be divided by $t$ within the saturated module. A combination with polynomial multipliers has degree the maximum of the terms' degrees. In particular, if the basis degrees are $d_i$, the space of rows of degree at most $N$ has dimension $q(N+1)-\sum_i d_i$ for all large $N$. Write $b=\sum_i d_i$ for $W$ and $b_s$ for $W_s$. The two values $b_s$ are equal by conjugation.

Take the list $t^j M$, $0\le j\le N$, for fixed large $N$, and pass to its quotient by all relations over $F(s)$. This quotient has dimension $(r-q)(N+1)+b$. An independent coordinate sublist meets the hypotheses on inputs in (13), since only decimal denominators occur. We compute upper bounds for the log products of frames on this quotient in units of $\log|t|_v$.

* At infinity the ambient weights are $j$ with multiplicity $r$, and $\log|t|_\infty=-L$. Eliminate pivots at the **lowest** degrees of the shifts $t^j f_i$ of the module basis of $W$, for $0\le j\le N-d_i$. The independence at zero makes those pivots available. The retained weight sum is
$$
 (r-q)N(N+1)/2+bN+O(1).
$$
* At a finite place use all $t^j M_s$ up to $J=N-D$, then complete to an ambient basis with $rD$ original coordinate rows. The former rows have weights $j$. The latter have weight at most $N+D$ since $M=B_{s,d}^{-1}M_s$. In the first block the relations are exactly those of $W_s$ of degree at most $J$. Eliminate pivots at the **highest** degrees, using the independent leading rows. For each basis degree $e_i$ of $W_s$ the deleted weights are $e_i,e_i+1,\ldots,J$. The remaining relations project independently to the last block, so one deletes $qD-b+b_s$ more pivots there. The upper bound for the retained weight sum is
$$
 (r-q)J(J+1)/2+O(1)+\big((r-q)D+b-b_s\big)(N+D)
 =(r-q)N(N+1)/2+(b-b_s)N+O(1).
$$

All $O(1)$ terms here are independent of $N$. Basis changes in the quotient have small coefficients for each fixed $N$, so evaluating the retained rows uses legitimate frames in (13). The weighted sum of $\log|t|_v$ at the decimal places is $L$. Combining the estimates gives an upper bound $(-b_sN+O(1))L+o(L)$. Taking $N$ sufficiently large before applying (13) forces $b_s=0$. Thus at both signs the relation spaces have constant bases over $F(s)$.


### Step 4. No nonzero constant relation space

Write $h=2s/\lambda_s\ne0$. The transition from one sign to the other is
$$
 B_{-s}B_s^{-1}=M(t)=
 \begin{pmatrix}
  1-ht^2 & ht\\
  2t-ht^3 & ht^2-1
 \end{pmatrix}.
$$
If $U_s$ denotes the constant relation space in variables $(u_s,v_s)$, the substitution by $M(t)$ takes $U_{-s}$ onto $U_s$ after extending scalars to $F(s)(t)$. Since the entries are polynomial and both spaces are constant, specialization at $t=0$ still takes the first onto the second (the specialization is invertible). Hence $U_s$ is stable under substitution by
$$
 G(t)=M(0)^{-1}M(t)=
 \begin{pmatrix}1-ht^2&ht\\ -2t+ht^3&1-ht^2\end{pmatrix}.
$$
It is stable under the infinitesimal substitutions associated to the coefficients of $G'(t)G(t)^{-1}$, by differentiating the substitution and composing with its inverse. The constant and quadratic coefficients of this matrix are
$$
 \begin{pmatrix}0&h\\-2&0\end{pmatrix},
 \qquad
 \begin{pmatrix}0&h^2\\h&0\end{pmatrix}.
$$
They span both off-diagonal directions. Thus $U_s$ is stable under $u\partial_v$ and $v\partial_u$, and under their commutator $u\partial_u-v\partial_v$. If $U_s$ is nonzero, take a polynomial of highest occurring total degree $j$. Project to a weight of the commutator occurring in its degree-$j$ part by polynomial interpolation. This isolates one monomial $u^a v^{j-a}$ in that degree. Applying $(u\partial_v)^{j-a}$ kills every lower term of that same weight and produces a nonzero multiple of $u^j$. This is impossible since $u_s=(X-sk)/z^2\ne0$, including when $j=0$. Therefore $q=0$.

We have proved algebraic independence of $x,y$ over $F(s)(t)$. If the asserted coefficient bound failed, choose points tending to infinity with coefficient logarithms at most $L/i$ at the $i$th point. Substituting $z=1/t$, $k=x/t$, $X=y/t^2$ produces a nonzero relation, a contradiction. The same proof permits fixed finite supports of Laurent monomials.

### Step 5. Local saving at one point of the frame

With no relations, keep the same ambient bases of Step 3. At the chosen place replace one monomial in each full block by the specified polynomial, choosing a column with nonzero coefficient. A saving of $\epsilon L$ in its value would save $\epsilon L$ in each such block, up to the fixed local normalization factor. Other places use the previous frames. The total boundary error is $O(1)L$ independently of $N$, since now $q=0$. Choosing $N$ large gives a contradiction to (13). If the offending place varies one first fixes it on a subsequence. This proves the local assertion.

This proof handles an arbitrary fixed degree without first finding the exceptional polynomials. The selection of a fixed subspace in (13) is ineffective. In particular (12) cannot be applied at the first unverified exponent without a quantitative replacement for that step.

---

## 4. Cayley Four-Nodal Cubic Surface, Blowups of $\mathbb{P}^2$, and Effective Vojta Reduction

Put $`r_{\pm} = \frac{-7440 \pm \frac{11904}{5}\sqrt{51}}{2639}`$ for the roots of $q_0(x) = a_0 x^2 + b_0 x - c_0 = 0$, and $L = \mathbb{Q}(\sqrt{-31}, \sqrt{51})$.

**Theorem (Cayley $4$-nodal structure and exact $+\frac{1}{3}$ Vojta violation on the $8$-point blowup $`\mathcal{S}_1`$).**

**1. Cayley $4$-nodal cubic and Cremona model in $\mathbb{P}^2$.** The projective cubic surface $\mathcal{S} : v_2 v_0^2 + 31 v_2 v_1^2 - a_0 v_1 v_2^2 - b_0 v_1 v_2 v_3 + c_0 v_1 v_3^2 = 0 \subset \mathbb{P}^3$ is normal with singular locus consisting strictly of four isolated ordinary double points ($A_1$ nodes):

$$
P_{\pm} = [\pm s : 1 : 0 : 0], \qquad Q_{\pm} = [0 : 0 : r_{\pm} : 1].
$$

Its four tetrahedral face planes $w_0 = v_0 - s v_1$, $w_1 = v_0 + s v_1$, $`w_2 = v_2 - r_{+} v_3`$, $`w_3 = v_2 - r_{-} v_3`$ satisfy the Cayley identity $`\frac{a_0}{2 s}\bigl(\frac{1}{w_0} - \frac{1}{w_1}\bigr) - \frac{r_{+}}{r_{+} - r_{-}} \frac{1}{w_2} + \frac{r_{-}}{r_{+} - r_{-}} \frac{1}{w_3} = 0`$, inducing the Cremona birational isomorphism $\Phi : \mathcal{S} \dashrightarrow \mathbb{P}^2 = \lbrace y_0 + y_1 + y_2 + y_3 = 0 \rbrace$ sending every $r = 24$ solution to

$$
Q = \left[\frac{a_0}{2 s}(X + s k) : -\frac{a_0}{2 s}(X - s k) : -\frac{r_+ a_0}{r_+ - r_-}(k - r_- z) : \frac{r_- a_0}{r_+ - r_-}(k - r_+ z)\right],
$$

with $\frac{y_0 y_1}{y_2 y_3} = \frac{816}{31} z^2$ and $`r_{-} y_2 + r_{+} y_3 = \left(\frac{744}{5}\right)^2 z`$.

**2. Critical Vojta balance on the minimal resolution $(\widetilde{\mathcal{S}}, D)$.** Let $\pi : \widetilde{\mathcal{S}} \to \mathcal{S}$ resolve the four $A_1$ singularities (equivalently blowing up $\mathbb{P}^2$ at the six vertices $`V_{ij} = \lbrace y_i = y_j = 0 \rbrace`$ of a complete quadrilateral, so $`K_{\widetilde{\mathcal{S}}} = -\pi^\ast  H`$ and $`K_{\widetilde{\mathcal{S}}}^2 = 3`$), and take the strict normal crossings divisor $`D = \widetilde{L}_{\infty} + E_{P_{+}} + E_{P_{-}}`$, where $`\widetilde{L}_{\infty} = E_{23}`$ is the strict transform of $`L_{\infty} = \lbrace v_0 = v_1 = 0 \rbrace`$ and $`E_{P_{+}} = \widetilde{L}_1`$, $`E_{P_{-}} = \widetilde{L}_0`$. Because $\gcd(X, k) = 1$ prevents hitting $`L_{\infty}`$ at finite primes and $\gcd(z, q) = 1$ at primes $q \nmid 10$ prevents hitting $`P_{\pm}`$, every $r = 24$ solution is strictly $S$-integral ($N_S(D, P) = 0$) for $`S = \lbrace \infty_K, \mathfrak{p}_2, \bar{\mathfrak{p}}_2, \mathfrak{p}_5, \bar{\mathfrak{p}}_5 \rbrace`$. Using $K$-normalized logarithmic heights ($[K : \mathbb{Q}] = 2$ times absolute Weil height), $`h_{H, K}(P) = 6 \log z + O(1)`$, $`h_{K_{\widetilde{\mathcal{S}}}, K}(P) = -6 \log z + O(1)`$, $`m_{\infty_K}(\widetilde{L}_{\infty}, P) = 2 \log z + O(1)`$, and $`m_{2, 5}(E_{P_{+}} + E_{P_{-}}, P) = 4 \log z + O(1)`$, balancing critically:

$$
m_{S, K}(D, P) + h_{K_{\widetilde{\mathcal{S}}}, K}(P) = O(1).
$$

**3. Two-point blowup $`\mathcal{S}_1`$ ($8$-point blowup of $\mathbb{P}^2$) breaks the balance.** Blowing up the two smooth points $`R_{\pm}`$ along local coordinates $(v_2, z/k)$ on $`E_{P_{\pm}}`$ (in $\mathbb{P}^2$, $`R_{+} = \lbrace y_1 = 0 \rbrace \cap \lbrace r_{-} y_2 + r_{+} y_3 = 0 \rbrace`$ and $`R_{-} = \lbrace y_0 = 0 \rbrace \cap \lbrace r_{-} y_2 + r_{+} y_3 = 0 \rbrace`$) yields $`\pi_1 : \mathcal{S}_1 \to \widetilde{\mathcal{S}}`$ ($`K_{\mathcal{S}_1}^2 = 1`$), boundary $`D_1 = \pi_1^\ast  D = \widetilde{L}_{\infty} + \widetilde{E}_{P_{+}} + \widetilde{E}_{P_{-}} + F_{+}^{(1)} + F_{-}^{(1)}`$, and $`K_{\mathcal{S}_1} = \pi_1^\ast  K_{\widetilde{\mathcal{S}}} + F_{+}^{(1)} + F_{-}^{(1)}`$. Solutions remain strictly $S$-integral ($N_S(D_1, P) = 0$), while proximity $`\mathrm{dist}_p(P, R_{+}) = \max(\lvert z^2 \rvert_p, \lvert z/k \rvert_p) = p^{-E}`$ yields $`h_{F_{+}^{(1)} + F_{-}^{(1)}, K}(P) = 2 \log z + O(1)`$, creating an exact $+\frac{1}{3}$ Vojta violation:

$$
m_{S, K}(D_1, P) + h_{K_{\mathcal{S}_1}, K}(P) = h_{K_{\mathcal{S}_1} + D_1, K}(P) = 2 \log z + O(1) = \frac{1}{3} h_{H, K}(P) + O(1).
$$

(Independently on $\mathbb{P}^2$ in absolute heights: $`h_{\mathbb{P}^2}(Q) = 2 \log z`$, $`h_{E_{23}}(Q) = \log z`$, $`h_{E_{02} + E_{03} + E_{12} + E_{13}}(Q) = 2 \log z`$, $`h_{E_{01}}(Q) = 0`$, $`h_{F_{+}^{(1)} + F_{-}^{(1)}}(Q) = \log z`$, while $`K_{\widetilde{\mathcal{S}}} + D \sim -H_{\mathbb{P}^2} - E_{01} + 2 E_{23}`$ contributes $O(1)$, again giving $`h_{K_{\mathcal{S}_1} + D_1}(Q) = \log z + O(1) = \frac{1}{3} h_H(P) + O(1)`$.) Deeper infinitely near points hit corners $`\widetilde{E}_{P_{\pm}} \cap F_{\pm}^{(1)}`$, preserving $`K + D_{\mathrm{red}}`$, so $+\frac{1}{3}$ is optimal.

**4. Log Kodaira dimension and placement.** The open affine surface $U = \mathrm{Spec} \mathbb{Q}[z, z^{-1}, k, X] / (X^2 - F)$ fibers as Pell conics over $`\mathbb{G}_m`$, so $\bar{\kappa}(U) = -\infty$. Moreover, any unit $A(z, k) + X B(z, k) \in \mathcal{O}(U)^{\times}$ satisfies norm $A^2 - F B^2 = \lambda z^m$; because $a_0 z^2 - 31$ is non-square in $\overline{\mathbb{Q}}(z)$, $B = 0$, forcing unit rank $1$ ($\mathcal{O}(U)^{\times} / \overline{\mathbb{Q}}^{\times} = \langle z \rangle \cong \mathbb{Z}$) and precluding nonconstant morphisms to $\mathbb{P}^1 \setminus \lbrace 0, 1, \infty \rbrace$ or hyperbolic curves. This makes $r = 24$ a direct Cayley-surface twin to Silverman's (2005) blowup formulation for effective $\gcd(2^n - 1, 3^n - 1)$.

**Corollary (Conditional effective closure under Effective Vojta).** Assuming the Effective Vojta Main Conjecture on $`(\mathcal{S}_1, D_1)`$ (with $\varepsilon = 1/6$ against the big divisor $\pi_1^\ast\pi^\ast  H$, yielding a computable exceptional curve locus $`Z \subsetneq \mathcal{S}_1`$ and constant $C$ such that $`m_{S, K}(D_1, P) + h_{K_{\mathcal{S}_1}, K}(P) \le \frac{1}{6} h_{H, K}(P) + C`$ outside $Z$) and Effective Mordell for curves of genus at least $2$ (implied by Effective Vojta), the $r = 24$ ray is algorithmically decidable: points off $Z$ satisfy $E \le C / \log 10 + O(1)$, genus $\le 1$ components of $Z$ are solved unconditionally above, and genus $\ge 2$ components by Effective Mordell.

All Cayley surface identities, Cremona coordinates, blowup points $`R_{\pm}`$, and the $+\frac{1}{3}$ height defect are symbolically verified in [cayley_vojta.py](../checks/ray24/cayley_vojta.py).

### Discriminant cost of the two natural Mordell covers

Write $b(z)=a z^2-31$ with $a=816$ or $2639/4$. For $E=3n+e$, $0\le e<3$, adjoining $\sqrt{b(z)}$ gives a point with $t=10^n$ on the fixed genus-two curve $C_{a,e}: Y^2=a10^{2e}t^6-31$. The polynomial has six simple roots. For every $E\ge3$ the point has degree exactly two over $\mathbb Q$, since $S_E\equiv2\pmod3$ and $d\equiv8\pmod{13}$. These points exist for every exponent, including those excluded by the original integer windows.

Let $F_E=\mathbb Q(\sqrt{b(z)})$. Under rational $abc$, its logarithmic root discriminant satisfies

$$
\frac12\log |\mathrm{disc}(F_E)|=(1+o(1))\log z.
$$

Indeed, $31+b(z)=az^2$ is a coprime triple with the primes of $31az^2$ in a fixed finite set. For each $\eta>0$, $abc$ gives $\log\mathrm{rad}(b(z))\ge 2\log z/(1+\eta)-O_\eta(1)$. Writing $b(z)=D u^2$ with $D$ squarefree gives $\mathrm{rad}(b(z))^2\le D b(z)$ and $D\le b(z)$. Letting $\eta$ tend to zero gives the assertion. On the smooth projective curve let $\pi$ be the map to $t$ and $B=\pi^{-1}(\{0,\infty\})_{\mathrm{red}}$. The canonical class is $\pi^*\mathcal O(1)$ and $B\sim\pi^*\mathcal O(2)$. Consequently $h_{K_C+B}=3h(t)+O(1)=\log z+O(1)$. The quadratic discriminant pays the entire leading term in the curve's Vojta inequality, including ramification. For either cover the extension also costs as much, to leading order, as the eight-point blowup defect in absolute height.

More precisely, $b(z)\equiv1\pmod4$, so $D\equiv1\pmod4$ and $\mathrm{disc}(F_E)=D$. The height left after subtracting the discriminant term is $\log u+O(1)$. The radical estimate above gives $\log u=o(\log z)$.

There is a separate obstruction to an algebraic descent from one exponent progression to another. The generic fibre at $z$ is birational to the conic $U^2+V^2=S(z)=816z^2-31$, by $U=X/k$ and $V=744z^2/(5k)-25z/2$. Take distinct pairs $(a,m),(b,n)$ with $a,b\in\mathbb Z$ and $m,n>0$. In the function field of the source conic at $z=10^a t^m$, the target conic at $z'=10^b t^n$ has no rational point. To see this, take the positive algebraic root $t_0$ of $S(10^b t^n)$. A common root with the source would give $(31/816)^{m-n}=10^{2(bm-an)}$, forcing $m=n$ by the $31$-adic valuation and then $a=b$. The source fibre at $t_0$ is therefore smooth and geometrically integral. Its function field contains no square root of $-1$, since its constant field $\mathbb Q(t_0)$ is real and relatively algebraically closed. Along this fibre every nonzero sum of two squares has even valuation, whereas $S(10^b t^n)$ has valuation one. This rules out a uniform rational transfer between distinct progressions. A descent defined only on the primitive integer solutions would require additional arithmetic input.

---

## 5. Gaussian Descent and Bi-Quaternionic Division-Algebra Lifts $`B_{377}, B_6`$

<a id="a2-g25"></a>
## A2-G25. Gaussian Descent, Synchronized Quaternion Division-Algebra Lifts, and the Local–Global Boundary

Dependencies: [A2-G15](a2-special-denominators.md#a2-g15), [A2-G16](a2-special-denominators.md#a2-g16), [A2-G20](a2-special-denominators.md#a2-g20), $3 \le E \le 12$ finite certificates; external inputs [Zhi-Hong Sun's quartic reciprocity](https://www.impan.pl/shop/en/publication/transaction/download/product/83324) and [Calegari–Dimitrov–Tang Theorem 1.1](https://arxiv.org/abs/2510.04156).

Verification scripts: [quaternion_lifts.py](../checks/ray24/quaternion_lifts.py) and template table [lift_constants.csv](../checks/ray24/lift_constants.csv).

Write $z = 10^E$ ($E \ge 3$), $d = 2639 z^2 / 4 - 31$, $h = 25 z / 2$, $C = 744 z^2 / 5$, and $S = d + h^2 = 816 z^2 - 31$. Any $r = 24$ integer solution $(N, k, X)$ satisfies three structural mechanisms:

1. **Gaussian descent and rank $1$ genus criterion.** In $\mathbb{Z}[i]$, $V = C - h k + i X = \sigma_G g^2$ with $\mathrm{Norm}(g) = k$, $\sigma_G = m + i n \in \mathbb{Z}[i]$ ($m$ even, $n$ odd, $\mathrm{Norm}(\sigma_G) = S$), and $g = a + i b$ solving $`Q_{\sigma_G}(a, b) = (h + m) a^2 - 2 n a b + (h - m) b^2 = C`$. Every odd prime $p \mid d$ makes $`Q_{\sigma_G} \pmod{p}`$ rank $1$, forcing $(C a_p / p) = +1$; at $E = 13$, all $16$ orientations $\sigma_G$ fail at $p = 1069$, independently certifying $E = 13$ empty.
2. **Synchronized bi-quaternionic division-algebra lifts.** Over $L = \mathbb{Q}(\sqrt{-31}, \sqrt{51})$ ($Cl(L) = \mathbb{Z}/60 \times \mathbb{Z}/2$), stripping $2$- and $5$-powers lifts every candidate simultaneously into the indefinite division quaternion algebra $`B_{377} = (-31, 2639)/\mathbb{Q}`$ of discriminant $377 = 13 \cdot 29$ (with reduced norm a finite constant multiple of $z$ and lattice $\Lambda_E$ having all four successive minima $\lambda_1, \dots, \lambda_4 \asymp \sqrt{z}$) and into $B_6 = (-1, 51)/\mathbb{Q}$ of discriminant $6 = 2 \cdot 3$ (fixed constant reduced norm $31/m$). Fixed rational lift formulas and cyclic unit orbits in $B_6$ are effectively bounded.
3. **Quartic reciprocity and an unbounded positive reduced integer counterexample at $E = 3$.** Of $480$ principal-ideal templates $(f, t)$, dyadic Hilbert symbols leave $240$ locally admissible templates. Even after fixing one global $\sigma_G$ and one template, quadratic characters at $3, 17, 31$ match automatically via quartic reciprocity in $\mathbb{Q}(i)$. At $E = 3$, the second orbit of $\sigma_G = 7712 + 27505 i$ produces a positive, block-reduced global integer solution ($`\log_{10} k \approx 1440`$) satisfying $P(N, k, 10^3) = 0$, $93 \mid L$, all coprimality conditions, and all quaternion equations—violating only the upper archimedean window $k < 174 z / 31$.

---

### Gaussian Descent, Rank $1$ Test, and Independent $E = 13$ Failure

Since $\gcd(k, 310) = 1$, $3 \nmid N$, and $P \equiv 0 \pmod{3}$ give $\gcd(k, 3) = 1$, while $X \equiv N \pmod{2, 3, 5}$ and $X \equiv z k \pmod{31}$ force $\gcd(X, C) = 1$, the Gaussian integer $U = C + i X$ is primitive of norm $k(d k + 2 h C)$ with $\gcd(k, d k + 2 h C) = 1$ (since $2 h C = 3720 z^3$ only involves $2, 3, 5, 31$). Hence $U$ admits a divisor $g = a + i b$ of norm $k$ capturing the full exponent of $U$ at each prime dividing $k$. Putting $V = U - h k$ ($\mathrm{Norm}(V) = S k^2$, $g^2 \mid V$) and $\sigma_G = V / g^2 = m + i n$ gives $m$ even, $n$ odd (since $k \equiv 1 \pmod{4}$ and $V \equiv i \pmod{2}$), $\mathrm{Norm}(\sigma_G) = S$, and

$$
Q_{\sigma_G}(a, b) = (h + m) a^2 - 2 n a b + (h - m) b^2 = C, \qquad k = a^2 + b^2, \qquad X = \mathrm{Im}(\sigma_G g^2).
$$

For every odd prime $p \mid d$, $p \nmid C$ and $`-\det Q_{\sigma_G} = d \equiv 0 \pmod{p}`$ with trace $2 h \not\equiv 0 \pmod{p}$, making $`Q_{\sigma_G} \equiv a_p(a - \lambda b)^2 \pmod{p}`$ (where $a_p \in \lbrace h + m, h - m \rbrace$ is nonzero modulo $p$), forcing $(C a_p / p) = +1$. At $E = 13$, $S = 816 \cdot 10^{26} - 31 = (44^2 + 29^2)(150^2 + 7^2)(28865132657^2 + 21677911902^2)$ (all three factors Pocklington-certified prime), and every one of the $16$ parity-valid orientations $\sigma_G$ gives $(C a_p / 1069) = -1$ at $p = 1069 \mid d$.

---

### Synchronized Biquaternionic Lifts to $`B_{377}`$ and $B_6$

Put $s = \sqrt{-31}$, $r = \sqrt{51}$, $K = \mathbb{Q}(s)$, $F = \mathbb{Q}(r)$, $L = K F$, let $\sigma, \tau, \iota$ flip $s, r, i$ respectively, and write $\ast  = \sigma \tau$. With $C_r = 2976 / 5$, $`d_{\pm} = B/2 \pm C_r r`$, $`L_{\pm} = A k + d_{\pm} z`$, and $\delta = X - s k$, the factorization identity

$$
A \delta \bar{\delta} = z^2 L_+ L_-
$$

makes $(\delta, \bar{\delta}) = 1$ and $`(L_{+}, L_{-}) = 1`$ away from bounded primes and $\lbrace 2, 5 \rbrace$. Stripping $\gamma = \pi_2^{m_2} \pi_5^{m_5}$ with $m_2 = \lfloor (2E - 3)/3 \rfloor$ and $m_5 = \lfloor 2E / 3 \rfloor$ from the deep prime side leaves $`\beta_0 = \delta / \gamma \in \mathcal{O}_K`$. Decomposing $`I = (\beta_0, 20 L_{+})`$ in $Cl(L) = \mathbb{Z}/60 \times \mathbb{Z}/2$ yields elements $f \in F^{\ast}$, $t \in K^{\ast}$ from a finite table and $`u \in \mathcal{O}_L`$ with $\lvert u \rvert = O(\sqrt{z})$ solving

$$
u u^{\sigma} = f L_+, \qquad u u^{\tau} = t \frac{\delta}{\gamma}, \qquad N_F(f) = \frac{\nu}{A} N_K(t), \quad \nu = \frac{z^2}{N_K(\gamma)}.
$$

Writing $f^{-1} = m + n r$ and $u = a + b r$ ($a, b \in K$) produces $`v = a + (m/n) b + (b/n) j \in B_{377} = (-31, \Delta) \cong (-31, 2639)`$ of reduced norm $\mathrm{Nrd}(v) = (C_r / n) z$. Because $`B_{377}`$ is a division algebra ramified at $13$ and $29$ (split over $\mathbb{R}$), its non-vanishing norm bounds $\lvert Q_f(u) \rvert \ge z / D_0$ on the $4$-dimensional congruence lattice $`\Lambda_E \subset \mathcal{O}_L`$ (covolume $\asymp z^2$), forcing all four successive minima $\lambda_1, \dots, \lambda_4 \asymp \sqrt{z}$ by Minkowski's second theorem.

Setting $\gamma = \gamma_0 \Theta^2$ inside $H = L(i)$ with $T = s r / i$ ($T^2 = 1581$), $b_0 = s / i$, $`\ell_{\pm} = 31 \pm 4 T z`$, and $`H_{\pm} = 25/2 \pm 4 r`$,

$$
D = \frac{i \gamma}{t} u - \frac{H_+ z}{A f^{\tau}} u^{\ast}, \qquad v_6 = \frac{D}{e \Theta g} \in L' = \mathbb{Q}(i, T)
$$

gives a quaternion in the discriminant $6$ division algebra
$B_6=(-1,51)/\mathbb Q$ by the [change of coordinates](a2-ray24-digit-biquaternion.md#denominators-and-the-quaternion-coordinates)
$$
 v_6=P+T Q,\qquad b_6=P+\frac{1581\epsilon}{m}Q+\frac{31\mu}{m}QJ,
 \qquad J^2=51,\quad Ji=-iJ.
$$
Here $m=-31\beta\ne0$ and $\mu,\epsilon$ are
[template constants](a2-ray24-digit-biquaternion.md#the-field-element).
The denominator is bounded, $\operatorname{Nrd}(b_6)=31/m$ and a
fixed positive definite quadratic form in $P,Q$ takes the value $z$.
The [second-lift audit](../checks/ray24/spectra_agent_threshold_lift.py)
checks denominator estimates over all 480 templates and the
two-column determinant formula.
Any fixed rational lift $u = P(\Theta, \bar{\Theta})$ along a congruence $E \equiv e \pmod{3 d}$ or fixed cyclic unit orbit $q_0 \varepsilon^j$ in $B_6$ is effectively bounded via valuation parity on $Q[a, b]$ and $S$-unit approximation via [Calegari–Dimitrov–Tang Theorem 1.1](https://arxiv.org/abs/2510.04156).

The [ideal-class calculation](a2-ray24-digit-quaternion-templates.md)
certifies the coverage by 480 templates. In each of their
[congruence lattices](a2-ray24-digit-quaternion.md) two coprime
homogeneous equations on a short vector give an effective upper
bound on the exponent. On any [single rational plane](a2-ray24-digit-quaternion-planes.md)
a second independent short vector would supply the second equation.
One isolated direction remains possible.
On the second lift a [single plane](a2-ray24-digit-biquaternion-factors.md)
requires a specific factorization and a square. A plane on each lift
gives a [bilinear congruence](a2-ray24-digit-biquaternion-graphs.md)
whose quotient belongs to an effective finite set for fixed planes.
Even without planes there is at most one inequivalent small
[projection coincidence](a2-ray24-digit-synchrony.md). The
[interpolation test](a2-ray24-digit-synchrony-interpolation.md)
bounds the exponent in terms of two coprime quadrics through
the four rational coordinates of the decimal and Gaussian factors.
A single equation bilinear in the two pairs suffices as well.
Using both rotated coordinates extends the bound to
[any two coprime homogeneous equations of fixed degrees](a2-ray24-digit-projective-curves.md)
on those four coordinates. The argument does not provide the
equations at a general solution.

---

### Quartic Reciprocity and Global Unbounded Integer Counterexample at $E = 3$

Of the $480$ principal-ideal templates $(f, t)$, dyadic Hilbert symbols leave $240$ locally admissible templates ($20$ per $(\mathrm{mod}\ 3,\quad  2\text{-adic},\quad  5\text{-adic})$ sign branch). Fixing any global $\sigma_G = m + i n$ imposes quadratic compatibility at $p \in \lbrace 3, 17, 31 \rbrace$: $\varepsilon_3 = \chi_3(m n)$, $`\varepsilon_{17} = \chi_{17}(m + 4 n)`$, and $`\varepsilon_{31} = (z(3 + i)/\sigma_G)^{16}`$ satisfy $`\varepsilon_3 \varepsilon_{17} \varepsilon_{31} = +1`$, guaranteed automatically by quartic reciprocity in $\mathbb{Q}(i)$ for $D_0 = 1581 = 3 \cdot 17 \cdot 31$:

$$
(\sigma' / D_0)_4 = \varepsilon_3 \varepsilon_{17} \varepsilon_{31} = (D_0 / \sigma')_4 = \bigl(31 / (4 z) / \sigma'\bigr)_2 = \bigl(31 / (4 z) / S\bigr) = +1
$$

(via $16 D_0 z^2 - 31^2 = 31 S$).

At $E = 3$ ($z = 1000$), taking $\sigma_G = 7712 + 27505 i$ and its second primitive orbit $(a_0, b_0)$ solving $`Q_{\sigma_G}(a_0, b_0) = 74400000`$ ($721$- and $722$-digit integers) yields $k = a_0^2 + b_0^2$ ($1440$ digits), $X > 0$, $N = (X + 30 z k)/31 > 0$, and $a = \bigl(120 z^3 + 60 N z - (1 + 31 z^2 / 2) k\bigr)/93 > 0$ obeying $\gcd(N, M) = \gcd(a, b) = \gcd(k, 310) = 1$, $\gcd(X, T) = 1$, the full word/sphere system, and every quaternion equation—failing solely the upper real window $k < 174 z / 31$.

For the convention $744z^2/5-(25/2)zk+iX=\sigma_G g^2$, use the
conjugate data $\sigma_G=7712-27505i$, $g=a_0-i b_0$ on this orbit.
The [reconstruction](../checks/ray24/digit_agent_biquaternion_witness.py)
verifies both quaternion lifts and their common product.

Positive-definite Gram factorizations $M = e Q^T Q$ of fixed determinant $(2 H \cdot 744 / 5)^2$ in $`B_{377}`$ independently verify zero solutions on $3 \le E \le 100$ in [quaternion_lifts.py](../checks/ray24/quaternion_lifts.py).

---

## 6. Proved Methodological Obstructions

<a id="a2-g22"></a>
## A2-G22. Methodological Constraints Across the $r = 24$ Window

Dependencies: [A2-G15](a2-special-denominators.md#a2-g15), [A2-G16](a2-special-denominators.md#a2-g16), [A2-G20](a2-special-denominators.md#a2-g20).

Over the full $r = 24$ integer box $X^2 = F := (a_0 z^2 - 31) k^2 + b_0 z^3 k - c_0 z^4$ ($X = 31 N - 30 z k$, $a_0 = 2639/4$, $b_0 = 3720$, $c_0 = (744/5)^2$, $5 z < k < 6 z$, $-139 z^2 < X < -119 z^2$, $\gcd(X k, 10) = 1$):

### Moving Real Quadratic Fields After Completing the Square

With $d = a_0 z^2 - 31$, $J = b_0 z^3$, $c = c_0 z^4$, and $S = 816 z^2 - 31$, $Y = 2 d k + J$ and $Z = 2 X$ satisfy $Y^2 - d Z^2 = 4 c S$. Since $d \equiv 8 \pmod{13}$, $d$ is positive and non-square for every $E$. Writing its squarefree part as $D$ and setting $E = 2n + e$ ($e \in \lbrace 0, 1 \rbrace$), $t = 10^n$, $d = D v^2$ becomes

$$
2639 \cdot 10^{2e} t^4 - 124 = 4 D v^2,
$$

which has distinct roots and therefore bounded $t$ via [Bérczes–Evertse–Győry Theorem 2.2](https://arxiv.org/pdf/1301.7168) for any fixed $D$. Along $600 z^2 < d < 660 z^2$ and $24 z < \sqrt{d} < 26 z$,

$$
15432 z^3 < Y - 2 X \sqrt{d} < 18868 z^3,
$$

whose upper-to-lower ratio is below $2 < (3 + \sqrt{5})/2$, permitting at most one generator per norm $4 c S$ ideal; both field discriminant and ideal norm vary with $E$.

---

### Linear Forms in Logarithms Inside the Fixed Field $K = \mathbb{Q}(\sqrt{-31})$

Put $s = \sqrt{-31}$, $`\mathcal{O}_K = \mathbb{Z}[(1 + s)/2]`$, and

$$
\delta = X - s k, \qquad \eta = \frac{2 s X + 62 k - a_0 z^2 k - b_0 z^3}{4} = -\frac{c_0 z^4 + \delta^2}{4 k} \in \mathcal{O}_K.
$$

Because $2$ and $5$ split in $K$, choosing the prime ideal $`\mathfrak{p}_p`$ maximizing $`v_{\mathfrak{p}_p}(\delta)`$ gives exact valuations:

| $p$ | $`v_{\mathfrak{p}_p}(\delta)`$ | $`v_{\bar{\mathfrak{p}}_p}(\delta)`$ | $`v_{\mathfrak{p}_p}(\eta)`$ | $`v_{\bar{\mathfrak{p}}_p}(\eta)`$ |
|---:|---:|---:|---:|---:|
| $2$ | $2E - 3$ | $1$ | $4E - 8$ | $0$ |
| $5$ | $2E$ | $0$ | $4E - 2$ | $0$ |

Choosing $\pi_p \in \lbrace (1 \pm s)/2 \rbrace$ ($p = 2$) and $\lbrace 1 \pm 2s \rbrace$ ($p = 5$) with $`(\pi_p) = \mathfrak{p}_p^3`$, set

$$
m_2 = \left\lfloor \frac{4E - 8}{3} \right\rfloor, \qquad m_5 = \left\lfloor \frac{4E - 2}{3} \right\rfloor, \qquad g = \pi_2^{m_2} \pi_5^{m_5}, \qquad \xi = \frac{\eta}{g} \in \mathcal{O}_K, \qquad \rho = \frac{\xi}{\bar{\xi}}.
$$

Since $-\mathrm{Re}\eta \asymp z^3$ and $\lvert \mathrm{Im}\eta \rvert = \frac{\sqrt{31}}{2} \lvert X \rvert \asymp z^2$ while $\lvert g \rvert \asymp z^2$, we obtain $\lvert \xi \rvert \asymp z$ and $`\alpha_p = \pi_p / \bar{\pi}_p`$ satisfying

$$
0 < \lvert \alpha_2^{m_2} \alpha_5^{m_5} \rho - 1 \rvert = \left\lvert \frac{\eta}{\bar{\eta}} - 1 \right\rvert \asymp 10^{-E}.
$$

Applying [Baker–Wüstholz (1993)](https://geodesic.mathdoc.fr/item/JRAM_1993__442_153550/) produces an effective absolute constant $C$ such that

$$
\boxed{E \le C\bigl(1 + h(\rho)\bigr)\log(E + 2),}
$$

where $h(\rho) = \log(\lvert \xi \rvert / q) = E \log 10 - \log q + O(1)$ with $q = \gcd(X, T) > 0$, $C_z = 62 - a_0 z^2$, $T = C_z k - J$, $`(\xi) + (\bar{\xi}) = q \mathcal{O}_K`$, and $q \mid (C_z^2 - 19375 z^2)$, using $\gcd(q, c) = 1$ in $C_z^2 X^2 + c(C_z^2 - 19375 z^2) = T(d T + a_0 z^2 J)$. Any local finite-modulus sieve fails to force $q$ divisibility because [A2-G20](a2-special-denominators.md#a2-g20) supplies local units among $X, T$ at every prime $p$ individually.

---

### Contact Order of a Single Fixed-Degree Auxiliary Polynomial

For fixed $A, B \in \mathbb{Q}[z, k]$ not both zero with $W = \max(\deg A, 2 + \deg B) \ge 1$, put $f = A + s X B$ and evaluate along the two formal power-series branches $`X_{\pm} = \pm s k + O(z^2)`$ of $X^2 = F$ in $K(k)[[z]]$. Writing $`v_{\pm} = \mathrm{ord}_z f_{\pm}`$ and using $`f_{+} f_{-} = A^2 + 31 F B^2`$ (note $961 - 31 a_0 z^2$ is non-square in $\mathbb{Q}(z)$, so the leading $k$-term cannot cancel when $B \neq 0$) shows that whenever $k$ appears its $z$-degree is at most $2 W - 1$:

$$
\boxed{\max(v_+, v_-) \le 2 W - 1.}
$$

While total contact $`v_{+} + v_{-} \le 2 W`$ supplies $p$-adic norm divisibility $`v_p(f_{+} f_{-}) \le 2 W E + O(1)`$ at $2$ and $5$, the archimedean norm $A^2 + 31 X^2 B^2$ reaches order $O(z^{2W})$ along generic open arcs of the real box, yielding zero net exponential saving over the full window for any single auxiliary quantity.

---

<a id="a2-g23"></a>
## A2-G23. Exact Double-Branch Contact Polygon and Higher-Dimensional Runge Barrier

Dependencies: [A2-G16](a2-special-denominators.md#a2-g16), [A2-G22](#a2-g22). Verification script: [contact_subspace.py](../checks/ray24/contact_subspace.py) ($e \bar{e}$, double-branch polygon, and quotient dimensions for $W = 1, \dots, 8$).

Assign $(z, k, X)$ weights $(1, 1, 2)$. In the normal affine surface ring $R = \overline{\mathbb{Q}}[z, k, X]/(X^2 - F)$, set $e = 2 s X + 62 k - a_0 z^2 k - b_0 z^3$ and $\bar{e} = -2 s X + 62 k - a_0 z^2 k - b_0 z^3$. Then every nonzero weighted-degree $\le W$ element $`f = a(z, k) + X b(z, k) \in R_{\le W}`$ satisfies the sharp double-branch contact polygon

$$
\boxed{3 v_+(f) + v_-(f) \le 4 W, \qquad v_+(f) + 3 v_-(f) \le 4 W,}
$$

**(A2-ray24-polygon)**

with $`v_{\pm}(f) \le \lfloor 4W / 3 \rfloor`$ achieved by $z^r e^n$ when $W = 3n + r$ ($r \in \lbrace 0, 1, 2 \rbrace$), $`e^{v_{+}(f) - W} \mid f`$ whenever $`v_{+}(f) > W`$, and

$$
v_+(f) + v_-(f) \le 2 W,
$$

with equality exclusively when $f = c z^W$ ($c \neq 0$). Consequently, single-branch auxiliary polynomials, Padé approximants, and naive higher-dimensional Runge methods achieve zero exponential height saving against full real boxes.

*Proof.* Since $F$ is squarefree over $\overline{\mathbb{Q}}(z)$, $\mathrm{Spec} R$ is normal (Serre $R_1$ and $S_2$). Expanding $e \bar{e} = z^4\bigl((a_0 k + b_0 z)^2 - 124 c_0\bigr)$ shows that $\mathrm{div}(e)$ consists of $X = +s k$ along $z = 0$ (multiplicity $4$) plus the two lines $a_0 k + b_0 z = \pm \sqrt{124 c_0}$, $X = s k + z^2(a_0 k + b_0 z)/(2 s)$ (multiplicity $1$). Any $`f \in R_{\le W}`$ with $`v_{+}(f) > W`$ vanishes identically on both lines (degree $\le W$ with order $\ge W + 1$ at $z = 0$), forcing $f / e \in R$ for $W \ge 3$ by normality (and checking $W \le 2$ directly). Since $\mathrm{wt}(e) = 3$ and $`(v_{+}(e), v_{-}(e)) = (4, 0)`$ while the weighted leading-term ring is an integral domain, factoring out $e^m$ ($`m = v_{+} - W`$) gives $g = a' + X b'$ of weight $`W' = 4 W - 3 v_{+}`$ with $`v_{+}(g) = W'`$ and $`v_{-}(g) = v_{-}(f)`$. Comparing degree and order of $g \bar{g}$ yields $`v_{-}(g) \le W'`$, i.e., $`3 v_{+} + v_{-} \le 4 W`$ (with equality forcing $b' = 0$ and $g = c z^{W'}$). Symmetrically $`v_{+} + 3 v_{-} \le 4 W`$, and summing gives $`v_{+} + v_{-} \le 2 W`$ with equality forcing $`v_{+} = v_{-} = W`$ and $f = c z^W$. $\square$

---

### Combining the two short bases in arbitrary degrees

The [joint contact theorem](a2-ray24-joint-contacts.md) treats polynomial
expressions in any number of Gaussian columns of sizes $(z^{1/2},z^{3/2})$
and cubic-precision columns of sizes $(z,z^2)$. For the two generic
signed expansions the sum of the orders cannot exceed twice the real
weight. Equality at both signs gives only products and linear combinations
of the displayed quadratic form, linear determinant, polarizations, same-kind
minors and powers of $z$. Extra divisibility at a particular solution is
outside the scope of this bound.

The [variable-precision theorem](a2-ray24-variable-columns.md)
extends the bound to any number of two-coordinate columns with
independent errors, arbitrary precisions, nonnegative size exponents
summing to the precision, and arbitrary higher slope corrections
depending on $z$ alone. It uses the two singular conic fibres to
handle the last linear column.

For fixed functions in the surface ring the
[three-form argument](a2-ray24-three-forms.md) uses the singular
fibres. The [projection at infinity](a2-ray24-minimal-frame.md)
extends the obstruction through dimension five and proves uniqueness
in dimension six. For functions linear on the generic conic the
[sharp estimate](a2-ray24-optimal-chains.md) holds in every dimension.

## Six Structural Barriers Blocking Standard Unconditional Approaches

Combining [A2-G22](#a2-g22)–[A2-G25](#a2-g25) isolates six concrete barriers that every unconditional closure of $r = 24$ must bypass:

**1. Arbitrary-degree $2$-dimensional $\mathbb{Q}$-subspace obstruction ($k$-Wronskian–resultant theorem) and $V_3$ Bruhat balance.** For arbitrary $A, B \in \mathbb{Q}[z, k]$ of total degrees at most $W_A, W_B$ ($B \neq 0$), the one-branch contact order satisfies $`v_{+}(A + s X B) \le W_A + W_B + 2`$: assuming $v \ge W_A + W_B + 3$, differentiation in $k$ makes the $k$-Wronskian $\Delta_k = 2 F(A B_k - A_k B) + F_k A B$ divisible by $z^v$, forcing $\Delta_k = c z^{W_A + W_B + 3}$ ($c \in \mathbb{Q}^{\times}$); evaluating across the two $F$-roots gives the resultant identity

$$
-4 c_0 z^4 (816 z^2 - 31) \mathrm{Res}_k(F, A) \mathrm{Res}_k(F, B) = c^2 z^{2(W_A + W_B + 3)} (a_0 z^2 - 31)^{d_A + d_B},
$$

contradicting irreducibility of $816 z^2 - 31$ against $z$ and $a_0 z^2 - 31$ ($816 - a_0 = 625/4$). Decoupling any $2$-dimensional subspace $`U = \mathrm{span}_{\mathbb{Q}}(f_1, f_2) \subset R`$ ($`f_i \in R_{\le W_i}`$, $W_1 \le W_2$) via real/imaginary parts gives $`v_{+}(U) \le W_1 + W_2 = w_{\infty}(U)`$, blocking $2$-dimensional Roth/Ridout/Bombieri–Thue–Siegel approximations of all degrees. Simultaneously, in the $19$-dimensional space $V_3$, the synchronized filtration pairs $`(w_{\infty}, v_{+})`$ sum to $128$ vs. $129$, arising from $+11$ gain terms, led by $e^3$ at weight pair $(9, 12)$, offset by $-10$ loss terms ($k^3, k^2 X$, etc.), so that calculation uses the full cubic space. The six-dimensional construction of Section 3a uses different coordinates.

**2. Small $q$ pigeonhole barrier ([A2-G24](#a2-g24)).** Counting $`\mathcal{O}_K`$-integers of size $O(z)$ on $\asymp z$ unit-circle arcs yields $\asymp z$ pseudo-solutions with $q = O(1)$ and $\lvert \gamma(\xi / \bar{\xi}) - 1 \rvert \le z^{-1}$ at every $E$, blocking moving-coset linear forms uncoupled from $X^2 = F$.

**3. Quartic reciprocity closure failure ([A2-G25](#a2-g25)).** For any fixed $\sigma_G$, quadratic compatibility at $p \in \lbrace 3, 17, 31 \rbrace$ holds automatically via quartic reciprocity, collapsing local–global checks solely to the rank $1$ genus test at primes dividing $d$ (which passes at $E = 18, 21, 23$ before integer lattice closure).

**4. Unbounded positive reduced integer counterexample at $E = 3$ ([A2-G25](#a2-g25)).** Orbit $2$ of $\sigma_G = 7712 + 27505 i$ generates positive coprime $1441$- to $1447$-digit integers $(N, k, a)$ solving every algebraic, local, coprimality, and quaternionic equation at $E = 3$, proving that ignoring the archimedean window $5 z < k < 174 z / 31$ dooms any algebraic, local, or Brauer–Manin obstruction.

**5. Quantitative Subspace-location gap and $3$-term $abc$ barrier.** Evertse–Ferretti bounds count exceptional subspaces without locating low-height anomalous curves, while $\mathrm{covol}(\Lambda_E) \asymp z^2$ matches the real $4$-volume and every natural $3$-term sum (e.g. $X^2 + C^2 = k(d k + 2 h C)$ or $`D u^{\tau} = V + (\ell_{-} / b_0) k`$) has radical comparable to height $H \asymp z^4$ (or $z^2$), leaving classical $3$-term $abc$ powerless.

**6. Finite prime sieves and near $2E$ decimal precision congruences.** For any finite prime set $\mathcal{P}$ and non-decimal modulus $D$, putting $S_3 = 7712^2 + 27505^2$ and letting $T$ be the multiplicative order period of $10$ modulo $`\prod_{p \in \mathcal{P} \cup \lbrace D \rbrace} p^{1 + v_p(S_3)}`$, every sufficiently large $E \equiv 3 \pmod{T}$ admits pairs $(N, k)$ inside the true reduced integer boxes satisfying $93 \mid L$, local solvability across $\mathcal{P} \cup \lbrace 2, 3, 5, 31 \rbrace$, and

$$
P(N, k, 10^E) \equiv 0 \pmod{D \cdot 10^{2E - b}}, \qquad \frac{\lvert P \rvert}{z^4} = O\left(D' 10^{-b} + \frac{D'}{z}\right) \to 0.
$$

Thus finite prime sets or decimal congruences weaker than full precision $2E$ cannot close $r = 24$.

All resultant identities, discriminant factorizations, and $V_3$ Bruhat weights ($+11 - 10 = +1$) are verified in [cayley_vojta.py](../checks/ray24/cayley_vojta.py).
