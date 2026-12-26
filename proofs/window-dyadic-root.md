# A dyadic simple root that survives division of the parameter

<a id="result"></a>

## 1. A test at an odd degree

Use the dyadic valuation $v(2)=1$. Let $X=10^c S^n$ with
$c\in\mathbb Z$ and $n$ positive and **odd**. Give $S$ weight
$-c/n$ and write $v$ also for the resulting Gauss valuation.
Let $V$ be a nonzero rational monomial in $S$ and $Q,J,E$
Laurent polynomials over $\mathbb Q_2$. Assume
$$
 \boxed{\begin{gathered}
     0<v(V)<1/2,\qquad v(E)>1-2v(V)+1/2,\\
     v(Q-1)>0,\qquad v(J-1)>0,\\
     \text{all terms of odd exponent in }Q,J
                           \text{ have weight }>1/2 .
 \end{gathered}} \tag{1}
$$
Then for **every** positive integer $d$, the function
$$
             F(S)=X^2-Q^2-2J/V^2+E,\qquad S=s^d \tag{2}
$$
is not a sum of two squares in $\mathbb Q_2(s)$.
The proof uses both the closeness of 2 to a square at a
root of (2) and the failure of a different square condition
at that root.

<a id="degree"></a>

## 2. One orbit of simple roots

Let $N=n/\gcd(n,c)$ and $C=cN/n$, so $v(S)=-C/N$
in lowest terms. Consider the roots $S=\alpha$ of (2)
with this valuation and
$$
                   10^C\alpha^N\equiv1\pmod{\mathfrak m}
$$
over an algebraic closure, where $\mathfrak m$ denotes
positive valuation. There are exactly $2N$ of them counted
with multiplicities. Indeed scale $S=\sigma t$ with
$10^C\sigma^N=1$. After clearing negative exponents the
reduction is $t^a(t^n-1)^2$ for some $a\ge0$.
All $N$ roots of $t^N=1$ are distinct in characteristic
two and have multiplicity two in this reduction. This
counts lifts by factoring the original polynomial into
linear factors over the algebraic closure, each scaled
to have minimum coefficient valuation zero. The product
of these normalized factors has Gauss valuation zero, so
the remaining scalar is a unit. Only roots of valuation
zero in the $t$-coordinate contribute nonzero finite roots
of the reduction.

Fix one such $\alpha$ and put $L=\mathbb Q_2(\alpha)$.
In the following formulas the monomials and polynomials
are evaluated at $\alpha$. Put $Z=X-Q$. Then
$$
           Z^2+2QZ=2J/V^2-E,\qquad
           v(Z)=1/2-v(V)\in(0,1/2). \tag{3}
$$
Indeed the right side has valuation strictly between zero
and one, and $X,Q$ are units. In particular $v(Z)$ is
an odd multiple of $1/(2N)$ since $v(V)\in\frac1N\mathbb Z$
and $N$ is odd. The ramification index of $L$ is divisible
by $2N$ using both $v(\alpha)$ and $v(Z)$. Yet the cluster
is Galois stable, so $[L:\mathbb Q_2]\le2N$. This proves
that the roots form one simple orbit with value group
$\frac1{2N}\mathbb Z$.

<a id="square"></a>

## 3. Approximating 2 by a square

We claim that some $\tau\in L$ satisfies
$$
                      v(2/\tau^2-1)>1/2 . \tag{4}
$$
Indeed by (3)
$$
      (VZ)^2/2=J-QZV^2-EV^2/2,\qquad
                     v((VZ)^2/2-J)>1/2 .
$$
Here $v(QZV^2)=1/2+v(V)$. This already gives positive
precision for (4) with $\tau=VZ$.

Suppose we have precision $a=v(2/\tau^2-1)>0$ with
$a\le1/2$. Choose $\epsilon>0$ at most $1/4$ and at most
the weight of every positive-weight term in $J$.
Each nonconstant term of weight at most $1/2$ has the
form $u 2^k \alpha^{2i}$ with $u\in\mathbb Z_2^\times$.
Replacing it by $(\tau^k\alpha^i)^2$ costs an error of
valuation at least $a+\epsilon$, also for negative $k$.
The constant term is 1 up to valuation at least one.
Consequently $J$ differs from a unit square $B^2$ by
valuation at least
$$
                     \min(a+\epsilon,b)
$$
where $b>1/2$ is fixed. Use the sum of the square roots
just described and 1 for $B$. All cross terms have
valuation at least one, and omitted terms have weight
strictly above $1/2$. We may decrease $b$ to control
the difference between $J$ and $(VZ)^2/2$ as well.
Thus $\tau'=VZ/B$ improves the precision to at least
$\min(a+\epsilon,b)$. Finitely many iterations give (4).

In particular $\mathrm i=\sqrt{-1}$ is absent from $L$.
Otherwise $x=\mathrm i-1$ would have $v(x)=1/2$ and
$x^2=-2(1+x)$. For $u=x/\tau$ we would obtain
$v(u^2-1)=1/2$. This would require $v(u-1)=1/4$ by
$u^2-1=(u-1)^2+2(u-1)$, contrary to the value group.

<a id="division"></a>

## 4. The obstruction after taking any root

Neither $\alpha$ nor $-\alpha$ is a square in $L$.
Otherwise $X=10^c\alpha^n$ would differ from a unit
square by valuation strictly above $1/2$, by (4) and
$5,-1\equiv1\bmod2$. The same approximation to $Q$
follows from (1) by the sum of square roots in Section 3
with precision above $1/2$. This would make $Z$ a difference
of two unit squares up to error of valuation above $1/2$.
By (3) the valuation of that difference has to be twice a
value in $L$, since $u^2-v_0^2=(u-v_0)^2+2v_0(u-v_0)$.
But $v(Z)$ is an odd multiple of $1/(2N)$.

It follows that $\alpha$ is not a square in $L(\mathrm i)$
either, by expanding $(x+\mathrm i y)^2$ with $x,y\in L$.
Thus for every $h\ge0$ the polynomial $U^{2^h}-\alpha$
is irreducible over $L(\mathrm i)$. Indeed in the tower
of square roots a new square would descend by taking
its norm, since the norm of each successive square root
is the negative of its radicand and $-1$ is a square.
Adjoining a $2^h$-th root of $\alpha$ to $L$ therefore
cannot introduce $\mathrm i$, by comparing degrees over
$L$ and $L(\mathrm i)$. For an additional odd root one
may choose a factor of odd degree. Thus for every $d$
there is a $\beta$ with $\beta^d=\alpha$ and
$\mathrm i\notin\mathbb Q_2(\beta)$.

The simple root $\alpha$ gives a simple root $\beta$ of
$F(s^d)$ since $\beta\ne0$. At its irreducible polynomial
a sum of two squares can only have even order. Factor out
the smaller order before squaring, and use the absence of
$\mathrm i$ in the residue field. This proves the test.
