# Joint restrictions on the two quaternion directions

Use the [common lift](a2-ray24-digit-biquaternion.md) and write
$W=\Theta^2=\pi^{2n}$, $\kappa=3$ for opposite signs in
$\pi_2,\pi_5$ and $\kappa=1$ otherwise.
The two fields of the lifts are $L=\mathbb Q(s,r)$ and
$L'=\mathbb Q(i,T)$, inside $H=L(i)$. Write
$$
 R=u/u^\tau,\qquad X_1=v/v^\tau,\qquad Y_1=v/v^\iota,\qquad
 Z_0=v v^\iota,\qquad G=g/\bar g .
$$

**Consequences.** If the first lift lies on a small rational
projective plane, then the second lift avoids every small
projective curve, with an explicit power lower bound on the
coefficient heights. This includes every cyclic orbit in the
second quaternion algebra. It also gives a power bound for
congruences on $Z_0\in\mathbb Q(sr)$.
If each lift lies on a small rational plane, the power bound
extends to the Gaussian angular congruences. In particular it
gives a power improvement on the $z^2$ scale of the fourth
root lattice under these two plane hypotheses. These implications
are unconditional and uniform over the 480 templates.

## A polynomial at a synchronized ratio

Write a plane of the first lift in trace form
$$
            h u+h^\tau u^\tau+h^\sigma u^\sigma+h^*u^*=0,    \tag{1}
$$
with $0\ne h\in\mathbb Z[s,r]$. A plane of the second lift has
the form
$$
          l v+l^\tau v^\tau+l^\iota v^\iota
                              +l^{\tau\iota}v^{\tau\iota}=0,  \tag{2}
$$
with $0\ne l\in\mathbb Z[i,T]$. This covers all rational
planes by nondegeneracy of the trace. For example for an integral
row of absolute sum $H_0$ in either power basis, the dual basis
multiplied by 6324 gives such a coefficient with absolute value
at most $6324 H_0$ at every embedding.

Let $H_1,H_2\ge1$ bound the absolute values of the respective
coefficients at all embeddings. For (1) alone set $H_2=1$.
Use the place above 5 where $\pi$ is a unit and any extension
to $H$. Write $C_m=154000 m^4(1+\log m)^2$.

**Theorem.** Assume (1). Take $x=X_1$ or $Z_0$.
If (2) also holds one may take $x=Y_1,\sigma_G$ or $G$ as well.
For any nonzero polynomial $P$ over $\mathcal O_H$ of degree
at most $d\ge1$, with coefficient sum at most $B\ge1$ at every
embedding, and any integer $j_0\ge0$,
$$
 \begin{split}
 v_5(P(x))\ge E-j_0\quad\Longrightarrow\quad
 \kappa E < C_{4d}\big(&4d+10^5 d+j_0\\
                &+4\log(B(10^{25000} H_1 H_2)^d)\big).
 \end{split}                                                   \tag{3}
$$
In particular the same bound with $j_0=0$ holds for an exact
equation in the ratio. The constants are chosen for simplicity.

### The first plane

Use $a,b,e,\mu,\nu$ from the common lift. Put
$$
 j_+=-A f\gamma_0/(2s t),\qquad j_-=j_+^\tau,\qquad
 D=e^\tau/e .
$$
Here $t$ is the imaginary template constant and $d_\pm=c_0H_\pm$. The two norm
equations give
$$
 \frac{u^\sigma}{u^\tau}=j_+ W\left(1+\frac{d_+z}{Ak}\right)
                                            \frac{-2sk}{\delta},
 \qquad
 \frac{u^*}{u}=j_- W\left(1+\frac{d_-z}{Ak}\right)
                                            \frac{-2sk}{\delta}.
                                                                  \tag{4}
$$
An additional ratio comes from (3) of the common lift,
$$
          X_1=D R\frac{V+\ell_- k/b_0}{V+\ell_+ k/b_0}.        \tag{5}
$$
Both expressions in the last fraction are congruent to
$2 b_0 k$ modulo $5^E$, a unit, since $X\equiv-sk\bmod 5^{2E}$
in this orientation. Thus the fraction is one to precision $E$.

For an indeterminate $w$ put
$$
       N=-D(h^\tau+h^\sigma j_+w),\qquad
       J=h+h^* j_- w.                                         \tag{6}
$$
The ratio $N/J$ is nonconstant. Otherwise
$f h h^\sigma=f^\tau h^\tau h^*$ would make $f h h^\sigma$
rational. Its norm down from $F$ has odd order at 13 by the
[template norm obstruction](a2-ray24-digit-quaternion-templates.md#correction-ideals-and-the-two-unit-choices),
since $h h^\tau$ belongs to $K$ and 13 is inert there.
This contradicts rationality. Dividing (1) by $u^\tau$ and
using (4)–(5) gives the pair $(N,J)$ for $X_1$. The exact
identity $Z_0=X_1\ell_+/\nu^\tau$ gives the pair
$(31N/\nu^\tau,J)$ for $Z_0$.

### The second plane

The field norm equations give
$$
  \frac{v^{\tau\iota}}{v}
    =\frac{\ell_-\nu^\tau}{\ell_+\nu}\frac{1}{X_1 Y_1},
   \qquad \sigma_G=\frac{\mu\ell_+}{\nu^\tau}Y_1 .
$$
Divide (2) by $v$ and multiply by $X_1 Y_1$. After replacing
$\ell_-/\ell_+$ by one this gives the pair
$$
     N'=-l^\iota N-l^{\tau\iota}(\nu^\tau/\nu) J,
              \qquad J'=l N+l^\tau J                           \tag{7}
$$
for $Y_1$. This fractional linear change is again invertible.
Indeed $l l^{\tau\iota}$ and $l^\tau l^\iota$ are both positive
and $\nu^\tau/\nu<0$ since $N(\nu)=-31|\mu|^2$.
The pairs for $\sigma_G,G$ are respectively
$$
       (N'',J'')=(31\mu N'/\nu^\tau,J'),\qquad
                             (-is J'',N'').
$$
The last change uses $\sigma_G G=V/k\equiv-is\bmod5^E$.

### Precision and heights

Here are details to allow for all template denominators. There is
a positive integer $M\le10^{2000}$ for each row clearing the constants
$$
   a,b,e,\mu,\nu,f,t,j_+,D,\nu^\tau/\nu,31\mu/\nu^\tau,
             -is,m,\epsilon
$$
and their inverses and conjugates into $\mathbb Z[s,r,i]$.
It also clears the coordinates of $v$. Both the constants and
their inverses have absolute value below $10^{2000}$ at all
embeddings, as verified by the
[checker](../checks/ray24/digit_agent_biquaternion.py).
Each has 5-adic order between $-3000$ and $3000$ by clearing
it and its inverse. This also bounds $v_5(31/\nu^\tau)$
in absolute value by 3000, using the factor 31 directly.

For $E>10^5$ the four entries $u,u^\tau,u^\sigma,u^*$ have
orders in $[0,3000]$ by the first norm and $5\nmid L_\pm$.
The four conjugates of $v$ have orders between $-3000$ and
6000 by (2) of the common lift. Thus $R$ has order at least
$-3000$, and $X_1,Y_1$ at least $-9000$.
Both $G$ and $\sigma_G$ are units by $5\nmid k S$.
Equations (4) differ from $j_\pm W$ to precision $E-3001$,
and (5) from $D R$ to precision $E-6000$. Consequently
$$
                   v_5(J(W)X_1-N(W))\ge E-12000 .
$$
The substitution in (7) costs at most another 9000 from $Y_1$,
and the replacement $\ell_-/\ell_+\mapsto1$ has error of order
$E$. The remaining changes only multiply by fixed constants or
units. For all five pairs $(N_x,J_x)$ this gives
$$
             v_5(J_x(W)x-N_x(W))\ge E-50000 .                \tag{8}
$$
No division by a possibly small value of a linear polynomial
is used. The cases $E\le10^5$ already satisfy (3).

Multiply both entries by $M^6$ to clear their coefficients.
The cleared linear polynomials each have coefficient sum at most
$10^{25000}H_1 H_2$ in every complex embedding, by (6) and (7).
Indeed each summand contains at most five listed constants or
their conjugates and the integer factors $31$. Homogenize $P$
to degree $d$ and substitute the cleared pair. The result is
nonzero by the two determinant tests. At $w=W$ it has valuation
at least $E-j_0-10^5 d$ by (8) and $v_5(x)\ge-9000$.
Its coefficient sum is bounded by $B(10^{25000}H_1 H_2)^d$.
Taking the polynomial norm down to $K$ multiplies the degree
bound by four and raises the coefficient bound to the fourth
power. Every other factor is integral at the specified place.
Now apply the
[power estimate](a2-ray24-compact-direction.md#the-direction-at-the-unit-place)
for $W=\pi^{2n}$ to prove (3). When the loss of precision exceeds
$E$ the conclusion already holds.

## Consequences for the two angular problems

Suppose (1) and (2) both hold. For $\sigma_G=M_0+iN_0$ and a
nonzero pair of integers $(p_0,q_0)$ satisfying
$5^{E-j_0}\mid p_0 M_0+q_0 N_0$, use
$$
     P(x)=(p_0-iq_0)x^2-31(p_0+iq_0)
$$
in (3), with $x=\sigma_G$, since $S\equiv-31\bmod5^E$.
For $g^2=U_0+iV_0$ and $5^{E-j_0}\mid p_0 U_0+q_0 V_0$
use $x=G$ and
$$
                P(x)=(p_0-iq_0)x^2+(p_0+iq_0)
$$
since $G=g^2/k$ and $G\overline G=1$. Both cases have $d=2$,
$B=32(|p_0|+|q_0|)$. In particular every vector of the original
[fourth-precision lattice](a2-ray24-fourth-root.md#gaussian-image)
of nonzero length $V_4$ satisfies
$$
 \kappa E<C_8\left(200008+
       4\log\big(16 V_4 z^{-2}(10^{25000}H_1 H_2)^2\big)\right).
                                                                  \tag{9}
$$
Indeed take $(p_0,q_0)$ equal to the reversed coordinates of
the associated Gaussian vector $\zeta$. Their absolute sum is
below $2|\zeta|<V_4/(2z^2)$ and
$\operatorname{Im}(\zeta g^2)$ is divisible by $5^E$.
Thus $V_4/z^2$ has an effective power lower bound at fixed plane
heights without a spectral comparison.

## One plane excludes small curves in the other algebra

Assume only (1). Suppose in the rational coordinates of $v$
there are two coprime homogeneous integral equations of degrees
$d_1,d_2\ge1$ and coefficient sums $B_1,B_2$. Write
$$
 N_0=4d_1d_2,\quad L_0=\binom{N_0+3}{3},\quad
 B_*=L_0!\left(10^{5000N_0}(1+B_1+B_2)\right)^{L_0}.
$$
Then (3) holds for $x=X_1$, $H_2=1$,
$d=N_0$, $B=(N_0+1)B_*$ and $j_0=20000N_0$.
This statement allows arbitrarily singular or reducible equations.

**Proof.** Work in the graded ring of four variables over $H$,
modulo the two equations. Its degree $N_0$ part has dimension
at most $d_1 d_2(N_0+1)$ by the complete intersection Hilbert
series $(1+\cdots+t^{d_1-1})(1+\cdots+t^{d_2-1})/(1-t)^2$.
Use $Z$ from (6) of the common lift. The monomials
$$
                  v^a (v^\tau)^b (4M Z)^c,
                      \qquad a+b+2c=N_0
$$
number $(N_0/2+1)^2$, strictly more than this dimension.
Thus some nonzero combination is in the ideal. It can be taken
with coefficients in $\mathcal O_H$ of absolute value at most
$B_*$ at every embedding. Indeed take independent columns of
the degree-$N_0$ monomial multiples of the equations and append
the displayed columns until the first dependence. Maximal minors
give the bound by expansion since each column has coefficient
sum at most $10^{5000N_0}(1+B_1+B_2)$. The multiplier $4M$
makes the quadratic integral.

Evaluate at $v$ and cancel the smallest power of $4M z$.
The terms of that degree give a nonzero polynomial $P(X_1)$
after dividing out the corresponding power of $v^\tau$.
Every remaining term contains $z$ and the loss from the other
factors is at most $20000 N_0$ by the local bounds above.
This proves the assertion including the case of a constant
polynomial. In particular a small plane for $u$ forces a power
lower bound for the height of every rational projective line
through $b_6$, by the fixed change of coordinates (5) of the
common lift.

The argument requires the plane for $u$. It does not force
such a plane and does not rule out one simultaneous pair of
general planes.
