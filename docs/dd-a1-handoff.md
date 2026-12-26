# DD and A1 continuation notes

Use the [frontier table](frontier.md) for the unconditional windows.
The sequence arguments below assume the
[truncated height inequality (V)](../proofs/window-torus.md#scope).
**Finiteness leaves a possible finite exceptional set.** These
arguments give no effective cutoff for checking it. The finite
pure-prefix check still ends at $e=18$.

## Where the proofs end

| Family | Last proved result | Proof entry point |
|---|---|---|
| First JS contact wall | Finite under (V), including failure of `(2S)` | [Above $2g$](../proofs/a1-js-deep.md#result) and [at or below $2g$](../proofs/a1-js-exclusion.md#equal) for $n_3$ |
| Pure equal prefixes with $\delta=g+1$ | Finite under (V) for all $e$. Unconditional on each fixed arithmetic ray with prescribed divisor polynomial | [Reduction](../proofs/a1-pure-next.md#result), [ordinary factors](../proofs/a1-pure-ordinary.md#result), [split factors](../proofs/a1-pure-split.md#finish) |
| First JS shells with $b_2=10^\nu$ | Finite on radius for $k\ge5.947g$ under (V). Both shells have additional restrictions below | [Wronskian](../proofs/a1-js-wronskian.md#finish), [depths](../proofs/a1-js-high.md#result), [area](../proofs/a1-js-surface.md#result) |
| Odd one-digit DD | Finite under (V) if the common divisor has prime factors in a fixed finite set | [Radical bound](../proofs/dd-radical.md#result) and [complementary estimate](../proofs/dd-common-growth.md#result) |

The proposed next steps below are open. The notation is local to
each section.

<a id="dd"></a>

## DD with a moving common divisor

Use [the conic notation](../proofs/dd-moving-divisor.md#result).
Take $t=m_2$, $n=n_3>1$, $B=b_1$, $b=b_2$, $c=b_3$,
$D=\gcd(B,b)$ and $K$ the decimal torus field. Keep
$w=v_2(5(10^t B+b)+c)$. This includes $c=5$ and the high
depths $w=2n-2$ and $w\ge2n$. The projective numerator point
is algebraic over $K(B,b)$. Split by the transcendence degree
of $K(B,b)$ over $K$.

* **Zero.** [Laurent reduction](../proofs/dd-moving-divisor.md#laurent)
  gives $n=o(t)$ and [the depth estimate](../proofs/dd-common-moving.md#depth)
  gives $w=o(t)$. Algebraicity of $D$ alone
  [suffices](../proofs/dd-moving-surface.md#result) to reach this case.
  The remaining task is to exclude the identities with small $n,w$.
* **One.** The [two conjugate ends](../proofs/dd-moving-ratio.md#result)
  give $\lim w/t<1$, hence $\lim n/t<1/2$ at the two high depths.
  The degree count concerns the original denominators. Adjoining
  $D$ need not preserve it.
* **Two.** Start with [the sphere image](../proofs/dd-sphere-image.md#result),
  [the gap pairs](../proofs/dd-gap-independence.md#result) and
  [the two coordinate projections](../proofs/dd-axis-independence.md#result).
  For $U=10^{t+1}B/c$ and $V=10b/c$, the last proof gives an
  affine line as the normalized base of either pencil.
  A next test is to use $dU\wedge d(x/z)$ and $dV\wedge d(y/z)$
  against the torus volume. Nonvanishing follows from the coordinate
  projections. The unresolved calculation is the cost of the poles
  at $z=0$ relative to the local gains.

<a id="shells"></a>

## A1 on the first JS shells

Keep the [shell definitions](../proofs/a1-js-high.md#result) and
$\nu=k-g+s-1$. Separate the cases $b_2=10^\nu$ and $b_2>10^\nu$
before using the following two reductions.

* **Pure second denominator and $n_3\le2g$.**
  [The low-tail reduction](../proofs/a1-js-shells.md#result)
  leaves curvature with $k<g$ and both first depths below $\nu$.
  Use the [fixed polynomial families](../proofs/a1-js-rays.md#setup),
  the [two derivative comparisons](../proofs/a1-js-exclusion.md#twosides)
  and the [numerator restriction on $u(0)$](../proofs/a1-js-exclusion.md#numerator).
  The slope bound is $k\le(13/16-\epsilon)g$, with $8/11$
  replacing $13/16$ when $s=2k+1$. Try adapting the square
  identity (19) of [the wall proof](../proofs/a1-js-exclusion.md#square)
  at 5. First rederive its order of vanishing with $h'=2k'+r'$.
  The wall substitution $h'=p+k'$ is unavailable in general.
* **Pure second denominator and $n_3>2g$.** Put
  $d_p=v_p(b_3)-\nu$. Outside a finite set one needs
  $g<d_2\le m_3-2$ and $g<d_5<m_3$.
  In the [dependent case](../proofs/a1-js-high.md#circle)
  use (13) on the remaining nonreal curve. On radius in the
  independent case use [the signed forms](../proofs/a1-js-angles.md#bounds)
  and [the Wronskian](../proofs/a1-js-wronskian.md#cost).
  The next issue is the two conjugate boundary curves over
  $v=0$ when each meets $b=\infty$ only once.
* **Moving second denominator.** Restart from
  [JS3–JS5](../proofs/a1.md#a1-04). Writing $b_2=10^\nu+j$ with
  $j>0$ gives $`j<0.535\,10^{\nu-2k}`$ and $\nu>2k$.
  Keep the extra $10^{k+g+1}j$ in $U_2$. A possible next
  calculation is to bound the cost at primes shared by two
  denominators in the volume form of the three denominators.

<a id="pure"></a>

## A1 with two pure equal prefixes

Return to $b_1=b_2=10^e$, $b_3=10^{e+\delta}j$ and
$L=e+\mathrm{digits}(j)$. The [one-variable reduction](../proofs/a1-pure-torus.md#statement)
and [slope bounds](../proofs/a1-pure-norm.md#result) leave two
moving regimes under (V).

* For $\delta\le g$ one needs $2g\ge L+\epsilon e$.
  [Reflection](../proofs/a1-pure-reflection.md#result) gives
  further parity restrictions when $e$ is even.
* For $\delta\ge g+2$ one needs $L=2\delta$, $\delta-g=o(e)$,
  $e$ even and $j\equiv3\bmod4$. Start with the
  [displacement signs](../proofs/a1-pure-inert.md#signs).
  To reuse the [simple-root test](../proofs/window-dyadic-root.md#result)
  at $v(MZ)=0$, check the odd degree after dividing the parameter,
  the strict weight interval for $10^\delta$, and the odd terms
  in $Qj$. These checks are open for a general displacement.

**Norm correction.** For arguments relying on the former
leading-coefficient rule, use the [counterexample and gap condition](../proofs/window-dyadic-norm.md#gap).
Evenness of the leading exponent alone does not give the residue
of the coefficient. The [DD application](../proofs/dd-dyadic-gap.md#weights)
and [pure A1 comparison](../proofs/a1-pure-norm.md#comparison)
give the replacement arguments.
