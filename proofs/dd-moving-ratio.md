# DD. Dependence of the two original denominators

<a id="result"></a>

## 1. Dropping the common divisor from the dimension count

Assume [(V)](window-torus.md#scope) and use
[the moving denominator notation](dd-common-moving.md#result).
Take convergent normalized lengths, logarithmic sizes and
local valuations, including $w/t$, before forming the sequence
field. The following conclusions require only
$$
                  \operatorname{trdeg}_K K(B,b)\le1 . \tag{1}
$$
In particular $D$ may itself be transcendental over $K(B,b)$.
We have
$$
       \boxed{v_5(Bb)=o(t),\qquad\lim w/t<1.} \tag{2}
$$
Here $w=v_2(5(10^t B+b)+c)$. At either high depth
$w=2n-2$ or $w\ge2n$ it follows that $\lim n/t<1/2$.
The bounds apply in particular if one of the two original
denominators is algebraic, or if $B/b$ is algebraic, over
the torus.

In relative dimension one the geometric curve specified
below has two conjugate ends. Their quadratic field of
definition over the small constants is nonsplit at 2 in
the sense of [the dyadic test](dd-common-moving.md#dyadic).
Both ends are nonreal if $\lim w/t>0$ or if both
$n/t$ and $k/t$ have positive limits.

### The affine coordinates

Use
$$
       u=TB/c,\qquad v=10b/c,\qquad
       p=\frac{v(v+1)}u,\qquad q=\frac{u(u+1)}v .
$$
These functions are integral outside $2,5$ up to bounded
denominators. In fact by the
[simultaneous divisibilities](dd-odd-depth.md#two),
$$
        p=\frac{10Y}{Tc}\frac{10b+c}{X},\qquad
        q=\frac{TX}{10c}\frac{TB+c}{Y}.
$$
Take a smooth model of the torus with $u,v,p,q$ and the
projective conic point, projective over the affine locus
of the displayed functions and the torus with its inverses.

If the dimension in (1) is zero, the
[Laurent conclusions](dd-moving-divisor.md#laurent) and
[depth in dimension zero](dd-common-moving.md#depth) apply.
Assume it is one, so the model just constructed has relative
dimension one by [projective algebraicity](dd-moving-divisor.md#result).
As in [the curve argument](dd-common-growth.md#curve),
the geometric generic curve has genus zero and one or two
missing points, with relative constants $K$ after dividing
torus powers. In the case of two points use $B,1$ in the
[relative coordinate lemma](window-units.md#lemma).

<a id="primitive"></a>

## 2. A leading ratio with a free common divisor

At a common pole of $B,b$ of equal orders let $r$ be
the value of $B/b$. We claim
$$
             \mu(r)\ge -\psi,\qquad
             \psi=\lim(\log_{10}Y)/t<1 , \tag{3}
$$
where $\mu$ is the lowest limiting torus exponent.
If $D$ is algebraic over $K(B,b)$ take also $D,X,Y,R$
in the relative curve model, extending the field if needed.
A pole of the original curve has a point above it in the
completed curve and hence an end above it. Apply
[the leading coefficient comparison](dd-common-moving.md#leading)
to $X,Y$ there. This gives (3), as a further fixed division
of the torus does not change the lowest limiting exponent.

Suppose now that $D$ is transcendental over $K(B,b)$.
Adjoin $D,X,Y,R$ to the affine coordinates and use a smooth
model projective over this affine locus, mapping to the
previous model by resolving the graph. The relative function
field over the previous model is purely transcendental in
$D$. If $B/b$ is constant on the relative curve, (3)
already follows from $v_2(B/b)=0$. Otherwise put the chosen
end at infinity in a coordinate $s$, with the other end
at zero when present. Write
$$
                 B=G B_*,\qquad b=G b_* .
$$
On a one-ended curve take $G$ the monic polynomial gcd
in $s$. On a two-ended curve take the common factor with
the common nonzero roots and their minimum multiplicities,
normalized to have leading coefficient one. Then
$B_*,b_*$ are polynomials or Laurent polynomials of the
same highest exponent $j$ with leading coefficient ratio
$r$. In the one-ended case $j>0$ by nonconstancy of $B/b$.

Let $\theta$ denote the wedge of the base torus logarithmic
differentials and set
$$
        \mathcal L=
        \begin{cases}
         \theta\wedge ds\wedge d\log D &\text{for one end},\\
         \theta\wedge d\log s\wedge d\log D &\text{for two ends}.
        \end{cases}
$$
For $f=B,b$ with respective quotients $f_*=B_*,b_*$
and leading coefficients $C_f$ of these quotients, use
$$
           \Omega_f=\frac GD\, C_f\, a\,\mathcal L^{\otimes m}.
$$
For one end take $m=j$ and $a=1$. For two ends take
$a=s^j$ and take $m\ge1$ at least the number of nonzero
roots of either quotient counted with multiplicity.

### Why the tensor is regular

The ratio $\Omega_B/\Omega_b$ is $r$. Moreover
$\Omega_f/(f/D)$ is a tensor product of logarithmic
wedges, exactly as in
[the original construction](dd-common-moving.md#leading).
Factor only $f_*$, using $d\log(s-a_i)$ for each nonzero
root in the two-ended case and each root in the one-ended
case, and pad with $d\log s$ if needed. Each wedge here
has the additional factor $d\log D$.

At a divisor dominating the torus, work over the splitting
field of the ends. On the geometric generic open curve $s$
is regular and in the two-ended case invertible. Also
$G/D$ is a unit on the open model over the generic point
of the torus. Indeed the ideal generated by $B,b$ is
generated by $G$ on the curve, since $B_*,b_*$ have no
common root there. On the larger model the same ideal
is generated by $D$, since $RXY=D(TX+10Y)+c$ prevents
$X,Y$ from vanishing together. At $D=0$ one can therefore
replace $d\log D$ by $d\log(D/G)$ in $\mathcal L$, since
$d\log G$ wedges to zero. This proves ordinary regularity
at these divisors.

At a vertical divisor use the logarithmic factorization
and regularity of $f/D=X$ or $Y$. The same
[ramification argument](window-curve.md#form) works with
two logarithmic differentials following $\theta$. Above
a local parameter $u_0$ of the divisor, write
$u_0=\text{unit}\cdot w_0^e$ and
$\theta=du_0\wedge\theta_1+u_0\theta_2$ with regular forms
downstairs. The two additional logarithmic factors together
have at most one $dw_0/w_0$, which wedges to zero against
the leading term of $du_0$. Thus each wedge has order at
least $e-1$ upstairs. This gives regularity after descent
as before.

In the conjugate case use the product with the conjugate.
Now the [tensor height estimate](dd-common-moving.md#leading)
applies with exactly the same comparison functions $Y$ at
infinity and $X/r$ at 2 and 5, or their norms. This proves
(3). Removing the common roots before taking logarithmic
wedges is what permits the use of $\psi$ instead of the
size exponent 1 of $b$.

<a id="ends"></a>

## 3. The two local tests

Apply [the pole argument](dd-common-moving.md#ends) to
the original relative curve, using (3) in the equal-order
case. There is a pole of $B$ or $b$ since (1) has dimension
one. As $\mu(Tr)>0$ for equal orders, the same specialization
gives exactly two conjugate ends, nonreal for positive
limits of both $n/t,k/t$. The
[dyadic nonsplitting argument](dd-common-moving.md#dyadic)
uses only this specialization and the projective point.
It applies unchanged. Since $B,b$ are odd regular functions,
this proves $v_5(Bb)=o(t)$.

Suppose $\omega=\lim w/t>0$. We give
the details of the real argument here because $X,Y,D$
need not be functions on this curve. Use the Laurent
coordinate of [the mode calculation](dd-common-moving.md#dyadic)
with $\bar s=M/s$, $\mu(M)=0$. In $5b+c$ all torus
exponents are positive by (5) there and
$$
            v_2(5b+c)\ge\min(t,w).
$$
If the ends are real, use the half-line of the sign of
$s$ at evaluation. For nonreal ends and $M$ constant,
use the real circle $s\bar s=M$, since $M>0$ in that
case. In either situation, on the product of this
component with the positive torus the Laurent functions
$u,v,p,q$ are everywhere defined and satisfy
$$
       up=v(v+1),\quad vq=u(u+1),\qquad
       L^2u^2+(Z/10)^2v^2+1\ge (u+v+1)^2.
$$
The inequality follows by continuity from the projective
conic point. Starting with $u,v>0$ by evaluation and real
closed field transfer, neither can first reach zero.
A single zero with the other positive contradicts the
two product identities. A simultaneous zero is impossible
by the strictly negative linear term $-2(u+v)$ on
subtracting the right side of the inequality. Thus $b$
remains positive, contradicting $b\to-c/5$ along a
nearby integral direction at fixed $s$. The ends must
therefore be nonreal and $M$ nonconstant.

Finally $b$ cannot be constant on the relative curve,
since then $up=v(v+1)\ne0$ would force the nonconstant
$u$ to be a unit on a curve with conjugate ends. If
$\omega\ge1$, the function $(5b+c)/T$ has real logarithm
at most $o(t)$ and 2-adic valuation at least $-o(t)$.
As in [the strict depth argument](dd-common-moving.md#depth),
its pair of opposite nonzero modes forces $M$ constant,
a contradiction. This proves (2).
