# Integral sections and the first quadratic parameter maps

Let $K=\mathbb Q(s)$ with $s^2=-31$ and write $F=K(r)$ for the
function field of directions. Assume a legal point and use
[the notation for the arithmetic fibres](a2-ray24-angle-integral.md).
Write $n,Z,t$ for the given solution and $N,W,v$ for a variable
point of the complete intersection
$$
                 N^2=A v^2-31P,\qquad
                 W^2=D v^2+2fc v N-31c^2 .                  \tag{1}
$$
The parameter $v$ has weight zero in the direction and $N,W$ have
weight one. Write $\mathcal R=\mathcal P+\mathcal T$.

We prove three statements.

* The only sections of the elliptic model over $F$ whose finite
  coordinates are integral at every smooth integral angular vector
  are $O,\mathcal T,\pm\mathcal R,\pm\mathcal Q,\pm(\mathcal Q+\mathcal T)$. Here integrality
  is in the ring of integers of $K$, in the given angular model.
* Over $F$ the parameter degrees on (1) are exactly
  $6j(j+1)+l^2+\mathbf 1_{l\text{ odd}}$, for $j,l\ge0$.
  The first moving sections have degree two. There are eight.
* In each of these eight sections, at **every rational direction**
  where the parameter is finite, if it is rational and 13-integral
  or rational and 29-integral then it is zero. This last test uses
  only the parameter. It does not require rational values of either
  of the other coordinates.

## Arithmetic integrality of elliptic sections

Use the [full group and its height](a2-ray24-angle-joint-rank.md#heights-and-the-full-groups).
If a section has a pole of its abscissa on the projective line
of directions, it cannot satisfy the stated arithmetic integrality.
In lattice coordinates restrict to $(j,1)$ with $j$ an integer.
Except at finitely many directions both the abscissa and the fibre
are regular. Divide the numerator by the denominator over $K$.
The values of the proper fraction have bounded denominators and
tend to zero in the complex embedding. Since the integers of $K$
are discrete, that fraction vanishes. The same argument on $(1,j)$
rules out a pole on the other chart. Thus a finite abscissa must
be polynomial of homogeneous degree four.

The geometric height is then at most four. By the group formula
$3m^2+l^2/2$ for $m\mathcal P+l\mathcal Q$ modulo $\mathcal T$,
the only possibilities modulo this torsion and sign are
$$
       O,\quad \mathcal P,\quad \mathcal Q,\quad
       2\mathcal Q,\quad \mathcal P+\mathcal Q,\quad
       \mathcal P-\mathcal Q .
$$
At $c=0$ the model has multiplicative reduction. The section
$\mathcal R$ has nonsingular reduction there, while
$\mathcal Q,\mathcal Q+\mathcal T$ both have abscissa order two
and meet the node. Thus both mixed possibilities and their
translates meet the node. Their correction at this place alone
is at least $7/8$ by the [local calculation](a2-ray24-angle-joint-rank.md#local-corrections).
Their uncorrected heights are at least $7/2+7/8>4$.
Also $\mathcal P$ has a pole at $Z=0$, and
$x(\mathcal Q+\mathcal T)=-31\cdot625 c^2 B$ is polynomial.
In particular both $\mathcal Q$ and $\mathcal Q+\mathcal T$
have integral abscissas and integral ordinates by the monic
curve equation.

For $2\mathcal Q$ the [duplication formula](a2-ray24-angle-integral.md#the-two-formal-groups)
gives a pole at 2 whenever $c$ is odd, and $2\mathcal Q+\mathcal T$
has a pole at 13 on a primitive direction there. Such vectors exist
by the unit determinant of $u,n$ at 2 and the lattice index prime
to 13. We may avoid finitely many singular directions. The other
listed sections are visibly integral. Thus the full list is
$$
       \boxed{O,\ \mathcal T,\ \pm\mathcal R,\ \pm\mathcal Q,\
                        \pm(\mathcal Q+\mathcal T).}           \tag{2}
$$
Over the rational field of directions it reduces to
$O,\mathcal T,\pm\mathcal R$.

## The degree formula

The covering $\rho$ of (1) has abscissa $b_0/W^2$ with
$b_0=775^2c^4 B$. The [degree-four covering argument](a2-ray24-angle-joint-sections.md#the-covering-map)
is defined over the rationals and remains valid over $F$.
Both $A$ and $B$ have simple geometric zeros, so there are no
$F$-points at infinity or with $W=0$. The image of the rational
points over $F$ is
$$
              m\mathcal P+2l\mathcal Q,\quad
                    m\text{ odd},\quad l\in\mathbb Z ,
$$
with two preimages per element. This uses the full group, including
the fact that $\mathcal T$ is its only nonzero torsion point.

Write $v=U/V$ in coprime homogeneous forms of degree $d_v$ and
write $W=W_1/V$, $N=N_1/V$. The latter numerators are homogeneous
forms of degree $d_v+1$ by (1). The [no-cancellation proof](a2-ray24-angle-joint-sections.md#no-cancellation-in-the-abscissa)
still excludes a common zero of $W_1,V$ using simplicity of
$\Delta$ and excludes a zero of $W_1$ at $B=0$ by parity.
The arguments at $A=0$ and $P=0$ also apply over $K$.
The only change is at $c=0$, where $U$ can now vanish. Put
$w=\operatorname{ord}_{c=0}W_1$. The homogeneous numerator degree
of the abscissa in lowest terms is
$$
                 6+2d_v-\min(4,2w).
$$
The geometric height correction away from $c=0$ is one, from the
two zeros of $B$. At $c=0$ the correction is $2$ when $w=0$,
$3/2$ when $w=1$, and zero when $w\ge2$. The middle case is
impossible since $3m^2+2l^2$ is integral.

Both $\mathcal P+\mathcal T$ and $2\mathcal Q+\mathcal T$ have
nonsingular reduction at $c=0$. Indeed $AB$ is a unit there and
the two abscissas are units. The class of $\mathcal T$ modulo
nonsingular reduction has order two. Hence the image has nonsingular
reduction exactly when $m+l$ is even, equivalently $l$ is odd.
This is exactly the case $w\ge2$. Solving for $d_v$ gives
$$
 \boxed{\quad d_v=6j(j+1)+l^2+\mathbf1_{l\text{ odd}},
                  \qquad |m|=2j+1 .\quad}                    \tag{3}
$$
In particular degree zero is unchanged, while degree two requires
$m=\pm1$, $l=\pm1$, giving eight preimages in total.

## Explicit degree-two maps

Put $d_0=2639$, $H=ft$, $J=Z-sc$ and form
$$
 \begin{aligned}
 U&=s(H^2P-J^2),&
 V&=s(H^2P+J^2)-2H n J,\\
 N_1&=nV+2H J A t^2,&
 W_1&=s c^2\big((d_0t^2+2s^2)Z
                  -2s(c(d_0t^2+s^2)+H n)\big).
 \end{aligned}
$$
Then one section has
$$
               v=tU/V,\qquad N=N_1/V,\qquad W=W_1/V .
$$
Indeed substituting $n^2=A t^2+s^2 P$ and
$Z^2=D t^2+2fc t n+s^2c^2$ gives
$$
 \begin{aligned}
 N_1^2&=At^2 U^2+s^2P V^2,\\
 W_1^2&=D t^2 U^2+2fc t U N_1+s^2 c^2 V^2,\\
 U\bar V-\bar U V&=4s Z c f t^3(2f t A+d_0 c n).             \tag{4}
 \end{aligned}
$$
The last expression is nonzero as a form since $A$ is positive
definite and $c,n,Z$ are nonzero linear forms. Thus the section
is not one of the constant ones and has degree exactly two, by
(3). In particular the displayed $U,V$ have no common zero.
The two independent sign changes of $W$ and $(N,v)$, together
with conjugation, give all eight sections. To see that conjugation
gives a different sign orbit, its parameter cannot equal $v$ by
(4), and cannot equal $-v$ by the nonzero rational value at $Z=0$
computed below.

## The arithmetic of rational parameter values

By (4), rationality of the finite parameter at a rational
direction requires $c=0$, $Z=0$, or $2ftA+d_0 c n=0$.
At $c=0$ it gives zero. At $Z=0$ one has $c\ne0$ and
$$
 v=-\frac{H^2P+31c^2}{d_0 c^2 t}
   =-t\left(1+\frac{60 f t}{d_0 k}\right).
$$
Indeed $H^2 P/c^2=(C^2+X^2)/k^2$ in the rotated axes.
The second summand inside the parentheses has negative order
at both 13 and 29, since $d_0=7\cdot13\cdot29$ and $60ft$
is prime to both.

In the remaining case take $Zc\ne0$. The last factor in (4)
forces $n/c<0$. The rational parts of $U,V$ are
$-62 Z c$ and $-2Z(ft n-31c)$ respectively. Hence
$$
             v=\frac{31c t}{ft n-31c}<0 .
$$
Set $t'=-v$ and $r_0=t/t'$. Then
$$
 \frac n c=-\frac{31(r_0-1)}{ft},\qquad
 \frac{A}{c^2}=\frac{31 d_0(r_0-1)}{2 f^2 t^2},\qquad
 \frac{P}{c^2}=\frac{(r_0-1)(d_0t^2-62(r_0-1))}{2f^2t^2}.
$$
Substitution in the original square for $Z$ gives
$$
               \left(\frac Z{c r_0}\right)^2
                 =\frac{d_0}2 t'(t+t')-31 .
$$
At either of 13 and 29, integrality of $t'$ would make the
right side a nonsquare unit since $-31$ is a nonsquare modulo
each prime. This proves the assertion about all rational directions,
including directions whose elliptic model is singular.

The [checker](../checks/ray24/angle_agent_integral.py) verifies the
identities by polynomial reduction. These obstructions exclude the
first moving maps as sources of decimal parameters. They retain the
original positive constant section in (2) and (3).

## An odd twist coefficient at arbitrary degree

For a section with $\rho=m\mathcal P+2l\mathcal Q$ and $l$ odd,
no smooth rational direction gives a parameter rational and a unit
at 13 or at 29. This applies in particular to every positive
decimal parameter. In contrast to the degree-two calculation,
we impose smoothness in characteristic zero. Bad reduction at
the two primes is allowed.

Fix $p=13$ or 29. Both are inert in $K$, and both give
$d\equiv-31\bmod p$ nonsquare. Work in the primitive scaling at
$p$ as in the [formal calculation](a2-ray24-angle-integral.md#the-two-formal-groups).
All coefficients are integral, and $2\mathcal Q+\mathcal T$
is a formal point of depth one by (4) of that calculation.
Use the original point as origin of (1), identifying its group
with the elliptic model by the isomorphism $\iota$ in
$\rho=\mathcal P+[2]\iota$. Translation by $\mathcal T$ on (1)
is $(v,N,W)\mapsto(-v,-N,W)$, since this is the involution
interchanging the two rational points in the generic fibre of
the covering. It is a translation because it preserves $\rho$
and the difference map takes values in a finite group. The
identity specializes to every smooth characteristic-zero fibre.

The factorization through doubling also specializes: on the
smooth locus in the base the covering is a morphism, using
$G^2=b_0$ at an affine zero of $W$ to take the value $O$.
At infinity $W$ does not vanish in homogeneous coordinates.
Subtracting the origin image, the map is constant on translates
by the full two-torsion by the generic identity, hence factors
through the finite étale quotient by that subgroup. The resulting
isomorphism has degree one on each smooth fibre, since the original
cover still has degree four.

Write $S_1$ for the specialized point of the section. On the
function field, $\iota(S_1)$ before specialization is
$(m-1)\mathcal P/2+l\mathcal Q$ up to rational two-torsion.
Its difference from its conjugate therefore gives
$$
             \iota(S_1-\overline{S_1})=2l\mathcal Q .
$$
Thus $S_1$ is obtained from $\overline{S_1}+\mathcal T$ by a
translation of formal depth at least one. We show that this
translation preserves integral affine coordinates modulo $p$.

Indeed in the elliptic logarithm coordinate, translation acts
with vector field
$$
 \dot v=-2NW,\qquad \dot N=-2AvW,\qquad
 \dot W=-2\{DNv+fc(N^2+A v^2)\}.
$$
For the last identity use $\rho^*(dx/(2y))=-dW/G$
and $\rho=\mathcal P+[2]\iota$, and differentiate (1) for the
first two. The identities of rational vector fields extend
across zeros of the displayed denominators. This is a polynomial
vector field with integral coefficients. At an integral initial
point the series of its flow at time $\tau$ has coefficients in
$(1/i!)\mathcal O_{K_p}$ in degree $i$. For $\tau\in p\mathcal O_{K_p}$
it converges and all positive-degree terms vanish modulo $p$.
For precision on the domain of this argument, the formal
logarithm in the coordinate $-x/y$ also has integral
differential and maps the radius-$1/p$ disk into itself.
The series of the flow composed with that logarithm agrees as
a formal series with the group translation, by differentiation
and the initial condition. The identity continues throughout the
disk: substitute the formal parameterization of the elliptic
point in the algebraic graph of translation and use the convergent
series identities for its homogeneous equations. In particular it
does not require a smooth integral model of (1) on reduction.

If $v$ is a rational $p$-adic unit, both square equations force
$N,W$ to be integral at $p$. The congruence just proved would
give $v\equiv-\bar v=-v\bmod p$, a contradiction.
