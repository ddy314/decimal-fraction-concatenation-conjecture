# A coefficient bound for the Gram matrix after division by a fixed power

Let $z=10^E$, $E\ge3$, and put $L=\log z$. Use the
[Gaussian pairs](a2-ray24-angular.md#projection-of-the-exact-solution)
of a hypothetical solution. In vector notation
$$
 |A|^2=k,\qquad B=(XA+c z^2 JA)/k,\qquad
 c=744/5,\qquad J(a,b)=(-b,a).
$$
Here $A,B$ are integral, $A\cdot B=X$, $\det(A,B)=cz^2$ and
$$
                  |B|^2+31|A|^2=z^2 l,\qquad
                  l=(2639/4)k+3720z .
$$
These equations use the Euclidean dot product.

Put $s^2=-31$, $K=\mathbb Q(s)$, $d=\lfloor E/3\rfloor$ and
$z_0=10^{3d}$. At each of 2 and 5 choose the place of $K$ where
$X+sk$ has the higher order. Take
$$
 \pi=\frac{1\pm s}{2}(1\pm 2s),\quad
 \alpha=\pi^{2d}=U+sV,\quad R+sT=(B+sA)/\alpha ,
$$
choosing each sign so its factor vanishes at the chosen place.
The factors have norms 8 and 125, each supported on one prime
over its rational prime. Thus $\alpha\bar\alpha=z_0^2$.
The vectors $R,T$ are rational with $80R,80T$ integral. In fact
$k$ is a unit at the two primes. On the chosen sides $X+sk$
has orders at least $2E-3,2E$, and $cz^2$ has orders $2E+3,2E-1$.
This makes $40(R+sT)$ integral over $\mathbb Z$, which suffices
since the ring of integers has basis $1,(1+s)/2$.

Define
$$
 D=R\cdot R,\quad M=R\cdot T,\quad F=T\cdot T,\quad
 l_0=D+31F=(z/z_0)^2l .
$$
Then
$$
 \begin{gathered}
 DF-M^2=c^2(z/z_0)^4,\qquad A=VR+UT,\qquad B=UR-31VT,\\
 (1-aV^2)D-2aUV M+(31-aU^2)F=3720(z/z_0)^2 z,
 \qquad a=(2639/4)(z/z_0)^2.                                  \tag{1}
 \end{gathered}
$$
In particular (1) keeps both the determinant and the trace restriction
in the joint count. The coefficients $U,V$ are fixed by the exponent
and the choice of local signs.

**Theorem.** Suppose $P$ is a nonzero integral homogeneous polynomial
in three variables of degree $m\ge1$, with coefficient sum
$H=\|P\|_1$. Uniformly in all its coefficients and both local signs,
$$
 P(D,M,F)=0\quad\Longrightarrow\quad
       L<10^{31}m^9(20m+\log H).                              \tag{2}
$$
This applies in particular to every rational plane through the origin
containing this Gram triple. Below we extend it to
[arbitrary polynomials modulo the determinant](#inhomogeneous-relations).
A [separate estimate at 5](a2-ray24-gram-congruences.md) handles
two linear relations modulo $z$ with much smaller constants.
One general relation involving $z$ remains outside these estimates.

## Approximating a rotation

It suffices to prove (2) when $P$ is not divisible by the determinant
polynomial. Remove all such factors, since the determinant value is
nonzero. For clarity, the coefficient bound after removal follows
by writing $P$ as a polynomial in the middle variable and dividing
by the monic polynomial $M^2-DF$. If $j$ factors were removed,
expand $(1-DF/M^2)^{-j}$ at infinity. Only powers through
$\lfloor m/2\rfloor-j$ contribute to the polynomial quotient, so
the coefficient sum is at most $2^m H$. Below we use $m$ for the
**original** degree, $h\le m$ for the remaining degree, and $P_0$
for the quotient. A constant quotient cannot vanish.

Put $\eta=\bar\pi/\pi$, $n=2d$, $\omega=\eta^n$. Then
$|\omega|=1$, $h_{\rm abs}(\eta)=\log 1000$ by the coprime ideals,
and
$$
   \frac{D-31F+2sM}{l_0}
      =\omega\left(1+\frac{-62k+2sX}{z^2 l}\right).             \tag{3}
$$
Indeed the dot product of $B+sA$ with itself equals
$z^2 l-62k+2sX$. In the ray window the correction has modulus
less than $1/z$. Write
$$
    p(t)=\left(\frac{2+t+t^{-1}}4,
        \frac{t-t^{-1}}{4s},\frac{2-t-t^{-1}}{124}\right).
$$
The real triple $(D,M,F)/l_0$ differs from $p(\omega)$ by at most
$1/z$ in each coordinate. Both triples have sup norm at most one.
Define the polynomial
$$
                 Q(t)=(124s t)^h P_0(p(t)) .
$$
Its coefficients are algebraic integers of $K$, its degree is at
most $2m$, and it is nonzero since $p(t)$ parametrizes a dense
part of the determinant conic after projectivization. For example
the inverse on $D+31F\ne0$ is $(D-31F+2sM)/(D+31F)$.
Write $b=20m+\log H$. The coefficient sum of $Q$ in either
embedding is at most $e^b$ by substitution. Telescoping each
monomial between the two triples gives
$$
                    |Q(\omega)|\le e^{b-L}.                   \tag{4}
$$
Here $(124|s|)^h h\,2^m\le e^{20m}$.

Assume $L\ge100mb$. The leading coefficient of $Q$ has modulus
at least one by the imaginary quadratic norm. Thus $Q$ is
nonconstant and there is a root $\beta$ with
$$
 |\omega-\beta|\le e^{-L/(3m)},\quad
 D_0=[K(\beta):\mathbb Q]\le4m,\quad h_{\rm abs}(\beta)\le 2b .
                                                               \tag{5}
$$
For the height use the ordinary local polynomial root bound at each
place and the product formula for the leading coefficient.
In particular $\beta\ne0,\omega$, since
$h_{\rm abs}(\omega)=n\log1000\ge L$.

## A logarithmic estimate uniform in the root

We give the constants to specify the dependence on $H$. Use
[Matveev's bound in the form of Theorem 2.5.1, pp. 36–37](https://pure.manchester.ac.uk/ws/portalfiles/portal/337485625/FULL_TEXT.PDF#page=36).
For $r=2$ or 3 independent logarithms in a complex field of degree
$D_0$, take parameters $A_i\ge\max(D_0 h_{\rm abs}(\gamma_i),
|\log\gamma_i|,1)$ and a nonzero last coefficient. For a linear
form $\Lambda$ in these logarithms with integer coefficients $b_i$,
put $B_0=\max(1,\max_i |b_i|A_i/A_r)$. The stated inequality implies
$$
 -\log|\Lambda|\le
 10^{14} D_0^4\,(1+\log B_0)\prod_i A_i .                    \tag{6}
$$
Indeed in that theorem $C(r)<10^{10}$, $C_0<50D_0$ and
$W_0<10D_0(1+\log B_0)$ for $D_0\ge2$.

Take principal logarithms. In the independent case use
$\log\eta,\log(-1),\log\beta$, with parameters
$10D_0,4,4D_0 b$. Choose the even coefficient of $\log(-1)$
so that the form with other coefficients $n,-1$ is
$\log(\omega/\beta)$. Its modulus is at most $4|\omega-\beta|$,
and the middle coefficient has modulus at most $n+2$. Thus
$B_0\le10L/b$.

If the three logarithms are dependent, there are integers $q>0,p$
with $\beta^q=\eta^p$ and $q\le6D_0^3$. Indeed a dependence
first gives $\beta^{q'}=\zeta\eta^{p'}$ with coprime exponents
and $\zeta$ a root of unity. At a place over 5 the order of
$\eta$ has absolute value at most $3D_0$ in integer normalization,
so $q'\le3D_0$. The order of $\zeta$ is at most $2D_0^2$ by
$\varphi(u)^2\ge u/2$. Raising to that order gives the claim.
The integer $N=nq-p$ is nonzero by the heights and
$|N|\le2qL$. Now $q\log(\omega/\beta)$ is a linear form in the
two independent logarithms $\log\eta,\log(-1)$ with integer
coefficients $N$ and an even integer of modulus at most $|N|+q$.
Put $\log\eta$ last and take the same two parameters as before.
This gives $B_0\le20D_0^3 L$.

In either case (6) gives
$$
       -\log|\omega-\beta|\le
         10^{20}D_0^7 b\big(1+\log(L/b)\big).
$$
For the second case use $\log b\le b$, $\log D_0\le b$ and add
$\log(4q)$ for the comparison with the distance. Combining with
(5) gives $x=L/b\le10^{27}m^8(1+\log x)$. Since
$x/(1+\log x)$ is increasing for $x>1$ and
$1+\log(10^{31}m^9)<100m$, this proves (2).

## Inhomogeneous relations

Let $P$ now be any integral polynomial in three variables of total
degree $m\ge1$ and coefficient sum $H$. With $C=c(z/z_0)^2$, assume
it has nonzero class modulo $DF-M^2-C^2$. Then
$$
 P(D,M,F)=0\quad\Longrightarrow\quad
 L<10^{31}m^9(55m+\log H).                                    \tag{7}
$$
To see this, replace every $M^2$ by $DF-C^2$ and multiply through by
$25^{\lfloor m/2\rfloor}$. This gives a nonzero integral polynomial
$P_*$ of coefficient sum at most
$$
       (25+25C^2)^{\lfloor m/2\rfloor} H\le e^{17m}H
$$
since $z/z_0\le100$. Its leading part $P_h$ has degree $h\le m$
and is not divisible by $DF-M^2$, since it has degree at most one
in $M$. A constant cannot vanish. All lower terms together give
$$
   |P_h((D,M,F)/l_0)|\le e^{17m}H/l_0\le e^{17m}H/z
$$
by the bounds on the normalized entries and $l_0>z$. Use $P_h$ in
the polynomial $Q(t)$ above. Telescoping costs at most
$h e^{17m}H/z$ before the factor $(124st)^h$. Thus (4) and the
coefficient bound on $Q$ both hold with $b=55m+\log H$, and the
proof from (5) onward gives (7).

For example, let two polynomials in $D,M,F,Z$ of total degree at
most $m$ and coefficient sum at most $H$ vanish at $(D,M,F,z)$.
If both have positive degree in $Z$ and their resultant in $Z$
is nonzero modulo the determinant equation, apply (7) to this
resultant with degree bound $2m^2$ and coefficient sum bound
$(2m)!H^{2m}$. These follow from the Sylvester determinant. The
resultant vanishes even if the leading coefficients vanish at the
point. In particular two independent affine linear equations with
at least one nonzero coefficient on $Z$ give a nonzero equation
by direct elimination, since the determinant relation is quadratic.

The [exact checks](../checks/ray24/rotated_gram.py) verify the rotation,
the conic parametrization, the determinant and the numerical bounds.
