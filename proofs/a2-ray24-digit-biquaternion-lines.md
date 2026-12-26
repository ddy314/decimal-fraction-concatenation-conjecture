# Moving lines and parametrized curves in the second algebra

Write $x=b_6$ in the rational basis $1,i,J,iJ$ of the
[second quaternion algebra](a2-ray24-digit-biquaternion.md#denominators-and-the-quaternion-coordinates).
The only hypotheses needed here are
$$
       d x\in\mathbb Z^4,\qquad N(x)=c\ne0,\qquad Q(x)=10^E,
$$
where $N$ is the reduced norm, $Q$ is the positive definite
form from the common lift, and $d,c,Q$ range over the fixed finite
list. All constants below are effective. No condition on the first
quaternion lift is required.

**Theorem.** Let $H\ge2$ bound the largest absolute primitive
Plücker coordinate of any rational projective line through $[x]$.
Then
$$
                    \boxed{ E\ll H\log^2(2H). }               \tag{1}
$$
More precisely, restrict the reduced norm to that line. For
a definite restriction $E\ll\log(2H)$. Otherwise let $D$ be
the real quadratic field splitting the restriction and let $R$
be the logarithm of its least totally positive unit $>1$. Then
$$
                        E\ll R\log(2H).                       \tag{2}
$$
In particular every moving line with splitting field in a fixed
finite list has Plücker height at least a fixed power of $10^E$
for large $E$. This includes lines given by moving embeddings
of the same real quadratic field and arbitrary invertible rational
left and right multipliers. Indeed multiplication just scales the
restricted norm. The bounds hold in the field coordinates of
$v$ too, by the fixed invertible coordinate changes.

Here is a more general statement. Let $F$ be a vector of four
integral binary forms of common degree $m\ge1$, with coefficients
bounded by $H\ge2$ and no common geometric projective zero.
Assume $[x]=[F(X,Y)]$ for some rational parameter. Write
$D_F=N(F)$. It has no rational projective zero by division.

* If $D_F$ has two distinct irreducible factors over $\mathbb Q$,
  then $E\ll_m \log(2H)$.
* For a power of an irreducible quadratic, up to a constant,
  the bounds for the definite and indefinite cases above hold
  with constants depending on $m$. In the indefinite case
  $E\ll_m H^{2/m}\log^2(2H)$.
* For a power of one irreducible form of degree at least three,
  $E\ll_m H^{O_m(1)}$.

The statement concerns rational parameters. In particular a
birational parametrization covers the smooth rational points
of its projective image.

## Reduction to a binary form

Take $X,Y$ coprime integers and put $M=\max(|X|,|Y|)$ and
$B=\log(2H)$. In this proof the implied constants may depend
on $m$. Write $dx=(a_0/b_0)F(X,Y)$ in lowest terms. An integer
of size $H^{O(1)}$ times each of the two pure powers of degree
$2m-1$ lies in the ideal of the $F_i$ with multipliers of
degree $m-1$ and coefficient sizes $H^{O(1)}$. In fact the
monomial multiples span that degree since two generic linear
combinations of the $F_i$ are coprime. Select an invertible
minor and use its adjugate. Thus $b_0\le H^{O(1)}$ by
coprimality, and $\max|F_i(X,Y)|\ge M^m H^{-O(1)}$.
The equation
$$
             a_0^2 D_F(X,Y)=b_0^2 d^2 c
$$
bounds both $|a_0|$ and $|D_F(X,Y)|$ by $H^{O(1)}$. By positive
definiteness and the bound in the other direction on the $F_i$,
$$
         2m\log M=E\log 10+O(B),\qquad
            v_5(Q(F(X,Y)))\ge E-O(B).                        \tag{3}
$$

All primitive factors of $D_F$ have coefficients $H^{O(1)}$
by the Mahler measure bound. Two coprime nonconstant factors
of degrees $j,k$ each take nonzero integer values of size
$H^{O(1)}$. The same adjugate argument in degree $j+k-1$
gives $M^{j+k-1}\le H^{O(1)}M^{j+k-2}$. This proves the first
case. For an irreducible factor of degree at least three, the
[Thue estimate of Bugeaud and Győry used for the graph problem](a2-ray24-graph-height.md)
(Theorem 3, (3.3)) gives $\log M\ll H^{O(1)}$ using the stated
coefficient and right-side bounds.

It remains to handle
$$
    D_F=c_1(aX^2+bXY+c_2 Y^2)^m,\qquad \Delta=b^2-4ac_2 ,
$$
with primitive irreducible quadratic and $c_1$ a nonzero
integer. Its coefficients are $O_m(H^{2/m})$ by multiplicativity
of Mahler measure and the coefficient bound $O_m(H^2)$ on $D_F$.
If $\Delta<0$, completing the square gives $M\le H^{O(1)}$.
Otherwise $D=\mathbb Q(\sqrt\Delta)$ is real quadratic.

## A large real ratio close to a small algebraic number at 5

Put $\theta=2a X+(b+\sqrt\Delta)Y$. Interchange the two real
embeddings if needed so $|\theta|\ge |\theta'|$. Both are
algebraic integers and the absolute norm is between one and
$H^{O(1)}$. The change of coordinates and its inverse have
entries of size $H^{O(1)}$ at either embedding. Thus for
$\eta=\theta/\theta'$ we have
$$
          W=\log |\eta|=(E\log10)/m+O(B).                    \tag{4}
$$
The finite-place contribution to the logarithmic height of
$\eta$ is $O(B)$ by the norm bound.

Express $Q(F)$ as a binary form in $\theta,\theta'$. Its
coefficients have absolute logarithmic heights $O(B)$. Neither
extreme coefficient vanishes because both coordinate axes
correspond to real parameter points, $F$ has no base point and
$Q$ is positive definite. Factor it as
$$
               A\prod_{j=1}^{2m}(\theta-\xi_j\theta').
$$
Every $\xi_j$ is nonzero of absolute logarithmic height $O(B)$
and degree at most $4m$ over $\mathbb Q$, by the polynomial
root bound. At a fixed place over 5, normalized by $v_5(5)=1$,
(3) yields one $\xi=\xi_j$ for which
$$
       \beta=\eta/\xi,\qquad \beta\ne1,\qquad
                       v_5(\beta-1)\ge E/(2m)-O(B).           \tag{5}
$$
Here $v_5(A)$, $v_5(\theta')$ and $v_5(\xi)$ are all $O(B)$
in absolute value by their respective height or norm bounds.
We can assume $E$ exceeds a sufficiently large multiple of
$B$, so $W\asymp E$ and $\beta$ is a local unit.

## Keeping just one power of the regulator

Let $\varepsilon=\exp R$ be the specified quadratic unit.
If $\beta$ and $\varepsilon$ are multiplicatively dependent,
$\beta$ is an algebraic unit with some power in $D$. The ratios
of its conjugates over $D$ are roots of unity of degree bounded
in terms of $m$ alone. Thus for some bounded positive integer
$t$ all the conjugates of $\beta^t$ over $D$ agree, and after
doubling $t$ we have $\beta^t=\varepsilon^n$. By (4) and
$h(\xi)=O(B)$, $0<|n|\ll E/R$. The order of
$\varepsilon^{24}-1$ at 5 is at least $1/2$ by the residue degree
and ramification bounds in $D$, and at most $O(R)$ by its norm.
The binomial valuation formula now gives
$$
 v_5(\beta-1)\le v_5(\varepsilon^{24n}-1)\ll R+\log(2E),
$$
which suffices by (5).

In the independent case use the
[reduced pair of logarithms](a2-ray24-angular-effective.md#a-regulator-bound-with-a-reduced-pair-of-logarithms)
in the following form. For integers $r,s$,
$$
     h(\beta^r\varepsilon^s)
       \ll |r|B+|rW+sR|.
$$
Indeed the factor $\xi^{-r}$ and the finite places of
$\eta^r$ cost $O(|r|B)$. The archimedean logarithms of
$\eta^r\varepsilon^s$ are $\pm(rW+sR)$. Take a Gauss-reduced
basis of the lattice of vectors $(rB,rW+sR)$ and denote its
lengths by $L_1,L_2$. Both are bounded below by an absolute
positive constant since $B\ge1$ and
$R\ge\log((3+\sqrt5)/2)$. Moreover
$L_1L_2\le 2BR/\sqrt3$. Write the associated algebraic numbers
as $\gamma_i=\beta^{r_i}\varepsilon^{s_i}$ and
$\beta=\gamma_1^{b_1}\gamma_2^{b_2}$. By determinants
$$
              |b_i|\ll E L_{3-i}/(BR).
$$
If one exponent is zero the other is $\pm1$, so one basis
length is $\gg E$ and the result follows.

Otherwise use the cited Bugeaud–Laurent inequality with
logarithmic height parameters $C_m L_i$. The numbers generate
a field of degree at most $4m$, are multiplicatively independent
and are units at the chosen place. After inverting factors as
needed the valuation of the difference of positive powers is
$v_5(\beta-1)$. The parameter $b'$ of that inequality is
$O_m(E/(BR))$. Hence
$$
       E\ll_m BR\big(1+\log^+(E/(BR))\big)^2 .
$$
This proves $E\ll_m BR$. The
[quadratic regulator bound](a2-ray24-angular-effective.md#uniform-estimate-and-applications)
gives $R\ll\sqrt{D_0}\log(2D_0)$, where $D_0$ is the field
discriminant. The totally positive generator costs at most
twice the usual regulator. Since $D_0\mid\Delta$ and
$|\Delta|\ll_m H^{4/m}$, the parametrized assertion follows.

## The discriminant of a line

For a rational line take the saturated rank-two integer lattice
in its vector space. Its basis minors are the primitive Plücker
coordinates. Project onto two coordinates where a minor of
absolute value $p>0$ occurs. A Hermite basis of the image has
entries bounded by its index $p$. Lifting that basis by Cramer's
rule gives vectors of size at most $2H$. Use these as the two
columns of the degree-one parametrization.

The discriminant of the restricted norm is **quadratic in the
minors**, by applying Cauchy–Binet twice to the determinant
of the restricted symmetric matrix. It is therefore $O(H^2)$,
and the same bound holds after removing content. This gives
$R\ll H\log(2H)$ and proves (1) and (2).
