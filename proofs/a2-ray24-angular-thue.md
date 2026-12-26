# A quartic for the angular congruence and a power bound when it splits

Use the [Gaussian coordinates](a2-ray24-fourth-root.md#gaussian-image)
of a solution,
$$
 g=a+ib,\quad g^2=U+iW,\quad k=a^2+b^2,\quad \sigma=M+iN,
 \quad \sigma g^2=C-hk+iX,\quad |\sigma|^2=816z^2-31 ,
$$
where $C=744z^2/5$, $h=25z/2$, $z=10^E$ and $E\ge3$.
Let $\zeta=p+iq$ be **any** nonzero Gaussian integer with
$$
           \operatorname{Im}(\zeta g^2)\equiv0\pmod{6h}.
$$
This includes the entire image of the fourth-precision root lattice.
Write $P=p^2+q^2$, $T=\sqrt P$.

**Theorem.** Such a vector gives a binary quartic equation with the
exponent removed. If its left side is reducible over $\mathbb Q$,
or one of the two elementary degeneracies below occurs, then
$$
                 \boxed{z<2\cdot10^{10}T^4.}                  \tag{1}
$$
The estimate is unconditional and allows arbitrary coefficients.
It concerns quartics obtained from an angular vector, a different
family from the [quartic sections](a2-ray24.md#quartic-sieve) of the
marked-line argument. It does not assert that a short angular vector
with reducible quartic exists.
A [direction count and an irreducible test](a2-ray24-angle-directions.md)
bound the number of split directions and select an irreducible
quartic from any basis of the fourth-precision image.

## The equation

Take
$$
 \begin{aligned}
 R+i I&=\zeta g^2,& u&=I/(6h),& h\mu+i n&=\sigma\bar\zeta,\\
 A&=3264P-625\mu^2,& c&=125u,& f&=496,\\
 J&=P k+\mu R,& t&=z/2,& D&=2639c^2+f^2P .
 \end{aligned}
$$
Here $R,I,J$ are binary quadratics in $a,b$.
Since $k^2h\mu=(C-hk)R+X I$, $h\mid C$ and $(h,k)=1$,
we have $\mu\in\mathbb Z$. Also
$$
       |c|<10 T,\quad |\mu|<2.3 T,\qquad n^2=A t^2-31P.      \tag{2}
$$
The first bound uses $|I|\le k T$ and $k<5.49z$, the second uses
$|\sigma|<\sqrt{816}z$. In particular $A>0$. If $\mu^2=P$, the last
equation would give $(n/\mu)^2=2639 t^2-31$, impossible modulo 13.

Two cases already imply (1).

* If $u=0$ then $\zeta$ is an integral multiple of $\bar g^2$
  since $(U,W)=1$. Thus $T\ge k>5z$.
* If $A$ is a square, (2) gives $z\le62P$.

Assume henceforth $u\ne0$ and $A$ nonsquare. The real part of
$(h\mu+i n)(R+i I)=P(C-hk+iX)$ gives
$$
      J=PC/h+6u n,\qquad
      25c J-f P I=18750u^2 n .
$$
Substitute $t=I/(150u)$ in (2). The result, after division by $P$, is
$$
 \begin{aligned}
 F(a,b)&=\frac{(25c J-f P I)^2-c^2 A I^2}{P}\\
       &=(25c)^2\big((P+\mu^2)k^2+2\mu k R\big)
           -50cf J I+(f^2 P-3264c^2)I^2,\\
 F(a,b)&=-1116\cdot3125^2 u^4 .                             \tag{3}
 \end{aligned}
$$
In particular $F$ has integer coefficients. The cancellation uses
$R^2+I^2=P k^2$.

Conversely, for fixed $p,q,u,\mu$ recover $z=I/(75u)$,
$n=(25cJ-fPI)/(18750u^2)$ and
$\sigma=\zeta(h\mu+i n)/P$. Equation (3) gives (2) and
$\operatorname{Re}(\sigma g^2)=C-hk$. To test an integer pair one
must still require a decimal power $z$ with $E\ge3$, integral Gaussian
data, and the [original arithmetic and real tests](a2-ray24.md#1-integer-recovery-first-pair-tests-and-the-finite-certificate)
with $X=\operatorname{Im}(\sigma g^2)$.
The inverse is an algebraic identity and does not certify those tests.

## Which quartics split?

The exact condition is
$$
  F\text{ reducible over }\mathbb Q
   \quad\Longleftrightarrow\quad
  D+2fc\sqrt A\text{ is a square in }\mathbb Q(\sqrt A).       \tag{4}
$$
In fact the two quadratic factors over this field are proportional
to $J-\lambda_\pm I$ where
$$
         \lambda_\pm=\frac{fP\pm c\sqrt A}{25c}.
$$
They have no common projective root. Simultaneous vanishing of $I,J$
gives $R^2=P k^2$ and $P k=-\mu R$. As $P\ne\mu^2$, this forces
$k=R=I=0$ and hence $a=b=0$ even over the algebraic closure.
The negative determinant of the symmetric matrix of $J-\lambda_\pm I$
is
$$
     P(\mu^2+\lambda_\pm^2-P)
        = \left(\frac P{25c}\right)^2(D\pm2fc\sqrt A).
$$
It is nonzero. Every projective root determines $\lambda_\pm$ by
$J/I$, so its residue field contains $\mathbb Q(\sqrt A)$.
The degree of a root is therefore two or four, according as the
quadratic splits or stays irreducible over that field. This proves (4).

For each **fixed** $\zeta$, (2) bounds both remaining parameters.
In the irreducible case (3) is a quartic Thue equation. One may use
[PARI's certified Thue computation](https://pari.math.u-bordeaux.fr/dochtml/html/Polynomials_and_power_series.html)
by setting `P0 = F(x,1)` and using the certification flag in
`thueinit(P0,1)`.
This gives a finite procedure for each vector. No bound on the full
set of vectors follows from this procedure.

## A uniform estimate for all split quartics

The identity
$$
    J^2+I^2(\mu^2-P)=P(R+\mu k)^2
$$
gives a second simultaneous square after substitution of $J$ and (2),
$$
       Z^2=D t^2+2fc t n-31c^2,\qquad Z=125(R+\mu k)/6.       \tag{5}
$$
Thus $Z$ is an integer since it is rational with integral square.
If (4) holds, write
$$
    D+2fc\sqrt A=(r+s\sqrt A)^2,\qquad
    r,s\in\mathbb Q,\qquad r s=fc,\qquad r^2+A s^2=D.
$$
The two rational numbers are nonzero. Writing $A=a_0^2 d_0$ with
$d_0$ squarefree, we have $2r,2a_0s\in\mathbb Z$ by integrality of
the square root. Its norm $r^2-A s^2$ is a nonzero integer.
The second square in (5) now gives the exact factorization
$$
          (Z-rt-sn)(Z+rt+sn)=31(s^2P-c^2).                   \tag{6}
$$
The right side cannot vanish. Otherwise $r^2=f^2 P$, whence
$A s^2=2639 c^2$ and $A=2639P$, contrary to $\mu^2\ne P$.

Both factors have absolute value at least $1/(2a_0)$. Since
$D<715^2 T^2$ and $A\le3264T^2$, each factor, and therefore
$|rt+sn|$, is bounded above by
$$
 62\sqrt A(s^2P+c^2)<52\cdot10^6 T^4/\sqrt A.               \tag{7}
$$
Also $|rt-sn|\le2\cdot715 T t$. Multiplication and (2) give
$$
 |r^2-A s^2| t^2
 \le 2\cdot715 Tt \cdot52\cdot10^6 T^4/\sqrt A
          +31\cdot715^2 T^4/A .                              \tag{8}
$$
If $\sqrt A\ge10T$, use $|r^2-A s^2|\ge1$ to get $t<10^{10}T^4$.
If $\sqrt A<10T$, use
$$
       |r^2-A s^2|\ge D-2 f |c|\sqrt A>10^5 T^2
$$
to get the stronger $t<10^6 T^3$. This proves (1).

The [checker](../checks/ray24/angular_thue.py) verifies the polynomial
identities, the comparison constants, direct factorizations of both
types, and inversion on two vectors at the large integral conic point
outside the real window at $E=3$. In the nonsplit case (6) need not
factor over the rationals. The [logarithmic estimate](a2-ray24-angular-effective.md)
still applies there.
