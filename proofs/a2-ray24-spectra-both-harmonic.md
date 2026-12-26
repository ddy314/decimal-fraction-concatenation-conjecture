# Two harmonic coordinates and a sharp height estimate

The [two marked lines](a2-ray24.md#joint-count) have simultaneous
contacts at the primes of $k$ and $J_0$. Taking half the sum and
half the difference of their divisors gives a useful change of
coordinates. It involves a fixed field only. Each new coordinate
has four rational targets and logarithmic height $\log z+O(1)$.
The estimates in this note are unconditional. The
[tensor comparison](a2-ray24-spectra-both.md) uses both coordinates
at the same places.

## A square root without any new ramification

Write $L=\log z$, $s^2=-31$, $c=744/5$, $a=2639/4$, $b=3720$ and
$$
 H=a k^2+b k z-c^2 z^2=J_0/4=-c^2(z-r_+ k)(z-r_- k).
$$
Here $r_\pm=(b\pm\sqrt{b^2+4ac^2})/(2c^2)$ are in
$\mathbb Q(\sqrt{51})$. We have $X^2+31k^2=z^2 H$.
Set
$$
 B=\frac{X+sk}{ic z(z-r_+k)},\qquad
 C=\frac{X+sk}{ic z(z-r_-k)},\qquad
 \lambda=\frac{ic(r_+-r_-)}{2s}.
$$
Direct cancellation gives
$$
 BC=\frac{X+sk}{X-sk},\qquad
 B/C=\frac{z-r_-k}{z-r_+k},\qquad
 B-C=\lambda z(BC-1),\qquad \lambda^2=816/31.                 \tag{1}
$$
In particular the products and quotients of the first two ratios
are already squares in $K=\mathbb Q(i,s,\sqrt{51})$. Equivalently,
their two square root extensions over $K$ coincide. The first ratio
is inverted by changing the sign of $s$, and the second by changing
the sign of $\sqrt{51}$.

Use the sup norm height $h$, normalized local degrees $n_v$ and
$\nu_v(p)=\log p$. For projective points $P,Q$, let $c_v(P,Q)$
be the valuation of the determinant of locally primitive representatives,
with infinite value for equality. For $T=B,C$ choose a nearest
$\alpha_{T,v}$ in $\mathcal A=\{0,\infty,1,-1\}$ and write
$w_{T,v}=c_v(T,\alpha_{T,v})$. These weights have finite support.
Then
$$
 h(T)=L+O(1),\qquad
 \sum_{v:\,\alpha_{T,v}=\alpha} n_v w_{T,v}=L+O(1)
                 \quad(\alpha\in\mathcal A).                 \tag{2}
$$

Indeed the absolute values of $B,C$ at infinity are bounded above
and below, and their imaginary parts are bounded away from zero.
Use $5z<k<6z$, $119z^2<|X|<139z^2$, $r_+>1/4$ and $r_-<0$.
For $A=BC$, $D=B/C$, the factorization (1) gives
$$
       |\nu_v(B)|+|\nu_v(C)|=\max(|\nu_v(A)|,|\nu_v(D)|).
$$
At primes of $z$, $|\nu_v(A)|=2\nu_v(z)+O(1)$ since $k,J_0$
are units there and $X+sk,X-sk$ differ by $2sk$.
The orders of $D$ there are bounded. Away from 10,
$|\nu_v(A)|=\nu_v(J_0)+O_v(1)$ and
$|\nu_v(D)|=\nu_v(J_0)+O_v(1)$, with errors only at fixed primes.
For the first formula use $\gcd(X,k)=1$ and the determinant of
the two linear factors in $X,k$. For the second use
$\gcd(z,k)=1$ and the two independent linear factors in $z,k$.
Thus $2h(B)+2h(C)=4L+O(1)$. Conjugation interchanges $B,C$.
Each target then has total contact $L+O(1)$ by the product formula.
Discarding all but the nearest target costs $O(1)$, since only 2
allows two of the four targets to have positive contact.

Here are more precise local facts. Omit fixed primes at which the
field ramifies or the displayed nonzero constants and root differences
are not units, and write $S=816z^2-31$.

* At $p\mid J_0$, exactly one of $B,C$ has nonzero order, of
  absolute value $v_p(J_0)$ in units of $\log p$. Each coordinate
  is selected on half the local mass by interchanging the roots.
  The other coordinate can still approach $1$ or $-1$.
* At $p\mid k$, $B,C$ are units with the same residue
  $\epsilon=1$ or $-1$ by (1). Their two contact orders are
  $v_p(k)$ and $v_p(k)+v_p(S)$, in some order. Indeed
  $BC-1=2sk/(X-sk)$ and
  $$
    (B-1)(C+1)=(1+\lambda z)(BC-1),\qquad
    (B+1)(C-1)=(1-\lambda z)(BC-1).                            \tag{3}
  $$
  At most one of $1+\lambda z,1-\lambda z$ vanishes modulo $p$.
  Again the two assignments have equal mass whenever the orders differ.
* At every other good prime the only possible positive weights are
  over $S$. At a prime of $J_0$ the unit coordinate has contact
  order $v_p(S)$ with its nearest sign if $p\mid S$, and zero
  otherwise. In (3) the nonunit coordinate contributes exactly the
  order of $BC-1$ to either left side, even when it is a pole.

Thus no coprimality between $S$ and $kJ_0$ is required.

## The harmonic height bound

The next calculation applies to any varying $T$ satisfying (2).
For a frequency $u>0$ put
$$
 \mathcal L_u(Y)=\sum_v n_v\big(\min(c_v(Y,\alpha_{T,v}),uw_{T,v})
                         -uw_{T,v}/2\big)-h(Y).
$$
The point $Y$ can be any algebraic point, over any extension, with
the flags pulled back. On any fixed compact frequency interval the
following estimates hold uniformly.
$$
 A(u)=\max_{m\ge1\ {\rm odd}}(1-2|u-m|)_+,\qquad
                       \mathcal L_u(Y)\le A(u)L+o(L).          \tag{4}
$$
In an open band $|u-m|<1/2$ there is a distinguished point $P_m(T)$
with $\mathcal L_u(P_m(T))=A(u)L+O(1)$. Every other point has
$\mathcal L_u(Y)\le-A(u)L+O(1)$. In the gaps the estimate is
$\mathcal L_u(Y)\le o(L)$. The distinction between a uniform upper
bound in the gaps and the explicit maps on the bands will matter for
the tensor calculation.

A fixed Möbius transformation $R(t)=(t+i)/(t-i)$ sends
$\mathcal A$ to $\mu_4$. It changes heights by $O(1)$ and contacts
by bounded amounts at finitely many fixed places, so we work in
the latter coordinates with $x=R(T)$. Use $P_m$ in the original
coordinates by conjugating the map constructed below back by $R$.

For $m=2s_0+1$ take rational polynomials $P,Q$ of degrees at most
$s_0$ satisfying
$$
          Z^{1/4}P(Z)-Q(Z)=O((Z-1)^m).
$$
There are $m$ homogeneous conditions on $m+1$ coefficients. The
nonzero polynomial $PQ/4+Z(P'Q-PQ')$ has degree at most $m-1$
and vanishes to order at least $m-1$ at one. It cannot be identically
zero since the logarithmic derivative of a rational function has
integral residue at zero. If $Q(1)=0$, this order would be at least
$m$ by differentiating the approximation. It follows that the two
degrees are exact, the polynomials are coprime, neither vanishes at
zero or one, and the contact order is exact. Hence
$$
                   x\longmapsto xP(x^4)/Q(x^4)
$$
has degree $2m-1$ and contact order $m$ with the constant $\zeta$
at each $\zeta\in\mu_4$. Its value at $x$ has height
$(2m-1)L+O(1)$ by the resultant identity. At each positive weight
its contact is $m w_{T,v}+O_v(1)$, where the errors have bounded
sum, by the local Taylor expansion. At a bad coefficient prime
with bounded $w_{T,v}$ this last statement is needed only after
clipping at $uw_{T,v}$, and holds in that form. Thus its score is
$(1-2|u-m|)L+O(1)$. The sum of scores of any two distinct points
is at most $\log2$, by the product formula on their determinant.
This proves the assertions on open bands and at their endpoints.

## The gaps by interpolation

Fix a gap frequency $u$, so $|u-m|\ge1/2$ for all odd positive $m$.
For a polynomial $F(X;Y_0,Y_1)$ of $X$-degree $d$, homogeneous of
degree $b$ in the last pair, let $v_\zeta(F)$ be the least $i+u j$
in its expansion in $X-\zeta,Y_0/Y_1-\zeta$ after setting $Y_1=1$.
We claim, for every nonzero $F$ over $\overline{\mathbb Q}$,
$$
                    \sum_{\zeta\in\mu_4}v_\zeta(F)\le d+2ub. \tag{5}
$$
These orders and degrees add on products. Vertical factors satisfy
the claim immediately. For an irreducible factor of $b\ge2$, use
its nonzero binary discriminant. After translating $Y_0$ by
$\zeta Y_1$, a coefficient of index $j$ has $X$-order at least
$v_\zeta(F)-uj$. Each monomial of the discriminant has total
degree $2b-2$ in the coefficients and index sum $b(b-1)$ by
diagonal scaling. Thus the sum of its orders at the four roots is
at least $(2b-2)\sum v_\zeta(F)-4ub(b-1)$ and is at most
$(2b-2)d$, proving (5).

For a primitive linear factor let $f(X)$ denote its projective root,
a map of degree $d$. Then $v_\zeta(F)$ is its contact order with
the constant $\zeta$, clipped at $u$. Unless $f(iX)=i f(X)$,
the determinant comparing these two maps is nonzero of degree
at most $2d$ and order at least
$v_\zeta(F)+v_{i\zeta}(F)-u$ at $\zeta$. This proves (5).
The two constant equivariant maps have no contacts. For another
equivariant map all four contact orders are equal, say $m$.
If $m>0$, write
$$
 f(X)=X^h P(X^4)/Q(X^4),\quad h\equiv1\bmod4,\quad
 g=h+4(p-q),
$$
where $P,Q$ are coprime, nonzero at zero and have degrees $p,q$.
Counting zeros and poles gives $2d=4(p+q)+|h|+|g|$.
The numerator of the logarithmic derivative $Xf'/f$ in $X^4$
gives $p+q\ge m-1$. If $d\ge2m$ the claim follows. Otherwise
$|h|+|g|<4$ forces $h=g=1$, $p=q$ and $m=2p+1$. Now
$4\min(m,u)-2u=2m-2|m-u|\le2m-1=d$. This proves (5) in all cases.

For a large integer $b$ put $d=\lceil2ub\rceil+\lceil\sqrt b\rceil$.
Require $v_\zeta(F)\ge ub$ for every root. This imposes at most
$4\sum_{j=0}^b\lceil(b-j)u\rceil\le2ub(b+1)+4b$ linear conditions.
Thus the solution space in degrees at most $d,b$ (homogeneous
in the second pair) has dimension at least
$$
               (d+1-2ub)(b+1)-4b.
$$
Its rank over $\overline{\mathbb Q}(X)$ is at least $b+1-O(\sqrt b)$.
Indeed (5) excludes any nonzero solution below $X$-degree
$\lceil2ub\rceil$. Evaluation at a fixed $X_0\notin\mu_4$ has
image dimension at most the rational function rank by minors.
Its kernel consists of $X-X_0$ times solutions of one lower
$X$-degree. Iteration proves the rank bound.

Divide the basis polynomials by the common nonvertical part of
their gcd. Its $Y$-degree $q$ is $O(\sqrt b)$ by the rank bound.
At each root its weighted order is at most $uq$ since it does
not vanish identically as a binary form there. The resulting
polynomials have orders at least $u(b-q)$ and have no common
projective zero in the second pair over the generic first coordinate.
The same holds outside a finite set of first coordinates, by Bézout
on the two affine charts. For fixed $b,u$, large $L$ avoids that set
since $h(x)=L+O(1)$.

Evaluate a nonvanishing polynomial at $x$ and the transformed $Y$.
With $w=w_{T,v}$ and clipped contact $c$ of that point, a term
of index $i,j$ contributes valuation at least
$$
            i w+j c\ge (b-q)c ,
$$
up to the fixed coefficient and change-of-coordinate allowances.
Here one uses primitive homogeneous coordinates when $c=0$ or
$w=0$. At finitely many bad coordinate primes it suffices to use
the estimate when both contacts exceed the fixed distortion,
since otherwise the right side is bounded. The product formula
therefore gives
$$
 (b-q)\sum_v n_v c\le d\,h(x)+(b-q)h(Y)+O_{b,u}(1).
$$
First let $L$ grow and then let $b$ grow. Since $d/(b-q)\to2u$,
this proves (4) in the gaps. Uniformity follows by taking finite
meshes of the compact gap intervals, since the scores divided by
$L$ have bounded Lipschitz constants by (2). No global spectral
inequality is used.

Finally
$$
              \int_0^\infty A(u)\,\frac{du}{u^2}=\log2 .       \tag{6}
$$
Each odd band contributes $-2\log(1-1/(4m^2))$ by integration.
The cosine product gives (6). In the tensor comparison this sum
accounts for the entire leading flag cost.
