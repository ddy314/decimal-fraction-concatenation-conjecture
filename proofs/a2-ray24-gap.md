# The six-dimensional lattice at full and partial precision

This is a continuation of [the six forms](a2-ray24.md#six-frame). There are three parts. A finite rational rank calculation proves a uniform inequality for **every** exterior vector. It gives an unconditional necessary condition on a single candidate. Finally, a specific lemma in Sernau's rewrite of the Alpöge et al. proof bounds all six successive minima when its numerical hypothesis holds. That hypothesis is still much too large for the finite certificate.

## 1. Three matrices and a precision parameter

Use $K=\mathbb Q(\sqrt{-31})$, $L=E\log 10$, $z=10^E$ and $E\ge225001$, so $L>500000$. The ordinary absolute values extend those of $\mathbb Q$. In sums over the places use the local degrees divided by two. Write
$$
 a=(1,2,3,3,4,5),\quad b=(0,4,2,3,6,4).
$$
Let $F_\pm$ be the identity with rows 2 and 5 replaced by
$$
 (1,\pm1,-1,-1,0,0),\qquad (0,0,1,0,\pm1,-1).
$$
At the two places over each $p=2,5$, assign opposite matrices in either order. Choose integers $0\le d_p\le E$, and set
$$
 b_{pi}=E b_i-d_p\,1_{i\in\{2,5\}},\qquad
 D=d_2\log2+d_5\log5,\qquad A=L-2D .
$$
For the minima estimates assume $A\ge0$. Take the lattice of columns $u\in\mathcal O_K^6$ with
$$
 \operatorname{ord}_v(F_v u)_i\ge b_{pi}\qquad(v\mid p,\ p=2,5).
$$
Use the logarithm of $\max_i |u_i|z^{-a_i}$ for length at the complex embedding. Write $\lambda_1\le\cdots\le\lambda_6$ for the successive **log** minima using independence over $K$. Choose independent columns $u_i$ attaining them.

**Connection with a single Euclidean stop.** Take the column $w$ in [Section 3a](a2-ray24.md#six-frame). For $m=P/(40z^3)\in\mathbb Z$ put $d_p=E-\min(E,v_p(m))$, with $v_p(0)=\infty$. Then
$$
 A=2\log\gcd(m,z)-L,\qquad
 400w\text{ belongs to the lattice},\qquad \lambda_1\le27. \tag{1}
$$
Indeed $k g_s=4960 z^3m-4((X-sk)^2+c_0 z^4)$ and the preliminary congruence gives $v_2(X-sk)\ge2E-3$, $v_5(X-sk)\ge2E$. The factor $400=2^4 5^2$ absorbs both losses. At the conjugate place use the opposite sign in $F_v$, so the evaluated root still matches. The real bound is $\log(400\cdot10^9)<27$. A solution has $A=L$. This argument needs no second exponent.

## 2. An exact calculation in every exterior power

For $1\le r\le6$ write $a_I,b_I$ for the sums over $r$-subsets $I$. Put $F_\pm^{[r]}=\bigwedge^r F_\pm$. For any nonzero vector $Y$ of length $\binom6r$ over $K$, define
$$
 m_\infty=\min_{Y_I\ne0}a_I,\qquad
 M_\pm=\max_{(F_\pm^{[r]}Y)_I\ne0} b_I .
$$
Then
$$
 \boxed{M_++M_- -2m_\infty\ge2.} \tag{2}
$$
The minimum is exactly two at **each** rank. To verify this, take cutoffs $m,u,v$ from the values of $a_I,b_I,b_I$. Keep columns $a_I\ge m$ and stack the rows $b_I>u$ of the plus matrix and $b_I>v$ of the minus matrix. A nonzero vector with the specified restrictions exists precisely when the stack has less than full column rank. Minimize $u+v-2m$ among these cases. The [exact verifier](../checks/ray24/exterior_gap.py) computes these ranks over $\mathbb Q$, unchanged after extending the field. It also checks that all compound matrix entries are $0,\pm1$.

For $1\le r\le5$ let $Y=u_1\wedge\cdots\wedge u_r$, $S_r=\sum_{i\le r}\lambda_i$, and use absolute logarithmic projective height $h$. Then
$$
 \boxed{2h(Y)\ge A-S_r-30.} \tag{3}
$$
Choose a coordinate $Y_J\ne0$ of weight $m_\infty$ and one nonzero coordinate $C_\pm$ attaining each $M_\pm$. At infinity $\log|Y_J|\le m_\infty L+S_r+\log(r!)$. At the primes using each sign, $C_\pm$ has order at least $EM_\pm-2d_p$. Replacing $Y_J$ there by $C_\pm$ in the product formula loses at most $h(C_\pm/Y_J)\le h(Y)+\log\binom6r$ per sign. At all other primes $Y_J$ is integral. Thus
$$
 0\le m_\infty L+S_r+\log(r!)-(M_++M_-)L/2
       +2D+2h(Y)+2\log\binom6r .
$$
This gives (3). It applies to the initial subspace of any rank, including those for which a single short relation does not describe the entire subspace.

**Volume.** We have
$$
 -5L\le\lambda_i\le5L,\qquad A-7\le S_6\le A+5. \tag{4}
$$
For the first bounds use integrality in the imaginary quadratic field and the six columns $z^6 e_i$. For the lower sum bound the product formula for the determinant costs at most $\log(6!)<7$. For the upper bound the lattice in $\mathbb C^6$ has covolume $(\sqrt{31}/2)^6\exp(2(19L-2D))$ by unimodularity of the local matrices. The product of the six complex discs of radii $z^{a_i}$ has volume $\pi^6 e^{36L}$. In the underlying real space $2i-1$ independent vectors have $K$-rank at least $i$. The sum of the six log minima is therefore at most half the sum of the twelve real log minima. Minkowski's second theorem gives an additive cost $6\log2+3\log(\sqrt{31}/(2\pi))<5$.

**Unconditional asymptotic.** Uniformly in the signs and all $d_p$ with $A\ge0$,
$$
 \lambda_i=A/6+o(L)\qquad(1\le i\le6). \tag{5}
$$
If $\lambda_1<A/6-\epsilon L$ along an infinite sequence, fix the signs and take a fixed $K$-subspace of smallest dimension $r$ containing infinitely many of these first columns. Apply (2) to a wedge representing this fixed subspace. Use the rows giving the indicated nonzero minors at infinity and at the two signs. They restrict to bases of its dual. The sum of the local logs of their products on the first columns, with local degrees, is at most
$$
 r\lambda_1+m_\infty L-(M_++M_-)L/2+2D\le r\lambda_1-A<-r\epsilon L.
$$
In a fixed basis of the subspace, denominators outside the chosen places are bounded and height is $O(L)$. The ordinary number-field Subspace Theorem, in the normalized form used in [Section 3b](a2-ray24.md#stop-avoidance), contradicts minimality. In dimension one use the product formula. Now (4) gives all the upper bounds. This proof gives no starting exponent.

<a id="gap-test"></a>
## 3. Five explicit inequalities for the first pair

Let $\gamma_r=\lambda_{r+1}-\lambda_r$ for $1\le r\le5$. Take $N_r=\binom6r$, $e_r=\binom5{r-1}$, $c_r=\max b_I-\min a_I$ and $J_r=N_r c_r L/2$.

| $r$ | $N_r$ | $e_r$ | $c_r$ | $J_r/L$ | $(2N_r+1/8)J_r/L$ |
|---|---|---|---|---|---|
| 1 | 6 | 1 | 5 | 15 | $1455/8$ |
| 2 | 15 | 5 | 7 | $105/2$ | $25305/16$ |
| 3 | 20 | 10 | 8 | 80 | $3210$ |
| 4 | 15 | 10 | 8 | 60 | $3615/2$ |
| 5 | 6 | 5 | 6 | 18 | $873/4$ |

For an integer $T\ge8$ consider the tests
$$
 \gamma_r\le 5e_r+100+\frac{(2N_r+1/8)J_r}{T+1}. \tag{6}
$$
**Unconditional implication.** If all five hold, then
$$
 A-1907-\frac{20700 L}{T+1}\le6\lambda_1
 \le6\lambda_6\le A+2035+\frac{21300 L}{T+1}. \tag{7}
$$
Indeed $6\lambda_1=S_6-\sum(6-r)\gamma_r$ and $6\lambda_6=S_6+\sum r\gamma_r$. The corresponding weighted sums of the last column are $165591/8$ and $85185/4$. Use (4). Consequently, for **every** $E\ge225001$ a solution must violate (6) at $T=21000$ for some rank. Even a stop with $\gcd(m,z)\ge z^{3/4}$ must violate one test at $T=42000$. These assertions follow by substituting (1) and $L>500000$.

## 4. Reduction to the key inequality in the released proof

The following numerical result uses [Sernau's BoxInequality.lean, height_col_le_of_gap](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Corollaries/Subspace/BoxInequality.lean#L756-L796) with its [auxiliary threshold](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Corollaries/Subspace/AuxiliaryParameters.lean#L88-L101). This is an intermediate lemma in a separate rewrite. [Sutherland's verification report](https://math.mit.edu/~drew/alpoge-anon-claude/) concerns the released projects and the original statements. It does not check this specialization or the constants of the rewrite.

Take $T\ge21000$ and write $\ell(T)$ for its binary length. On the cited lemma, (6) holds at all five ranks if
$$
 15 L\ \ge\ 16\cdot 2^{\,2^{48}\cdot8000\,T^4\ell(T)^3}. \tag{8}
$$
Here are the details of the substitution, including the normalization of sides.

* At rank $r$ put $N=N_r$, $J=J_r$, $m=\min a_I$, $M=\max b_I$. Use the $N$ columns $z^{-M}\bigwedge_{i\in I}u_i$ of the scaled compound matrix. The frames are the identity and $F_\pm^{[r]}$. The log sides at infinity are $(a_I-m)L$ and at $v\mid p$ are $(ME-\sum_{i\in I}b_{pi})\log p$. Elsewhere use the identity with sides zero. These are all nonnegative. In Sernau's approximate-root notation take polynomial $X$, zero approximation and zero error matrix. Take $\Lambda=16$, since $8(1+\log 2)+(\log31)/2<16$, the normalized prime sum is $\log10$, and all frame entries are integral of modulus at most one.
* The columns have admissible log lengths $t_I=\sum_{i\in I}\lambda_i-c_r L+\log(r!)$ by expansion of minors. The shortest listed length is separated from the rest by $\gamma_r$ if this is positive. The volume and the total error satisfy
  $$
  V=Nc_rL-e_r A\le2J,\qquad
  V+\sum_I t_I=e_r(S_6-A)+N\log(r!)\le5e_r+N\log(r!).
  $$
  In every row $N\log(r!)<50$. By (4), $|t_I|\le J$. For $r=5$ use $S_6-\lambda_j$ in place of a five-term sum. Each entry has finite denominators dividing $z^M$ and its unscaled numerator has complex modulus at most $r!\,z^{10r}$. Its absolute affine log height is at most $(10r+1)L\le8J$, using also $M\le 6r$.
* Suppose (6) fails. Then $(T+1)(\gamma_r-V-\sum t_I)>(2N+1/8)J$. Take three frames and $q=3$, which also bounds the field degree. The lemma's threshold is $2^{2^{48}\cdot20N^2 T^4\ell(T)^3}$, because $4N\le T$. Condition (8) ensures that $\Lambda$ times this threshold is at most $J$. The conclusion for the first column is $h(Y)\le J/(3T)$, since multiplying by $z^{-M}$ does not change projective height.
* But $S_r\le r S_6/6-r(6-r)\gamma_r/6$ by the separation of the two groups. Thus (3) and (4) imply
  $$
  2h(Y)\ge(1-r/6)A+r(6-r)\gamma_r/6-35>2J/(3T).
  $$
  For the last inequality use the failure of (6), $r(6-r)/6\ge5/6$ and $N\ge6$. This contradiction proves all five tests.

With $T=21000$ the binary length of the exponent of 2 in (8) is 131. With $T=42000$ it is 135. Thus the cited lemma gives
$$
 E<2^{2^{131}}\quad\text{for a solution},\qquad
 E<2^{2^{135}}\quad\text{even for a stop with }\gcd(m,z)\ge z^{3/4}.
$$
The [verifier](../checks/ray24/exterior_gap.py) uses integer arithmetic on the exponents and rational arithmetic on the gap inequalities. It does not check the external lemma.

**Remaining issue.** Proving (6) at $T=21000$ for $d_2=d_5=0$ from $E=225001$ onward would suffice. For this one only needs to rule out the large gaps in these particular lattices. The general Witt vanishing argument in the cited proof imposes (8) before it gives the needed small height. The new bound still leaves an infeasible interval of exponents.

<a id="window-certificate"></a>
## 5. One determinant certificate for an entire interval

**Unconditional result.** The [last 42 centres](../checks/ray24/windows.txt) cover $225001\le E\le2418705$ on all four branches. Together with the [previous certificate](a2-ray24.md#first-pair-certificate) this excludes every solution for $3\le E\le2418705$. Moreover, at every Euclidean stop satisfying the preliminary conditions of (1) with $2001\le E\le2416771$,
$$
 \gcd(m,10^E)<10^{249E/250}.
$$
These claims do not use the height lemma of Section 4, the Subspace Theorem, or the asymptotic (5).

### A fixed lattice for different exponents

Fix a centre $e$, now writing $z=10^e$, $Z=z^2$. Choose a compatible pair of roots $s$ of $-31$ at 2 and 5. Congruences with this coefficient mean simultaneous congruences at those primes. In $\mathbb Z^6$ use columns $(a,b,c,d,f,g)$ satisfying
$$
 248a+s b-Zc\equiv248d+s f-Zg\equiv0\pmod{Z^2},
 \qquad c-2639d\equiv0\pmod z. \tag{9}
$$
The two coefficients of $b,f$ are units and $c,d$ are free before the last condition. Hence the index is $Z^4z=z^9$. Measure a column by
$$
 \rho=\max(|a|/z, |b|/Z, |c|/z, |d|/z, |f|/Z, |g|/z).
$$
The product of the denominators is $z^8$. Simultaneous negation of both roots just negates coordinates $b,f$. This leaves two choices to certify.

At a target exponent $E$, put $z'=10^E$, $t=10^{|E-e|}$, $U'=2639k+14880z'$ and $R=z'/\gcd(m,z')$. For an exact solution $R=1$. Choose the signs matching the stop as in (1). The identity there gives
$$
 (z')^4\mid 400 R(248k+8sX-(z')^2 U').
$$
The following column, multiplied by $400R$, belongs to (9).
$$
 \begin{cases}
 (k,8X,t^2U',\ t^2k,8t^2X,t^4U') & E\ge e,\\
 (t^6 k,8t^6 X,t^4 U',\ t^4 k,8t^4 X,t^2 U') & E<e .
 \end{cases}
$$
Indeed the two deep forms are multiplied by $1,t^2$ in the first case and $t^6,t^4$ in the second. Both linking differences before the common multiplier are $14880t^3 z$. The resulting column is nonzero and has
$$
 \rho\le 20000000\,R\,t^5
$$
by $k<6z'$, $|X|<139(z')^2$ and $U'<31000z'$.

Let $\rho_1\le\cdots\le\rho_6$ be the sizes of **any** six independent columns in (9). A nonzero candidate would be independent of some five of them. Their determinant with it is a nonzero multiple of $z^9$, and expansion gives
$$
 z\le 6!\cdot20000000\,R\,t^5\prod_{i=2}^6\rho_i . \tag{10}
$$
Thus it suffices to check the strict reverse with $R t^5$ replaced by $10^{5h}$. This single calculation excludes all exact solutions in $[e-h,e+h]$. It excludes every stop with $R\le 10^{E/250}$ whenever $5|E-e|+E/250\le5h$, which gives the smaller interval
$$
 \left[\left\lceil\frac{1250(e-h)}{1249}\right\rceil,
       \left\lfloor\frac{1250(e+h)}{1251}\right\rfloor\right].
$$

### Constructing and checking the six columns

Take a basis of $B\equiv s A\bmod Z$. The three symmetric products of its two vectors are obtained by applying
$$
 ((A,B),(C,D))\longmapsto
 \left(AC,\ 4(AD+BC),\ 4(BD+31AC)/Z\right).
$$
The entries are integral. The deep form on the product is $-4(B-sA)(D-sC)$. The determinant of the three rows is $16(AD-BC)^3/Z$ when the basis consists of $(A,B),(C,D)$. Use one copy for each triple in (9). The only remaining condition on the six linear combination coefficients is one linear congruence modulo $z$.

The [generator and verifier](../checks/ray24/window_gap.py) splits this congruence into lower and upper decimal digits. After solving the lower part it substitutes a basis, divides by the lower modulus and solves the upper part. It uses lattice reduction on truncated entries only to propose basis changes. Acceptance tests the roots, the two-dimensional basis, divisibility, the linking equation, independence modulo $1000003$, and (10) with exact integers. In particular it does not require a certificate of LLL optimality. If $n_i=z^2\rho_i$ are the integer sizes, the final strict test is $6!\cdot20000000\cdot10^{5h}\prod_{i=2}^6 n_i<z^{11}$.

The [interval table](../checks/ray24/windows.txt) records $e,e-h,e+h$. The 82 initial centres run from $2010$ to $218867$ and overlap the extension, which begins at $(232000,224272,239728)$ and reaches $(1971983,1906254,2037712)$ after 34 centres. The final eight rows use the geometric progression in (11) and end at $(2340687,2262669,2418705)$. A separate [prefix run](../research/ray24/prefix.py) checks all four branches for $3\le E\le2000$ with no norm sieve, using all roots modulo $2D$ for $E<9$ and the first-pair lift thereafter. Only six pairs enter the two-variable box and none passes all tests. The full replay therefore needs no previous scan state. Run the following from the repository root with Python, gmpy2, SymPy, cypari2 and fpylll. The first command checks the algebra and both unions of intervals. The other three regenerate the witnesses and recheck each determinant bound. Exact endpoints can depend on the reduction routine.

~~~sh
python3 checks/ray24/check_windows.py
python3 research/ray24/prefix.py
python3 research/ray24/run_windows.py --through 2000000
python3 research/ray24/three_sixteenths.py
~~~

### Why intervals proportional to the centre are possible

This last argument uses (5) only to explain the scale. Map a column of (9) into the lattice of Section 1 at full precision by
$$
 (248^2a,\ 248s b,\ 248\cdot2639 Z d,\ 248Z(c-2639d),\
 2639 Zs f,\ 2639 Z^2 g),
$$
where $s$ is now the algebraic root and the two matrices at each prime select the desired local signs. Its length before taking logs is at most a constant times $\rho$. Thus the shortest nonzero rational column has $\rho\ge z^{1/6-o(1)}$. The normalized real lattice in (9) has covolume $z$. By Minkowski's second theorem all six minima consequently have size $z^{1/6+o(1)}$. The same holds inside the product construction since its two copies cost a fixed index at most $16^2$. Indeed each triple has index $16 Z^2$ in $\mathbb Z^3$ before linking, and intersecting with the linking kernel cannot increase the relative index.

It follows that certificates with $h=\lfloor\alpha e\rfloor$ exist for every fixed $0<\alpha<1/30$ at all sufficiently large centres. A geometric progression of centres with ratio below $(1+\alpha)/(1-\alpha)$ then needs only logarithmically many centres up to a prescribed limit. The bit cost per centre still grows with the exponent. The starting point of this asymptotic argument is ineffective, and existence of short columns does not guarantee that the truncated reduction will find them. The finite proof above checks actual columns throughout.

### A sufficient bound with a concrete starting point

There is a weaker numerical target than a full asymptotic with explicit errors. Start at $e_0=2037713$ and let $e_{j+1}=\lfloor 1.02 e_j\rfloor$. At each of these centres it would suffice to find, for each of the two root representatives, six independent columns of (9) of size
$$
                         \rho\le z^{3/16}. \tag{11}
$$
Indeed take $h=\lfloor e/100\rfloor$. Then $5(3/16)+5/100=79/80$, and $6!\cdot20000000<10^{e/80}$. Hence (10) excludes the entire window. The next left endpoint is at most $0.99\cdot1.02e+1$, so the integer windows overlap. This criterion uses only rational integer lattices, and any independent columns suffice. The proof of (5) guarantees (11) eventually but gives no reason to put its starting point at $e_0$.


**Checks and a weaker target.** At $e_0,\ldots,e_7$, for both root representatives, the [progression check](../research/ray24/three_sixteenths.py) verifies the stronger strict inequality $4320\rho_i<10^{\lfloor3e/16\rfloor}$ on all six columns. This excludes nonzero dual vectors of maximum norm at most $720z^{-3/16}$, since all six integral pairings have absolute value less than one. The intervals recorded in the table use the full product in (10). No uniform assertion beyond these checks follows from the computation.

The [dual counting argument](a2-ray24-returns.md) allows many nonzero dual vectors. For a solution in the window, two explicit maps to residues modulo $z$ must be injective on their respective domains and have more than $z^{1/80}$ common values. Bounding just the size of this intersection at the remaining centres suffices.
