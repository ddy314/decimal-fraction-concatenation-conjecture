# The congruence between the trace and the chosen square root

Assume the [local and spectral inputs](a2-ray24-layers.md).
Let $z=10^E$, $l=\log z>4600000$, and take the signs of
$s^2=-31$ at $2,5$ matching a hypothetical solution. For any positive divisor $g$ of $z$,
$$
 \boxed{\quad z/g\mid p k-q s,\quad(p,q)\in\mathbb Z^2
    \setminus\{0\}\quad\Longrightarrow\quad
       \max(|p|,|q|)^{200}g^{125}>z.\quad}                    \tag{1}
$$
There is no coprimality hypothesis on $p,q$. This is a second
two-dimensional restriction, in addition to the
[one on Gaussian coordinates](a2-ray24-angular.md).

## Squaring before reducing the height

Suppose (1) fails. Neither coefficient vanishes because $k,s$ are
units and $z/g>\max(|p|,|q|)$. Write $a=2gp$, $b=2gq$,
$T=\max(|a|,|b|)$, $\delta=\log\max(|p|,|q|)/l$,
$\gamma=\log g/l$ and $h_0=\log(10^9 T)\le (\delta+\gamma)l+23$.
Thus $200\delta+125\gamma\le1$. By the
[deep form calculation](a2-ray24.md#six-frame),
$X-sk$ has orders at least $2E-3,2E$ at 2 and 5 respectively.
Thus the identity
$$
 F z^2=a^2k^2-31b^2-2ab X=(ak-bs)^2-2ab(X-sk)
$$
defines an integer $F$ of absolute value at most $400T^2$.
In particular we have kept the full factor $z^2$, though (1)
starts from the smaller modulus $z/g$.

Write $G=2639k^2/4+3720kz-(744/5)^2z^2$. By $X^2+31k^2=z^2G$,
$$
 M=\frac{5(a^2k^2+31b^2+Fz^2)}{az},\qquad
 M^2=100(Fk^2+b^2G)=A k^2+B k z-C z^2,                    \tag{2}
$$
where
$$
 A=100F+65975b^2,\qquad B=372000b^2,\qquad C=2214144b^2.
$$
In particular $M$ is integral. On this conic the other equation is
$$
                 5a^2k^2+5Fz^2-azM=-155b^2.              \tag{3}
$$
We have $A\ne0$. Otherwise $M^2=b^2 z(372000k-2214144z)$
has odd order at 3 since $3\nmid kz$, $3\parallel372000$ and
$9\mid2214144$. Also $S=B^2+4AC\ne0$. If it vanished then (2)
would force $2C=B k/z$ by completing the square, whereas $k/z<6$.

## Two conjugate factors

Let $r=\sqrt A$ and
$$
        L_\pm=2Ak+Bz\pm2rM,\qquad L_+L_-=S z^2 .
$$
In the notation of the [local valuation convention](a2-ray24-kummer.md)
use $v\mid10$ in $\mathbb Q(r)$. We have
$\nu_v(4A)\le 2h_0 <\nu_v(z)$, since $\log 2/\log 10>1/4$.
Their sum has valuation $\nu_v(4A)$ while their product has
valuation at least $2\nu_v(z)$. Hence **exactly one** has valuation
$\nu_v(4A)$ and the other has valuation at least $\nu_v(z)$.
Let $\mathcal S_+,\mathcal S_-$ be the resulting partition according
to which sign has the smaller valuation. This includes the case
where both factors are rational.

For both signs use
$$
       t_\pm=\frac{-496 A^2 b^2}{a^2 L_\pm^2},\qquad
       x_\pm^{30}=t_\pm .
$$
Then $t_\pm\ne0,1,\infty$. For $t_\pm=1$ the square of $L_\pm$
would be strictly negative real, so $2Ak+Bz=0$ even if $A<0$.
This is impossible since $z\mid2A$ would follow.
At $v\in\mathcal S_\pm$ we have $L_\pm\equiv4Ak\bmod z$.
Multiply (3) by $16A^2$ and reduce modulo $z$ to get
$$
 \nu_v(t_\pm-1)\ge\nu_v(z)-\nu_v(5a^2)-2\nu_v(4A).
$$
The archimedean bounds at both signs are
$$
 |A|\le110000 T^2,\quad |M|\le3000 T z,\quad
 |L_\pm|\le4\cdot 10^6 T^2 z,\quad |S/b^2|\le2\cdot10^{12} T^2 .
$$
Both integral coordinates of $t_\pm$ are divisible by $g^2$.
Consequently, extending the places to any further field,
$$
 h(x_\pm)\le(2l+6h_0-2\gamma l)/30,\qquad
 \sum_{\pm}\sum_{v\in\mathcal S_\pm} n_v\nu_v(t_\pm-1)\ge l-6h_0.
                                                               \tag{4}
$$

## Counting ramification at both signs

Use $\mathcal E=\mathbb Q(r,\mu_{30},x_+,x_-)$, a totally imaginary
Galois field of degree at most $2\cdot8\cdot30^2<15000$. At primes
above 7 and larger it is tame since the degree divides $2\cdot8\cdot30^2$.
Let $D_\pm$ be the sums in the [comparison for thirtieth roots](a2-ray24-layers.md#a-comparison-for-thirtieth-roots).
Then
$$
                (D_++D_-)/2\le (5\delta+3\gamma)l+60.          \tag{5}
$$
Indeed charge both signs at primes dividing $31pqA$, with total log
radical at most $\log31+2\delta l+2(\delta+\gamma)l+\log(4\cdot110000)$. Away from these primes
and $2,3,5$, the quadratic field is unramified and $a,b,A$ are units.
Only a zero of $L_\pm$ on reduction can cause ramification of
$x_\pm$. This requires the prime to divide $S/b^2$. In the unramified quadratic field
each positive valuation of $L_\pm$ costs at least $\log P$ at
the underlying prime $P$. Thus the number of charged signs, times
$\log P$, is at most $\nu_v(L_+L_-)=\nu_v(S/b^2)$. This remains
true on further extension with the normalized valuations.
Their combined cost after averaging is at most
$\tfrac12\log|S/b^2|\le(\delta+\gamma)l+\tfrac12\log(8\cdot10^{12})$. Adding the two estimates proves (5).

## Finite-place comparison

For each sign use only places over $\mathcal S_\pm$ for positive
weights. Choose the closest $\zeta_v\in\mu_{30}$ and put
$w_v=(\nu_v(x_\pm-\zeta_v)-11\log P)_+$. The remaining factors of
$x_\pm^{30}-1$ together cost at most $\nu_v(30)$, as in the
[sixth-root calculation](a2-ray24-kummer.md). Thus (4) gives
$$
                   (W_++W_-)/2\ge l/2-3h_0-16 .
$$
Apply (3) of the [comparison](a2-ray24-layers.md) and average over both
signs. That inequality also applies if one set carries very little
weight. Denote its coefficient of $D$ by $B_*$ to distinguish it from
the conic coefficient. We obtain
$$
 (J-2\log2)(l/2-3h_0-16)
 \le R(2l+6h_0-2\gamma l)/30
          +B_*((5\delta+3\gamma)l+60)+40000.                \tag{6}
$$
After using $h_0\le(\delta+\gamma)l+23$ and dividing by $l$,
the difference between left and right sides exceeds $.02$ at
each vertex of the triangle $200\delta+125\gamma\le1$ in the
first quadrant. This proves (1). The [rational checks](../checks/ray24/root_projection.py)
verify the identities and margins.

## Effect on mixed congruences

In [the Gaussian notation](a2-ray24-angular.md#projection-of-the-exact-solution)
we have $k(n,m)\equiv s(u,v)\bmod z/2$. Let $(c,d)$ and $(p,q)$ be
nonzero integer pairs and put $C_*=\max(|c|,|d|)$, $T_*=\max(|p|,|q|)$.
If
$$
                p(cu+dv)-q(cn+dm)\equiv0\pmod{z/2},
$$
then $(pk-qs)(cu+dv)\equiv0\bmod z/2$. Set
$g_1=\gcd(cu+dv,z/2)$, $g_2=z/(2g_1)$. We have
$g_2\mid pk-qs$ and $g_1\mid cn+dm$. Applying (1) with $g=2g_1$
and the [Gaussian estimate](a2-ray24-angular.md) with $g=2g_2$
gives
$$
             g_1>\frac{z^{1/125}}{2T_*^{8/5}},\qquad
             g_2>\frac{z^{1/8}}{2 C_*^{15/8}}.             \tag{7}
$$
Thus a small product relation must share the divisibility
quantitatively. These bounds do not exclude a balanced split.
