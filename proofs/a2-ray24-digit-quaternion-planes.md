# A power gap for the second minimum in every rational plane

Use the [congruence lattice](a2-ray24-digit-quaternion.md#the-two-congruences)
$\Lambda$ for any of the 480 templates, whether or not there is
an actual lift. Length here is the maximum norm of the four integral
coordinates. Write $\kappa=3$ for the cube signs and $1$ otherwise.

**Theorem.** For every nonzero rational hyperplane with integral
row $L$ of absolute coefficient sum $H$,
$$
 \boxed{\displaystyle
 \lambda_2(\Lambda\cap\ker L)>
       \frac{\sqrt z}{H}\exp\left(\frac{\kappa E}{4\cdot10^7}
                                              -1700\right).}   \tag{1}
$$
Here $\lambda_2$ is the smallest length bound admitting two
linearly independent vectors. In particular the natural $\sqrt z$
scale in a fixed rational projective plane eventually allows at
most one direction, with an effective starting exponent. No
upper bound on the first minimum of this particular intersection
is assumed.

## Transporting a second short vector

Let $v,w$ be nonzero vectors of $\Lambda$ of lengths at most
$M\sqrt z$, $M\ge1$. In the coordinates of the congruences
write $a,b,c,d$ for $v$ and $a',b',c',d'$ for $w$.
Consider the imaginary quadratic field $D=\mathbb Q(sr)$.
The following operators act on the rational space of $L'=K F$,
where $K=\mathbb Q(s)$ and $F=\mathbb Q(r)$:
$$
      g+h J,\qquad g,h\in D,\qquad J(x)=f x^\tau.
$$
Here $J^2=f f^\tau$ and $Jg=\bar gJ$. Every nonzero operator
of this form is invertible. Indeed
$g\bar g-f f^\tau h\bar h$ cannot vanish for a nonzero pair,
as $v_{13}(f f^\tau)$ is odd and 13 is inert in $D$
($-1581\equiv5\bmod13$). Multiplication by $\bar g-hJ$
gives this scalar. This is a second presentation of the division
action needed for the norm estimate.

The operator taking $v$ to $w$ is obtained by solving for $g,h$
in the two rows indexed by $1,\sigma\tau$. Put
$$
 \begin{aligned}
 D_0&=2639(f^\tau a c-f b d),\\
 G_0&=2639(f^\tau a' c-f b d'),\\
 J_0&=2639(a d'-a'd).
 \end{aligned}
$$
All three are negated by $\sigma\tau$, and $D_0$ is a nonzero
rational multiple of $r$. Thus $g=G_0/D_0,h=J_0/D_0$ belong to
$D$ and $g a+h f b=a'$.

The crucial point is that this operator has a representative of
height bounded independently of $E$. With the congruence constants
$\lambda,\mu_\pm,T$ put
$e_v=\lambda c-\mu_+T b$ and $e'_v=\lambda d-\mu_-T a$,
and similarly for $w$. Then
$$
 \lambda G_0=2639(f^\tau a'e_v-f b e'_w),\qquad
 \lambda J_0=2639(a e'_w-a'e'_v).
$$
For $D_0$ take $w=v$ in the first identity. Each of
$D_0,G_0,J_0$ belongs to $\mathbb Z[s,r]$ and has valuation
at least $E-501$ above 2 and 5, since the constants $2639f$,
$2639f^\tau$ are integral and $v_p(\lambda)\le500$. This
holds at the chosen unit side and hence everywhere above these
primes by the sign change under $\sigma\tau$.

After multiplication by $10^{503}/z$ all three still belong to
$\mathbb Z[s,r]$. Indeed the coefficients in this basis of an
algebraic integer have denominators dividing 6324 by taking
traces, and $v_2(6324)=2$, $v_5(6324)=0$. Write the scaled
quantities as $D_1,G_1,J_1$. All their complex absolute values
are at most $10^{540}M^2$, using $|a|,|b|,|c|,|d|\le60M\sqrt z$
and $|2639 f|,|2639 f^\tau|<10^{28}$.

Consequently the operator
$$
                   B=2639r(G_1+J_1J)
$$
has an integral matrix, takes $v$ to a nonzero **rational**
multiple of $w$, and has each matrix entry at most $10^{600}M^2$
in absolute value. This follows by applying it to the four basis
elements and recovering coefficients by the inverse embedding
matrix. If $v,w$ are independent, $B$ is nonscalar. Then $L$
and $LB$ are linearly independent for every nonzero rational row
$L$. Otherwise $B$ would have a rational eigenvalue, and subtracting
it would give a nonzero singular operator in the division algebra.

## The line polynomial gives the gap

Suppose $L$ annihilates both vectors. The primitive direction of
$v$ then lies on the line defined by $L$ and $LB$. Its primitive
Plücker height $W_0$ is at most $10^{601} H^2 M^2$, by the
complementary minors. For any line, the nonzero
[determinant polynomial](a2-ray24-digit-quaternion.md#all-lines-of-height-at-most-four)
has degree at most two and coefficient sum at most
$10^{100} W_0$. On passing to the primitive representative
the common 5-adic order costs at most
$l=2000+\lceil 2\log_5 M\rceil$ by the
[short-vector bound](a2-ray24-digit-quaternion.md#imprimitive-short-vectors).
Taking the even product and applying the same polynomial estimate
therefore yields
$$
 \begin{aligned}
 \kappa E
 &<154000\cdot16(1+\log2)^2
       \big(4+l+2\log(10^{701}H^2 M^2)\big)\\
 &<4\cdot10^7\big(1000+\log(HM)\big).
 \end{aligned}
$$
When $l+2>E$ the first inequality already holds numerically.
The last inequality follows from $\log 2<0.7$,
$\log 10<2.31$, $\log5>1.6$.

Apply this with $M=\max(1,\lambda_2/\sqrt z)$. When $M>1$ it
implies (1) directly. When $M=1$ the right side of (1) is less
than $e^{-700}\sqrt z$. The same nonzero integer $q_v$ used
in the short-vector bound satisfies
$10^{-502}z\le |q_v|\le10^{45}\|v\|_\infty^2$.
Hence even the first minimum exceeds $10^{-274}\sqrt z$,
completing the proof.

The [checker](../checks/ray24/digit_agent_quaternion_identities.py)
verifies the transport identities and the numerical margins.
For a single plane the theorem uses the absence of rational
eigenvalues. It leaves one possible short direction in that plane.
