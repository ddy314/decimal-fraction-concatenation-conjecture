# A counting alternative to the $3/16$ bound

Fix a centre $e$ and one root $s$ from [the interval construction](a2-ray24-gap.md#window-certificate). Write $z=10^e$, $Z=z^2$, and take $s^2=-31\bmod Z^2$. The counting reduction below is unconditional. The final uniform estimate is open.

## Two sets of residues

For $0<\epsilon<1/2$ run through integers $|B|\le Z\epsilon$. Put $u=s^{-1}B\bmod Z^2$, $L=248u/z^3$. Write $\|x\|$ for distance to the nearest integer and $[x]$ for a nearest integer. The tests ensure that each recorded nearest integer is unique.

| Multiset | Retain $B$ when | Record modulo $z$ |
|---|---|---|
| $I_\epsilon$ | $\|u/z\|\le\epsilon$, $z\|L/z\|\le\epsilon$ | $[u/z]$ |
| $J_\epsilon$ | $z\|u/Z\|\le\epsilon$, $\|L\|\le\epsilon$ | $2639^{-1}[L]$ |

The recorded residues and all four tests are unchanged by changing the lift of $u$. Both tables contain zero. Write $i_h,j_h$ for multiplicities and set
$$
 C(\epsilon)=\sum_{h\bmod z}i_hj_h.
$$

**Sufficient estimate for the whole remaining ray.** At the centres $e_0=2037713$, $e_{n+1}=\lfloor102e_n/100\rfloor$, take
$$
 \epsilon=100 z^{-3/16}.
$$
It suffices to show, for each root representative and each remaining centre,
$$
 \boxed{\quad |\operatorname{supp} I_\epsilon\cap\operatorname{supp} J_\epsilon|
                   \le z^{1/80}.\quad} \tag{1}
$$
In fact a solution in $|E-e|\le e/100$ forces **more** than $z^{1/80}$ common residues, each of multiplicity one on both sides. The [first eight centres](a2-ray24-gap.md#window-certificate) have been checked even at the larger radius $720z^{-3/16}$. In contrast, the six-vector bound $\rho\le z^{3/16}$ implies $C(\epsilon)\le1201^6$ by pairing with those vectors. Thus (1) allows a growing number of exceptions and can also ignore multiplicities. Merely finding one nonzero common residue does not produce a solution.

## The exact dual

Let $T$ be the lattice of triples $(a/z,b/Z,c/z)$ with $248a+sb-Zc=0\bmod Z^2$. Let $\Lambda\subset T^2$ be the normalized six-dimensional lattice (9) with $c-2639d=0\bmod z$, where $d$ is the unscaled first coordinate of the second triple. The covolumes are $1$ and $z$ respectively. For the ordinary dot product,
$$
 T^*=\{(z\alpha+248u/z^3,\ Z\beta+s u/Z,\ z\gamma-u/z):
                  \alpha,\beta,\gamma,u\in\mathbb Z\},
$$
$$
 \Lambda^*=(T^*)^2+\mathbb Z(0,0,1,-2639,0,0).
$$
Indeed the extra generators pair integrally by the defining congruences. Their orders in the respective quotients are $Z^2$ and $z$ since $s$ and $2639$ are units at both primes. These indices give equality.

For a dual vector of maximum norm at most $\epsilon$, write $h$ for its last generator coefficient modulo $z$. In either triple the middle coordinate fixes $B=s u+Z^2\beta$ and therefore $u\bmod Z^2$. On the left one must have $|z\gamma+h-u/z|\le\epsilon$ and $|z\alpha+L|\le\epsilon$. On the right one must have $|z\gamma-u/z|\le\epsilon$ and $|z\alpha+L-2639h|\le\epsilon$. These are exactly the two rows of the table. For each matching pair the coordinates are unique by rounding. Consequently
$$
 \#\{y\in\Lambda^*:\ |y|_\infty\le\epsilon\}=C(\epsilon). \tag{2}
$$
The [exact checker](../checks/ray24/dual_returns.py) compares the vectors from this rule, including multiplicities, with an independent enumeration by inverting a basis of (9).

Write $\mu_6$ for the last sup-norm minimum of $\Lambda$ and $\nu_1$ for the first sup-norm minimum of $\Lambda^*$. Then
$$
 1/6\le\mu_6\nu_1\le720.
$$
For the upper bound apply Minkowski's second theorem to the cube and the polar cross-polytope, of volumes $2^6$ and $2^6/6!$. Each product of opposite minima is at least one by integral pairing with the polar norm. Keep the last primal and first polar minimum and use $|y|_\infty\le |y|_1$. The lower bound follows from $|y|_1\le6|y|_\infty$. In particular $C(720z^{-3/16})=1$ suffices for $\mu_6\le z^{3/16}$. The counting test (1) needs neither this equality nor control of the largest minimum.

## Why one solution forces many returns

Take a solution with $t=10^{|E-e|}$. Its [transported column](a2-ray24-gap.md#window-certificate) gives a nonzero vector of $\Lambda$ of maximum norm at most $2\cdot10^7t^5$. Let $v$ be the primitive lattice vector on this line. The rank-five lattice $D=\Lambda^*\cap v^\perp$ has covolume $|v|_2/z$ in its span. Indeed pairing with $v$ maps $\Lambda^*$ onto $\mathbb Z$, and successive parallel layers are at distance $1/|v|_2$.

In orthonormal coordinates on this hyperplane take a cube of side $\epsilon/\sqrt5$. A translate contains at least its volume divided by the covolume in points of $D$, by averaging over a fundamental domain. Subtract any one of them. All differences are distinct, have Euclidean length at most $\epsilon$ and contribute to (2). Thus for every $0<\epsilon<1/2$,
$$
 C(\epsilon)\ \ge\ \frac{z\epsilon^5}{5^{5/2}\sqrt6\,2\cdot10^7 t^5}. \tag{3}
$$
At the stated radius the constant $100^5/(5^{5/2}\sqrt6\,2\cdot10^7)$ exceeds one. Since $t\le z^{1/100}$, the exponent left is $1-15/16-5/100=1/80$. At the exact centre it is $1/16$.

### Removing all repetitions under the solution hypothesis

Here the independent [Gaussian reconstruction](a2-ray24.md#reconstruction-at-quadratic-precision-by-a-reduced-gaussian-basis) is essential. Set $z'=10^E$ and $w'=24(z')^2/5$. Its two columns $(x,y)$ have $|x|<3\sqrt{z'}$, $|y|<3(z')^{3/2}$ by $k<6z'$ and $kM=N^2+(w')^2$. Also $ky\equiv Nx\bmod w'$. Hence $k(31y-30z'x)\equiv Xx\bmod w'$. Choose the same local roots as for the transported column. Since $X-sk$ has orders at least $2E-3$ and $2E$ at $2,5$ and $k$ is a unit, the pairs
$$
 (A,B)=40\max(1,z/z')^2(x,31y-30z'x)
$$
belong to $\mathcal H=\{(A,B):B\equiv sA\bmod Z\}$. They are independent and satisfy
$$
 |A|\le H\sqrt z,\qquad |B|\le H z^{3/2},\qquad H=10^4t^{3/2}.
$$
Indeed the unscaled second coordinate costs at most $31\cdot3+30\cdot3=183$ times $(z')^{3/2}$. The three symmetric products in the interval construction now give independent vectors in $T$ of maximum norm at most $128H^2$. Thus $T^*$ contains no nonzero vector of maximum norm below $1/(384H^2)$.

Two entries on the same side with the same residue differ by a vector of $T^*$ of maximum norm at most $2\epsilon$. For $e\ge2037713$, $t\le z^{1/100}$ and $\epsilon=100z^{-3/16}$ we have $768H^2\epsilon<1$. So both tables are injective on their retained integers. This proves (1) by (3). It also gives a separate exclusion test if a repetition is found on **either** side.

## A two-integer restriction and its present limit

For a retained right-hand integer $B$ let $A$ be the centred representative of $u\bmod Z$. Then $(A,B)\in\mathcal H$ and
$$
 |A|\le z\epsilon,\qquad |B|\le Z\epsilon.
$$
Pairing this vector by determinants with the two independent Gaussian pairs gives two integers after division by $Z$, each of magnitude at most $2H\sqrt z\,\epsilon$. They determine $(A,B)$ injectively. In particular, in a solution window the right-hand search uses two integers of size at most $2\cdot10^6 t^{3/2}z^{5/16}$. At the exact centre the exponent is $5/16$.

This also gives a conditional restriction on the last minimum throughout a solution window:
$$
 \mu_6\le1440 H\sqrt z .
$$
Indeed at radius below $1/(2H\sqrt z)$ both determinants must vanish, hence $A=B=0$ and the right residue is zero. The left triple is then in $T^*$ and vanishes because $\sqrt z>192H$. Apply transference. The exponent $1/2$ at the centre still exceeds $3/16$. Counting just the two determinant coordinates costs order $H^2 z\epsilon^2$, which is much larger than (1). The missing estimate concerns the **intersection** of the two modular images.

## A restriction on concentration in the right table

The following bound uses the common quadratic root of the two lattices. Continue under the solution-window hypothesis, with $\epsilon=100 z^{-3/16}$. Take an actual basis $(A_i,B_i)$ of $\mathcal H$ of determinant $Z$, with
$$
 |A_i|\le K\sqrt z,\qquad |B_i|\le K z^{3/2},\qquad K=2H.
$$
Such a basis exists by planar Gauss reduction after scaling the coordinates by $1/\sqrt z,1/z^{3/2}$. The two independent columns above bound the second Euclidean minimum by $\sqrt2 H$. Equivalently, complete a shortest primitive vector to a basis and reduce the parallel component of its partner to at most half its length. Its perpendicular component is no longer than the second minimum. The vector $A=(A_1,A_2)$ is primitive since the first projection of $\mathcal H$ is all of $\mathbb Z$, and $|A|_\infty\ge\sqrt z/(2K)$ by the determinant.

Write $U=(A_1^2,A_1 A_2,A_2^2)$ and let $W$ have entries $4(B_i B_j+31A_i A_j)/Z$ for $i\le j$. Put
$$
 R=384 K^2\epsilon,\qquad D=\frac{z^{1/4}}{10\sqrt K},\qquad
 m=\min\{|F|_\infty:0\ne F\in\mathbb Z^3,\ F\cdot U=0\bmod z\}.
$$
Here $K\le z^{1/50}$, $R<1/2$ and $RD>6$. Pairing the short shifted triples with the three normalized symmetric products in $T$ gives
$$
 h\in J_\epsilon\implies \max_i\|2639 h U_i/z\|\le R,
 \qquad h\in I_\epsilon\implies \max_i\|h W_i/z\|\le R. \tag{4}
$$

**Only one independent short relation.** All $F$ in the definition of $m$ of size at most $D$ span at most a line. Interpret $F=(p,q,r)$ as $pX^2+qXY+rY^2$. If two independent forms vanish on $A$ modulo $z$, their homogeneous resultant is divisible by $z$. Indeed multiply each by $X,Y$ and apply the adjugate of the four-row coefficient matrix to the evaluations on $A$. The four cubic monomials there have gcd one. The resultant has size at most $24D^4<z$, so it vanishes. The two quadratics have a common primitive integral linear factor $L$ and integral cofactors $M_1,M_2$ by Gauss's lemma.

Put $l=|L|_\infty$. Then $|M_i|_\infty\le2D/l$. For a product of linear forms take the coefficients of largest modulus in the factors. If their product occurs in the middle coefficient, cancellation by more than half forces an end coefficient at least half as large. The two congruences and primitivity of $A$ give $z\mid L(A)\det(M_1,M_2)$. Yet
$$
 |L(A)\det(M_1,M_2)|\le 16K\sqrt z D^2/l<z.
$$
Thus $L(A)=0$, impossible since $l\le2D<\sqrt z/(2K)\le|A|_\infty$ and $A$ is primitive.

**No common short relation.** If $0<|F|_\infty\le D$ and $F\cdot U=0\bmod z$, then $w=F\cdot W$ satisfies
$$
 w\ne0\bmod z,\qquad w^2\equiv -496(q^2-4pr)\pmod z. \tag{5}
$$
Write $B=sA+ZC$ for the two-component vector of second coordinates, using an integer lift of $s$. Then $\det(A,C)=1$ and $w\equiv4s\nabla F(A)\cdot C\bmod z$. The identity
$$
 (\nabla F(A)\cdot C)^2-4F(A)F(C)=(q^2-4pr)\det(A,C)^2
$$
gives the square. If $w=0\bmod z$, then both $4\nabla F(A)\cdot C$ and $4\nabla F(A)\cdot A=8 F(A)$ vanish modulo $z$. Inverting the unimodular matrix gives $4\nabla F(A)=0\bmod z$ entrywise. Its maximum is at most $12DK\sqrt z<z$, so the gradient vanishes over the integers. A nonzero integral row of $(2p,q; q,2r)$ would annihilate $A$ with entries at most $2D$, again impossible.

**Counting consequence.** One has
$$
 |\operatorname{supp}J_\epsilon|\le 125 zR^2(R+6/m). \tag{6}
$$
Indeed the lattice $G=\mathbb Z^3+\mathbb Z U/z$ has covolume $1/z$, and its dual is the congruence lattice defining $m$. Distinct residues on the right in (4) yield distinct points of $G$ in the cube of radius $R$. By the same polar-body argument as above in dimension three, the second and third sup-norm minima of $G$ are at most $6/D$ and $6/m$ respectively. Take three corresponding independent vectors. Their centred half-open parallelepiped is contained in the sum of a cube of radius $R$ and a segment of sup length at most $6/m$. A measurable fundamental region of $G$ can be taken inside this parallelepiped by choosing one representative from each orbit of the finite quotient by the three vectors. Translate it by the counted points. The union lies in a cube of radius $2R$ swept along that segment. Split the segment into at most $1+6/(mR)$ pieces of sup length at most $R$. Centring at the midpoint of each piece gives covering cubes of side $5R$. Comparing volumes gives (6).

Thus if $m\ge 1/(12R)$ the right table alone has at most $9125zR^3$ residues. Otherwise there is only one exceptional rational direction of such forms. For a shortest $F$, every common residue must additionally satisfy $\|hw/z\|\le3mR<1/4$ with the nonzero square-root residue in (5). These restrictions are uniform over the coefficients. Even the $zR^3$ term at $t=1$ has exponent $7/16$, which still does not give the required intersection estimate.

The [symbolic and interval checks](../checks/ray24/check_windows.py) include the discriminant identity and numerical inequalities. Run the small-box comparison separately.

~~~sh
python3 checks/ray24/check_windows.py
python3 checks/ray24/dual_returns.py
~~~

## Using both images

The [joint estimate](a2-ray24-intersection.md) projects the common
residues into one cyclic lattice and extracts a rational linear space
containing seven fixed integers. Its elementary part treats deficient
projections and the generic rank-two graph. With an additional spectral
height input, the same bound covers all graphs at ranks two and three
and gives [lower bounds on three primal minima](a2-ray24-minima.md).
At the exact exponent, the [angular projection](a2-ray24-angular-rank.md)
gives a second count for images spanning a line or a
[plane](a2-ray24-pencils.md). The required estimate (1) remains open.
