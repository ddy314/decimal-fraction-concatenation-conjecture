# Three fixed forms cannot give a positive gap

Write $s^2=-31$, $A=2639/4$, $b=3720$, $c=744/5$ and
$$
 d=Az^2-31,\quad S=816z^2-31,\quad F=d k^2+bz^3k-c^2z^4,\quad
 R=\mathbb Q[z,k,X]/(X^2-F).
$$
Use weight $w$ with weights $1,1,2$ in this order after reduction
to degree at most one in $X$. At the two branches $X=\pm sk+O(z^2)$
take $z$-orders $v_\pm$ with $k$ free. All filtrations on a fixed
rational vector space are extended to $\overline{\mathbb Q}$ before
taking ranks. Write $W(U)$ for the least sum of weights of a constant
basis, and $V_\pm(U)$ for the greatest sum of orders of a constant
basis. The three bases may be different. The two latter sums agree
by conjugation, and we write their common value as $V(U)$.

**Theorem.** For any rational subspace $U\subset R$ of dimension at
most three,
$$
                         V(U)\le W(U).                        \tag{1}
$$
There is no degree cutoff. The
[six forms](a2-ray24.md#six-frame) give $V-W=1$.
The obstruction concerns the formal orders available with *constant*
linear changes. At rank three, allowing the changes to depend on $z$
can give the extra unit even on $1,k,X$, as the proof illustrates.

For an increasing weight filtration, a minimum-sum basis is adapted
to the filtration. The weight of a combination with constant
coefficients is exactly the maximum weight used. For decreasing order
filtrations use the minimum order instead. We use both facts below.
Any two flags admit a simultaneous adapted basis, by taking lifts
of bases of the successive quotients of their intersections.

## Ranks at most two over the base

Consider
$$
                 D=2X\partial_k+F_k\partial_X.
$$
It raises weight by at most one and never decreases either order,
since on a branch it differentiates with respect to $k$ with
multiplier $2X$. The constants of $D$ in the rational function
field of the surface are $\mathbb Q(z)$, by geometric integrality of
the generic conic. The same holds after extending the constant field.
For any nonzero rational $f\in R$, write $v(f)=v_+(f)=v_-(f)$.
Then $z^{v(f)}\mid f$ in $R$, since having that order at both
signs implies divisibility of both normal-form coefficients.
In particular $v(f)\le w(f)$, with equality only for a constant
times a power of $z$. Both filtrations add on products, by the
integrality of the leading equation for the weight.

Suppose $U$ has rank one over $\mathbb Q(z)$. Its elements are
polynomial multiples in $z$ of a common rational element of $R$,
by taking the primitive part in the monomial basis over $\mathbb Q[z]$.
For the univariate polynomial factors the sum of orders is bounded
by the sum of degrees, by using a simultaneous basis. This proves (1).

For two independent functions over $\mathbb Q(z)$,
$J(f,g)=fDg-gDf$ is nonzero. At each of the two points
$$
       S=0,\qquad X=0,\qquad k=-bz^3/(2d)                    \tag{2}
$$
the derivation vanishes, so the rational Wronskian of a rational
basis cannot be a monomial in $z$. Since it changes by just a
nonzero scalar under constant basis changes,
$V(U)\le v(J)\le w(J)-1\le W(U)$.

Now let $U$ have rational dimension three but rank two over
$\mathbb Q(z)$, with rational basis $f_1,f_2,f_3$. Choose a primitive
polynomial vector $c(z)$ with $\sum_i c_i f_i=0$. Then
$$
        (J(f_2,f_3),J(f_3,f_1),J(f_1,f_2))=J_0\,c(z)
$$
for some nonzero $J_0\in R$, by Bézout in $\mathbb Q[z]$.
At (2) the vector $c$ is nonzero and all the minors vanish. Hence
$v(J_0)\le w(J_0)-1$. Under basis changes take $c$ to be the new
coordinates of the same vector polynomial $\sum_j z^j u_j$ in
$U[z]$ (here the powers index coefficients, before evaluation).
Then $J_0$ changes by a nonzero scalar. The $u_j$ are rational.

In an archimedean adapted basis the minor omitting $f_i$ has weight
at most $W(U)-w(f_i)+1$. At the plus branch use its own adapted
basis to bound the same kind of minor below by $V(U)-v_+(f_i)$.
Taking the maximum and minimum over nonzero coefficients gives
$$
 \begin{aligned}
 w(J_0)+\max_{u_j\ne0}(j+w(u_j))&\le W(U)+1,\\
 v(J_0)+\min_{u_j\ne0}(j+v_+(u_j))&\ge V(U).
 \end{aligned}
$$
Indeed the first extremum is the maximum of $\deg c_i+w(f_i)$,
and the second the minimum of $\operatorname{ord}_z c_i+v_+(f_i)$.
This proves (1) also in this case.

## The only possible Wronskian at rank three

Let $f_1,f_2,f_3$ be independent over $\mathbb Q(z)$ and set
$$
              J=\det(D^{j-1} f_i)_{i,j=1}^3.
$$
This is nonzero. For instance divide by one function and expand
along the resulting constant row. If the two derivatives in the
remaining minor are proportional over the constants of $D$, the
original functions were dependent. For a rational basis
$$
             v(J)\ge V(U),\qquad w(J)\le W(U)+3 .
$$
Suppose $V(U)>W(U)$. Then $J/z^{V(U)}\in R$ has weight at most two.

At either root $z_0$ of $S$, write $k_0=-bz_0^3/(2d(z_0))$.
On either component of that conic use $t=k-k_0$. Then
$X=\pm\sqrt{d(z_0)}\,t$ and $D$ is a nonzero multiple of
$t\,d/dt$. The restriction of $J$ vanishes to order at least
three in $t$. Its monomial expansion requires three distinct
nonnegative exponents by the Vandermonde determinant. But the
restriction of $J/z^{V(U)}$ has degree at most two.
It vanishes identically on both lines at both roots. Thus both
normal-form coefficients are divisible by $S$, and necessarily
$$
        V(U)=W(U)+1,\qquad J=\lambda z^{V(U)} S,\quad
                       \lambda\in\mathbb Q^\times .           \tag{3}
$$

## Rigidity on the generic conic

Over $\mathbb Q(z,\sqrt d)$ put
$$
        u=X+\sqrt d\left(k+\frac{bz^3}{2d}\right),\qquad
        v=X-\sqrt d\left(k+\frac{bz^3}{2d}\right).
$$
Then $uv=-c^2 z^4 S/d$, $D u=2\sqrt d\,u$, $D v=-2\sqrt d\,v$.
The functions are Laurent polynomials in $u$. By (3) their
Wronskian is a nonzero constant in this variable. For the matrix
of the three rows of Laurent coefficients, the least exponent
of its Wronskian is the sum of the exponents at the first three
independent columns taken in increasing order. These columns
uniquely minimize the sum among bases, by the greedy rank test,
and the coefficient is a nonzero minor times a Vandermonde and
a nonzero scalar. The greatest exponent works the same way in
reverse. Both exponents are zero. Thus there is only one column
basis, and every other column is zero since a nonzero column could
be included in a basis. Conjugation of $\sqrt d$ exchanges $u,v$.
The exponents are therefore $-m,0,m$ for some $m\ge1$.

In fact $m=1$. Near a root $z_0$ of $S$ choose a regular square
root of $d$ in the formal series ring. In the expression of each
$f_i$ in $1,u^m,v^m$ the coefficients are regular at $z_0$.
Otherwise clearing the maximum pole order and reducing would give
a nontrivial relation on the union of the two lines, where these
functions are independent. The Wronskian of $1,u^m,v^m$ is a
nonzero unit times $(uv)^m$ there. Its order is $m$, and the
coefficient determinant cannot lower that order. Now (3) gives
$m=1$. In particular every $f_i$ is of the form
$$
                   p(z)+q(z) k+r(z)X                         \tag{4}
$$
with polynomial coefficients by uniqueness of the normal form.

## Why the one-unit gap cannot occur

Let $M$ be the matrix of the coefficients in (4). The Wronskian
of $1,k,X$ has the form $\lambda_0 z^4 S$ with $\lambda_0\ne0$
by the same calculation. Thus
$$
                       \det M=\lambda_1 z^{V(U)-4}.           \tag{5}
$$
Use a simultaneous basis for $v_+,v_-$, and write $u_i,v_i$ for
the orders of row $i$ there. Put $m_i=\min(u_i,v_i)$, the order
of the largest power of $z$ dividing the row in (4). On the plus
branch change the function basis to $1,k,e_+$ where
$$
 e_\pm=X\mp\left(s k+\frac{A}{2s}z^2 k+\frac{b}{2s}z^3\right).
$$
The order of $e_+$ is four and the leading coefficient involves
$1/k$ with nonzero coefficient $-c^2/(2s)$. Thus the leading
coefficients of $1,k,e_+/z^4$ are independent over the constants.
The same holds at the minus branch for $e_-$.

On a branch the three chosen rows therefore have leading
coefficients independent over the constants, **even between
different orders**. Indeed expressing them in $1,k,e_\pm/z^4$
increases the determinant order in (5) by four. Dividing each by
its branch power then leaves determinant order zero by the
definition of $V(U)$. Whenever $u_i>v_i$, the coefficient of $X$
after removing $z^{m_i}$ must be a unit and the leading value on
the minus side is a nonzero multiple of $k$. So there is at most
one such row, and $u_i-v_i\le4$. Similarly there is at most one row
of opposite strict inequality, of difference at most four. By (5)
$$
      \sum_i m_i\le V(U)-4,\qquad
      \sum_i(u_i-m_i)=\sum_i(v_i-m_i)=V(U)-\sum_i m_i.
$$
Consequently both strict inequalities occur, both differences are
four, and $\sum_i m_i=V(U)-4$. The rows after removal of $z^{m_i}$
have independent constant coefficient triples by (5). Thus the
$m_i$ are the adapted orders for the ordinary filtration by
divisibility by powers of $z$ on (4).

Take a new simultaneous basis for this ordinary order and the weight.
The sums of the two lists are $V(U)-4$ and $W(U)=V(U)-1$.
The initial coefficient triples remain independent by (5), so
the sum of the differences is at least $0+1+2$ by a nonzero
determinant term. Equality forces, after constant rescaling,
a basis of the form
$$
        z^p,\quad z^q(k+a_0+a_1z),\quad
        z^r(X+(b_0+b_1z)k+c_0+c_1z+c_2z^2).
$$
The two earlier rows of order difference four must each have
$X$ coefficient a nonzero multiple of $z^r$, hence ordinary
order $r$. Scale them to have that same coefficient $z^r$.
Their difference has $k$ coefficient a constant multiple of $z^q$
in the new basis. Yet their opposite contacts through order three
force that coefficient modulo $z^{r+4}$ to be, up to sign,
$$
                         2s z^r+(A/s)z^{r+2}.
$$
This is impossible. It proves (1).

The [symbolic checks](../checks/ray24/three_forms.py) verify the
singular fibres and Wronskians and the last comparison of powers.
