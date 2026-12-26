# Both fourth-precision residues are centred at a solution

Use the [root lattice and notation](a2-ray24-fourth-root.md) for one of
the four branches. The bound here is unconditional, including the
finite calculation. It applies at every $E\ge3$.

**Theorem.** If the branch has a solution then every nonzero vector
of $\Gamma_R$ satisfies
$$
                          V>512z^2.                         \tag{1}
$$
Consequently on **both** vectors of **any** Gauss-reduced basis,
the functional $(rk+bX)/G$ equals the centred residue of $3b/R$
modulo $m$. This gives a two-rounding test for the original problem
that uses no square test. The estimate at the first vector alone in
the [one-vector argument](a2-ray24-fourth-root.md#the-exact-test)
does not initially justify centring at the second vector.

## A finite obstruction independent of the exponent

Suppose instead $0<V\le512z^2$. Use the lifts $u,\mu$ from (6) of
the one-vector argument. The two Cauchy bounds there give
$$
 |u|\le 8\cdot512/620<7,\qquad
 |\mu|\le259\cdot512/1230<108,\qquad
 0<|Q|\le512^2/1230<214 .
$$
If $u=0$ then $mk\mid b$ while $|b|\le512z/25<mk$, again impossible.
Choosing the sign of the vector gives $1\le u\le6$. The sign of $\mu$
is immaterial in the next two identities. Put $P=\mu^2+18Q$.
The norm bound (10) gives $0<P<16384$. Equations (2) and (3) give
$$
 \begin{aligned}
 N_0^2&=dP+18h^2Q,\\
 (3b)^2&=m^2 P+2m u N_0+d u^2 .                            \tag{2}
 \end{aligned}
$$
In particular $3264P>625\mu^2$, since
$N_0^2+31P=(3264P-625\mu^2)z^2/4$.

The [verifier](../checks/ray24/fourth_sieve.py) starts from all
triples $(Q,u,|\mu|)$ satisfying the integer bounds just given.
At each stage it replaces each retained exponent residue by **all**
of its lifts to the next period $D$. For each prime in that stage
it checks $10^D\equiv1\pmod p$, then evaluates $z=10^E$ using the
new residue. All denominators in $d,h,m$ are units. At least one
root of the first equation in (2) must also make the second right
side a square, allowing zero in both tests. At $p=3$ this relaxes
the second condition as it allows any square. Different primes may
use different roots. Thus an actual solution survives each stage.

| Period | Triples left | Pairs of a triple and an exponent residue |
|---:|---:|---:|
| 1 | 216516 | 216516 |
| 2 | 98708 | 197416 |
| 6 | 22442 | 49024 |
| 12 | 6234 | 13954 |
| 24 | 1739 | 4008 |
| 120 | 3 | 6 |
| 840 | 0 | 0 |

The last row proves (1). The finite computation concerns the scale
of a vector, with no upper cutoff on $E$.

An independent [Lean check](../checks/ray24/FourthSieve.lean)
proves `Ray24.no_short_parameters` for (2) after clearing the
two denominators by $4$ and $4\cdot125^2$, with variables
$a=|\mu|$, $n=N_0$ and the Lean variable $b$ standing for $3b$.
It proves that the reductions of any integral witness survive each
lift, then uses `native_decide` to check the finite search. This
version uses only moduli below 500 and ends at period 1680.
The native computation relies on the Lean compiler. The geometric
bounds giving the input ranges and the reconstruction below are
proved here on paper.

## A second rounding and a reconstruction without a conic test

Let $(r_i,b_i)$, $i=1,2$, be the rows of a Gauss-reduced basis
in the metric $V$, ordered by length and oriented with
$r_1 b_2-r_2 b_1=H$. By the lower bound on the sine of the basis
angle and (1), a solution implies
$$
 V_2\le\frac{2H\sqrt d}{\sqrt3 V_1}
   <\frac{52H}{512\sqrt3 z},\qquad
 \frac{|r_i k+b_iX|}{G}\le\frac{8zV_2}{G}
   <\frac{416}{512\sqrt3}m<\frac m2.                       \tag{3}
$$
Hence for each $i$ take $u_i$ to be the unique lift in
$[-m/2,m/2)$ of $3b_i/R$ modulo $m$. A tie already rules out a solution.
Writing $r,b,u$ for the corresponding two-entry columns, set
$$
                 k=\frac{\det(u,b)}m,\qquad
                 X=\frac{\det(r,u)}m .                        \tag{4}
$$
These are the only possible values on the branch, by inverting
$kr+Xb=Gu$. At this point a branch passes exactly when the
[original windows, integrality and coprimality conditions](a2-ray24.md#1-integer-recovery-first-pair-tests-and-the-finite-certificate)
hold for $k,N=(X+30zk)/31$ and the resulting third numerator.

Here is why no further equality is needed. In fact the following
identities hold for **any** lifts $u_i$ satisfying the two congruences,
even without assuming a solution. Write $r=Ht-Rb$, so $t$ is integral
and $\det(t,b)=1$. We have $m\mid\det(u,b)$, and hence
$$
 X=Rk+G\det(t,u),\qquad
 R\det(t,u)\equiv3\pmod m,\qquad RX\equiv d k+3G\pmod H .
$$
This proves integrality of $k,X$ and of $N$ since $R\equiv z\pmod{31}$
and $31\mid G$. Moreover
$$
 \begin{aligned}
 31P(N,k,z)&=X^2-dk^2-6Gk+C^2\\
  &=(X-Rk)^2+2k(RX-dk-3G)+(d-R^2)k^2+C^2\equiv0\pmod{2H},
 \end{aligned}
$$
where $P(N,k,z)$ is the original polynomial, $G^2=2h^2 H$ and
$C^2=18H$. On the original box $|31P(N,k,z)|<1550 z^4<2H$ by
the [Euclidean argument](a2-ray24.md#a-single-euclidean-stopping-test-for-the-first-pair).
This proves the claimed equivalence.

The rounding rule does not show that the recovered point misses the
window at every exponent. In particular (1) is weaker asymptotically
than the ineffective product bound (13) of the one-vector argument.
