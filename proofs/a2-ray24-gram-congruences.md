# Linear congruences on the rotated Gram matrix

Use the [rotation](a2-ray24-rotated-gram.md) of a hypothetical solution.
Write $E=3d+t$, $0\le t\le2$, $q=10^t$, $z=10^E$, $s^2=-31$ and
$$
 \pi=(1+u s)(1+2v s)/2,\quad u,v\in\{1,-1\},\qquad
 \alpha=\pi^{2d}=U+sV .
$$
Choose the signs as in the rotation, so that at the place over 5
where $\pi$ is a unit we have $X\equiv sk\pmod{5^{2E}}$.
Put
$$
 \mathcal G=6400(D,M,F)=(|P|^2,P\cdot Q,|Q|^2),\qquad
 P=80R,\quad Q=80T,\qquad
 r=\begin{cases}3&u=-v,\\1&u=v.\end{cases}
$$
Both vectors $P,Q$ are integral, with
$|\det(P,Q)|=6400(744/5)q^2$. The results here concern congruences,
so in particular the coefficient on $z$ in an exact relation
$a\mathcal G_1+b\mathcal G_2+c\mathcal G_3=e z$ is unrestricted.

**Two relations.** If two independent integral rows annihilate
$\mathcal G$ modulo $5^{E-j}$, $0\le j\le E$, their largest absolute
two-rowed minor $H$ satisfies
$$
      \boxed{\quad rE<154000\big(\log(90000\cdot5^t H)+j\big).\quad}  \tag{1}
$$
The same bound holds for the maximum norm of any nonzero integral
triple whose cross minors with $\mathcal G$ vanish modulo that power.
No unit assumption on this triple is needed.

**One relation.** Suppose $(a,b,c)\ne0$ annihilates $\mathcal G$
modulo $2^m$ and $H_1=\max(|a|,|b|,|c|)$. Put $\Delta=4ac-b^2$,
$e_2=11+2t$. Then
$$
 \begin{array}{ll}
  2^m\le 2^{2e_2+1}H_1 &\text{if }\Delta=0,\\
  2^m\le 2^{e_2+1}\sqrt{|\Delta|}\le 2^{e_2+1}\sqrt 5 H_1
     &\text{if the signed odd part of }\Delta\text{ is }1\bmod4 .
 \end{array}                                                    \tag{2}
$$
These bounds are unconditional. They do not exclude a single relation
with odd part $3\bmod4$. With an [additional curve equation](a2-ray24-gram-elimination.md)
the estimate at 5 applies to a single row of any discriminant.
For a [single row at both primes](a2-ray24-gram-local.md), the
unit square test gives at most two residue classes of exponents
modulo 16 or 8 in the parameter $d$ for each fixed $t$ and signs.
Both (1) and (2) are on the rotated coordinates.
The [joint count](a2-ray24-intersection.md) uses a different lattice.

## A power seen at the unit place

Let $v_5(5)=1$ at the place specified above, and write
$$
 h=D+31F=q^2(2639 k/4+3720z),\qquad \delta=D-31F+2sM .
$$
The rotation identity gives
$$
 \alpha^2\delta=z^2h/q^2-62k+2sX\equiv-124k\pmod{5^{2E}},
 \qquad v_5(h)=2t .
$$
Thus the congruence
$$
             2639 q^2 \alpha^2\delta +496h\equiv0
                          \pmod{5^{E+2t}}                     \tag{3}
$$
contains just one varying algebraic power. This choice of place
keeps the degree in the logarithm estimate equal to two.

For a nonzero integral triple $Y=(y_1,y_2,y_3)$ of maximum norm $H$
put
$$
             h_Y=y_1+31y_3,\qquad \delta_Y=y_1-31y_3+2s y_2.
$$
It suffices to prove (1) when the cross minors of $Y,\mathcal G$
vanish as specified. Indeed the cross product of the two rows has
this property by the vector triple product. In these coordinates,
$6400(h\delta_Y-h_Y\delta)$ is divisible by $5^{E-j}$. Multiply by
$2639q^2\alpha^2$, use (3), and divide by $6400h$. We obtain
$$
     v_5(2639q^2\pi^{4d}\delta_Y+496 h_Y)\ge E-j-2 .           \tag{4}
$$

### Heights and precision

Write $B=\log(90000\cdot5^t H)+j$ and assume $rE\ge154000B$.
In particular $E>50000$. The two quantities $h_Y,\delta_Y$ cannot
both vanish. We have $|h_Y|\le32H$, $|\delta_Y|\le34H$ at both
complex embeddings. If nonzero, their valuations are bounded above
by $\log_5(32H)$ and $2\log_5(34H)$ respectively, by taking norms.
So neither can vanish by (4). Define
$$
           \beta=\frac{-496 h_Y\pi^t}{2639q^2\delta_Y}.
$$
Then
$$
 v_5(\pi^{4d+t}-\beta)\ge E-j-2-2t-2\log_5(34H)>E-2B,\qquad
 h_{\rm abs}(\beta)\le B.                                    \tag{5}
$$
For the height, the numerator and denominator have complex modulus
at most $2639\cdot34H\cdot10^{2t}$. At each prime above 2 or 5
dividing $\pi$ both orders are at least $2t$, since the order of
$\pi$ there is three. At the other prime above 2 both orders are
also at least $2t$ since $16\mid496$. The square root of the common
ideal norm is at least $10^t2^t$, proving the second bound of (5).
The first bound shows $\beta$ is a unit at our chosen place.

If $r=3$, put $\xi=-(3+v s)/2$, so $\xi^3=(63+v s)/2=\pi$.
Otherwise put $\xi=\pi$. Write $N=r(4d+t)$. We have
$$
 \pi^{4d+t}=\xi^N,\qquad E\le N\le 4rE/3,\qquad
 h_{\rm abs}(\xi)=\frac{3\log10}{2r} .
$$
In particular $\xi^N\ne\beta$ by the heights.

### Two logarithms

First suppose $\xi,\beta$ are multiplicatively dependent. At the
other prime above 5 the valuation of $\xi$ is $3/r$. Taking
valuations in a dependence gives $\beta^3=\pm\xi^a$ with
$a=r v_{\bar5}(\beta)\in\mathbb Z$, since the only roots of unity
in $\mathbb Q(s)$ are $\pm1$. By height $|a|<3B$.
Then $0<3N-a<13E$. Taking the twelfth power of $\xi^N/\beta$,
the binomial valuation formula gives
$$
 v_5(\xi^N-\beta)\le v_5(\xi^4-1)+v_5(3N-a)
                 <18+\log_5(13E).
$$
Here $\xi^4\equiv1\bmod5$ and the absolute norm of $\xi^4-1$
is at most $(10^6+1)^2<5^{18}$. This contradicts (5).

In the independent case use
[Bugeaud–Laurent as stated in Bugeaud, Proposition 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa80/aa8032.pdf#page=4).
The local residue degree at 5 is one and the global degree is two.
Use $a_1=3.454/r$, $a_2=B$ as the logarithmic height parameters,
both above $\log(5)/2$. With $x=rE/B\ge154000$,
$$
 b'=N/(2B)+1/(2a_1)<0.667 x.
$$
The coefficient $1920\cdot3.454/(\log5)^4$ is below 990.
Multiplying the valuation estimate by $r/B$ and using (5) gives
$$
        x-2r<990\max\{\log(0.667x)+0.877,5\log5,5\}^2 .
$$
At $154000$ the maximum is less than $12.42$ and the right side
is below $154000-6$. Its ratio to $x$ decreases thereafter.
This proves (1).

## The dyadic calculation

Now use the notation of (2) and interchange $P,Q$ if necessary so
$a\ne0$. The case $a=c=0$ does not meet either hypothesis.
Write $A=2aP+bQ$. Then
$$
  4a(a|P|^2+bP\cdot Q+c|Q|^2)=|A|^2+\Delta |Q|^2,\qquad
  v_2(\det(A,Q))=1+v_2(a)+e_2 .
$$
For an integral pair $V\ne0$ put $w(V)=\min_i v_2(V_i)$.
Its squared length has valuation $2w(V)$ or $2w(V)+1$ and odd
part $1\bmod4$, by squares modulo eight. Also
$w(A)+w(Q)\le1+v_2(a)+e_2$. If $\Delta=0$, these facts give
$m+2+v_2(a)\le 2(1+v_2(a)+e_2)+1$, proving the first bound.

If the odd part of $\Delta$ is $1\bmod4$, adding the two terms
on the right loses at most one bit beyond their smaller valuation.
Using the arithmetic mean as an upper bound for the minimum gives
$$
 m+2+v_2(a)\le 2+w(A)+w(Q)+v_2(\Delta)/2
             \le 3+v_2(a)+e_2+v_2(\Delta)/2,
$$
which proves (2).

## A scalar form and the cost of a line of residues

The proof from (4) onward is independent of the unknown point. In
particular, for the lattice of integral $Y$ defined by (4) **alone**,
every nonzero vector has maximum norm greater than
$$
               \frac{\exp(rE/154000-j)}{90000\cdot5^t}.        \tag{6}
$$
This holds also when $E-j-2\le0$, as the bound is then trivial.
The choice of the unit place above 5 is part of this assertion.

For an application let $M=5^E$, and centre $b\mathcal G/M$ modulo
one for a set of distinct integers $b\bmod M$. Suppose the centred
vectors lie on one rational line and have maximum norm at most
$\epsilon<1/2$. Let $Y$ generate the primitive integral points on
the line, $H=|Y|_\infty$, and let $g=5^j$ be the gcd of $M$ and
all those $b$. Then every cross minor of $Y,\mathcal G$ multiplied
by each $b$ is divisible by $M$. By Bézout, (1) applies and
$$
              gH>\frac{\exp(rE/154000)}{90000\cdot 5^t}
$$
since $\log 5>1$. Each centred vector is a multiple of $gY/M$
by primitivity. At most $5^{2+2t}$ residues can give the same
vector since $v_5(6400h)=2+2t$. Consequently the number of residues
is at most
$$
       5^{2+2t}\left(1+180000\cdot5^t M\epsilon\exp(-rE/154000)\right).
$$
This is a power saving in that projection. A distribution spanning
a plane or the full space is outside the argument.

The [arithmetic checks](../checks/ray24/gram_congruences.py) verify
the identities in (3) and (4), specialize all four choices from
$E=3$ to 30, test the odd-part cases and use rational bounds on
exponentials for the logarithm constants.
