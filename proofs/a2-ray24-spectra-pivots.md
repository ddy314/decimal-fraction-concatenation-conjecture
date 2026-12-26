# A pivot comparison for spectral tests of the six forms

The [six-form test](a2-ray24-spectral-frame.md) loses its gain at
overlapping frequencies on two specified intervals. Could a choice
of many small intervals avoid all the troublesome primes? For the
coordinate completions below the answer is negative. We allow holes
of arbitrary size, independent profiles at the two embeddings, and
any number of repetitions of the candidate line. There is no estimate
for primes in short intervals in the proof.

We compare the two sides of Wenxuan Chen,
[*Spectral height inequalities in arbitrary rank*, v1, §§2–3](https://hexagonmath.org/pdf/2612.02852v1#page=3).
The comparison of deficits is an algebraic consequence of the
definitions and local pivot rules. For a nonnegative reference
deficit in the application we use only the two-coordinate case of
the independent orders inequality on the projective line, conditionally.
We do not assume the proposed arbitrary-rank theorem. This is an obstruction to a method. The existence
of an integer solution remains open.

## A general comparison

Use the notation of Chen over a totally imaginary Galois field $K$
of degree $e$. Write
$$
 R(f)=e^{-1}\sum_g\int f(g,u)\,du/u^2,\qquad
 B(f)=e^{-1}\sum_g\int f(g,u)\,du/u .
$$
These two functionals include division by $e$. Define the deficit by
$$
 \mathcal D=\Phi+A^{*,b}/e-\sum_v n_v G_v .
$$
The proposed inequality says $\mathcal D\ge0$ under semistability.

Suppose the finite flags in rank $r$ have upper unitriangular
adapted row matrices $T_v$, integral at all places above the given
prime. Let $\omega_{vi}$ be their decreasing weights of sum zero, and
$\omega_i=\sum_v n_v \omega_{vi}$. Use orthogonal coordinate vectors with
log lengths $\ell_i$ at infinity, the same at every embedding.

On each slot flag use leftmost pivots. Assign the order of each
row to its pivot column. Write $p_i$ for the resulting order at
coordinate $i$, $\mu=\sum_i p_i/r$, and set
$$
 d_i=\omega_i+R(p_i-\mu),\qquad b_i=B(p_i-\mu).
$$
Replace all slot flags by their coordinate pivots, keeping the same
classes and envelope. Replace the finite flags by coordinate flags
with mean weights $-R(p_i-\mu)$ on the axes. For example, put
these weights at all places over a single prime, sorting the axes
by weight. Denote the new deficit by $\mathcal D_0$.

**Pivot inequality.** The reference data are semistable and
$$
 \boxed{\displaystyle
 \mathcal D\ \ge\ \mathcal D_0+\sum_{i=1}^r d_i(\ell_i-b_i).}       \tag{1}
$$
The original data need not be semistable. If they are, then
$\sum_{i\ge j}d_i\le0$ for every $j$, with equality at $j=1$.
In particular (1) rules out a contradiction whenever
$\ell_i-b_i$ is nonincreasing and the coordinate inequality holds.

**Proof.** For the original data evaluate the stability condition
on the span of the axes from $j$ to $r$. In a row space its
intersection dimension is the number of pivots from $j$ onward.
This gives the suffix inequalities. For the coordinate data and any
subspace $Z$, fix any nonzero Plücker coordinate $J$ of $Z$. Projection
to $J$ is injective on $Z$, so intersection with a coordinate subspace
has dimension at most the number of its axes in $J$. Apply this to
the layers and to the finite weight jumps. The centered total on $J$
is zero, giving semistability.

Within a class take a basis of the common refining flag. Clear
earlier pivots from later rows in order and scale each pivot to one,
allowing a final sign to make the determinant one. The first nonzero
column of each row is its pivot. Use the same permutation of coordinate
vectors in the reference class. This preserves the sorted order
lists, all class conditions, the archimedean form, scalar contacts
and different terms.

Compute the local volume $D_v$ before saturation. On each local
component request all rows with larger pivot first, keeping the
layers of each row in order. To bound the pivot for column $i$
from above use the free input $e_i^t$ multiplied by the product
of the kernel generators of all preceding requests with this
same pivot, with multiplicities. Indeed $X_sT_v^{-1}e_i^t$
vanishes in every row with larger pivot and equals $\pm1$ in
the row with pivot $i$. This holds after any label acts. The
Teichmüller shift of that column remains, and the earlier powers
of the current generator cancel in the layer division. Thus the
pivot is at most the one for independent coordinate requests with
the original shifts. For coordinate requests equality holds by the
scalar contact rule. This calculation uses the freedom to interleave
requests in §3.1. It includes contacts between labels at ramified
places as well as contacts between distinct frequencies.

In passing from those independent coordinates to the reference
shifts the weighted sum of $D_v/e$ drops by $\sum_i d_i B(p_i)$.
Indeed a column of weight $w$ contributes $uw$ at frequency $u$
before the frequency discount, and the change to the actual
frequency integral absorbs that discount. The normalized subtraction
$U_v/e$ cancels with the finite correction in the slot heights in
$\Phi$, since each label permutes the places with their weights.
For every row prefix the minor on its pivot columns is $\pm1$.
Its archimedean log volume is therefore at least the sum of the
corresponding $\ell_i$. Each finite flag prefix has initial minor
one and finite correction zero. Summing height differences with
the nonnegative weight jumps gives an excess of at least
$\sum_i d_i\ell_i$ over the reference height expression before the
slot corrections. Subtract the volume bound and use $\sum_i d_i=0$.
This proves (1).

## Reduction of the reference inequality to two coordinates

Suppose $K$ is a Galois CM field. Then $\mathcal D_0\ge0$
follows already from Theorem 10.2 in
[*Absolute spectral height inequalities on the projective line*](https://raw.githubusercontent.com/openai/math/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf),
applied to the two coordinate marks, with Euclidean metrics.
This reduction allows **arbitrary** permutations of the reference
orders from piece to piece.

Indeed let $f_i=p_i-\mu$. In the coordinate reference all height
terms cancel by the chosen finite weights. The resulting deficit is
$$
 \sum_i \left(R(f_i)B(f_i)
      -\frac1e\sum_v n_v C_v(f_i)
      +\frac12\sum_v n_v\delta_v R(f_i^2)\right)+A^{*,b}/e.    \tag{2}
$$
Here $C_v$ is extended to signed functions by its quadratic formula.
The scalar contact subtraction removes exactly the common mean
from the sum of the individual contact forms. Denote the quadratic
form in parentheses by $Q(f_i)$.

Write $A_\Gamma$ for the scalar form with signed arguments and the
negative kernel between every pair of pieces. We have
$A^{*,b}\ge\sum_i A_\Gamma(f_i)$. Within a class the common pivot
permutation gives equality term by term. Across classes the envelope
bound follows by expanding
$\| f(s)/b_s+f(z)/b_z\|^2\ge0$ for two pieces with positive envelopes.
Zero envelopes give zero products. Since $\sum_i f_i=0$, polarization
bounds (2) below by
$$
       \frac1r\sum_{i<j}
          (Q+A_\Gamma/e)(p_i-p_j).
$$
For $h=p_i-p_j$ place $|h|$ layers on the first axis where $h>0$
and on the second where $h<0$. Use total finite weight $|R(h)|$
on the axis carrying the smaller layer mass. This balances the two
axes and gives stability. The envelope $|h|$ is allowed since each
side in a CM field has one label. Group pieces by the sign of $h$
within each component, with zero pieces separate. In (10.4)
equal signs then have the negative kernel and opposite signs the
positive one. Pairs from different components have zero kernel.
Thus the archimedean form is $A_\Gamma(h)$. At each finite place the
two inputs are independent. Their contact sum less half the scalar
contact of $|h|$ equals $C_v(h)/2$. The finite shifts contribute
$-R(h)B(h)/2$ after summation and the different costs
$\sum_v n_v\delta_v R(h^2)/4$. Therefore twice the deficit of
(10.5) is precisely $(Q+A_\Gamma/e)(h)$, proving the assertion.

## Arbitrary coordinate completions

Let $K=\mathbb Q(\sqrt{-31})$, $L=\log z>4600000$, and take the
[fixed row](a2-ray24.md#a-fixed-list-with-height-zero-and-the-remaining-threshold)
$w^t$ of a solution, writing $\lambda=K w^t$. Use the
[upper triangular finite flags](a2-ray24-spectral-frame.md#a-stable-completion)
and put
$$
 a=(1,2,3,3,4,5),\quad \beta=(0,2,3,4,4,6),\quad B_0=19/6,
 \qquad \ell_i=-a_iL.
$$
Thus $\omega_i$ in (1), the mean finite weight, is $(B_0-\beta_i)L$.

Take coordinate orders $c_i(g,u)$ of compact support satisfying
$$
 0=c_1\le c_2\le\cdots\le c_6,\qquad
 c_2\le\bar c=\tfrac16\sum_i c_i,\qquad
 R(c_i-\bar c)=(\beta_i-B_0)L.                                 \tag{3}
$$
For example one may take $c_i=\beta_i f$ for **any** nonnegative
integer step function $f$ with $R(f)=L$. At the identity label,
on slots disjoint from this coordinate data, put $q(u)$ layers
of $\lambda$. Extend $q$ by zero at the other label. The intervals
may be subdivided arbitrarily as in Chen's definitions.

**Result.** Assume the two-coordinate inequality just described.

* If $B(q)\le12L/5$, then $\mathcal D>0$ for every nonzero
  $q$, with no restriction on frequency ratios.
* For $q$ supported in $[b/2,b]$ with $0<b\le2$, the same
  conclusion holds for **every** nonzero $q$, without a bound
  on the orders.

A nonzero profile here means positive on an interval of positive
length. No ordering of the coordinate and line intervals relative
to each other is required.

**First assertion.** The line has pivot 1. Put $R_q=R(q)$ and
$v=(1,0,0,0,0,0)-(1,1,1,1,1,1)/6$. In (1) we have $d=R_q v$
and $v\cdot\ell=2L$. As $c_1=0$,
$$
 \mathcal D-\mathcal D_0\ge
 R_q\left(2L+B(\bar c)-\tfrac56 B(q)\right).
$$
Here $B(\bar c)>0$ by (3). This argument also keeps the
archimedean cost of making many holes in the support.

## The large-order estimate

We give details for $B(q)>12L/5$. The coordinate baseline with
the original finite flags has nonnegative deficit by (1) with
$d=0$. Compare with that baseline using the same partition. Any
line piece and any nonzero coordinate piece must be in different
classes, since $w_1\ne0$ and the latter's first layer omits $e_1$.
Removing the line therefore leaves admissible baseline classes.
Keep the original envelope on coordinate slots and set it to zero
on the removed slots. This is allowed in the imaginary quadratic
field, where each side consists of one label. All cross terms with
coordinate pieces in the original archimedean form are nonnegative.

Compute the local volumes by doing all coordinate requests first.
No two active line frequencies have ratio a nontrivial prime power,
apart from endpoints. At 2 and 5 use input $e_1^t$, which kills
all the coordinate layers. At each line layer multiply also by
the current generator to the power of its layer index, which cancels
on division. Before frequency discount the upper bound is
$u B_0 E\log p+\nu_v(248^2)$, since $k$ is a unit. At 31 the same
column costs at most $\nu_v(248^2)$ **if $31\nmid k$**, as holds
for the ray. Elsewhere this column costs zero unless $p\mid k$.
In that case the second coordinate $248\cdot8sX$ is a unit, by
$\gcd(k,X)=1$. Use $e_2^t$ multiplied by every preceding coordinate
kernel generator to its second order $c_2$ at that slot. At each
such interaction the scalar subtraction costs $\bar c$ times the
same contact, so (3) pays for the entire product. These are upper
bounds after primitive normalization, since the given row is integral.
Keep the different subtraction at 31, whose local log different
is $\tfrac12\log31$.

The line height after centering is at least $3L$ by the last
entry and the common ideal bound in the six-form calculation.
Since $2\log248<L/1000$, we can use $2.999L$ after the fixed losses.
Let $x=1/u$ and write $Q(x)=q(1/x)$ on $[1/b,2/b]$. Denote by
$A(Q)$ the scalar archimedean form for a single class at one label.
Taking all the line pieces in one class gives a lower bound on
the archimedean term, since separating pieces replaces nonpositive
cross terms by nonnegative ones. Twice the increase in deficit
is therefore at least
$$
 \int (2.999-B_0/x)LQ(x)\,dx+
 \frac56\left(A(Q)+\frac{\log31}{4}\int Q^2\,dx\right).        \tag{4}
$$
The factor $5/6$ is $\|v\|^2$. Rescale $x=2t/b$, $1/2\le t\le1$,
and put $h(t)=Q(2t/b)/L$. The scalar form scales by $2/b$, and
$B_0/x\le B_0/t$. Also $\int h(t)\,dt/t>24/5$.

Here is the explicit integral estimate used in (4). With
$\Gamma_0=\gamma+\log(2\pi)$ and $I=[1/2,1]$, Chen (2.5) gives
$$
 A(h)=\frac12\int_I
 \left(-\Gamma_0+\log\frac{t}{\sqrt{(t-1/2)(1-t)}}\right)h(t)^2\,dt
 +\frac14\int_{s<t\text{ in }I}\frac{(h(s)-h(t))^2}{t-s}\,ds\,dt .
$$
Indeed on an indicator of a subinterval the second integral replaces
the outer endpoints of the logarithm by those of the subinterval.
For disjoint intervals the mixed term is exactly the same-label
kernel in (2.5). This verifies the identity for step functions.
Use $1/(t-s)\ge2$ and write $\langle\cdot\rangle$ for uniform
average on $I$. The quadratic part after rescaling dominates
$$
 \int_I C(t) h^2\,dt-K_0 |I|\langle h\rangle^2,\quad
 K_0=5/24,\quad C=K_0+\frac56\left(.858-1.208+
 \frac14\log\frac{t^2}{(t-1/2)(1-t)}\right).
$$
Here $\log(31)/4>.858$ and $\Gamma_0<2.416$. The rational
function in the logarithm has minimum 8 at $2/3$, so $C>K_0$.

Put $f(t)=(B_0+5/4)/t-2.999$, $m_j=\langle f^j/C\rangle$.
Completing the square for this positive quadratic form gives
$$
 \int_I(C h^2-fh)\,dt-K_0|I|\langle h\rangle^2
 \ge -\frac18\left(m_2+\frac{K_0 m_1^2}{1-K_0 m_0}\right).
$$
The minimizer is $(f+K_0 m_1/(1-K_0m_0))/(2C)$.
The [rational check](../checks/ray24/spectra_agent.py) gives
$m_0<2.24$, $m_1<7.25$, $m_2<26.3$ using 256 equal subintervals.
It bounds $f$ at the left endpoint and the rational function at
the point closest to $2/3$. For logarithms it reduces to $[1,2]$
and bounds the tail of the series for $2\operatorname{atanh}$
by a geometric series. The right side is greater than $-5.9$.
The omitted linear term is $(5/4)\int_I h(t)\,dt/t>6$.
This proves positivity in (4).

The pivot comparison also applies to candidate subspaces of higher
rank and noncoordinate layers. In that setting (1) is a sufficient
test on their projected orders. It does not exclude all choices of
flags or a different coefficient space.
