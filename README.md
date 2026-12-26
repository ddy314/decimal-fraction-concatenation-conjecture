# Three-Block Decimal Concatenation Exact Lift

Given three positive reduced fractions $r_i = a_i / b_i$ with $\gcd(a_i,b_i)=1$, $n_i = \mathrm{digits}(a_i)$, and $m_i = \mathrm{digits}(b_i)$, let $\alpha$ and $\beta$ be the base-10 concatenations of their numerators and denominators. We study the Exact Lift equation:

$$
\frac{\alpha}{\beta} = \frac{a_1 10^{n_2+n_3} + a_2 10^{n_3} + a_3}{b_1 10^{m_2+m_3} + b_2 10^{m_3} + b_3} = \sqrt{\left(\frac{a_1}{b_1}\right)^2 + \left(\frac{a_2}{b_2}\right)^2 + \left(\frac{a_3}{b_3}\right)^2} =: \mathcal{R}.
$$

The global conjecture states that this equation has no solutions in positive reduced rationals. All candidates partition into three exceptional branches (**A2**, **DD**, **A1**), and progress concentrates on the surviving one-parameter ray $r=24$, with a finite exclusion through $E=2418705$ and an exact test for each remaining sign branch.

---

## Core Results

- **Common and global reductions**: The normal-digit region ($s_3 \le 0, s_2+s_3 \le 0$), same-base and pure power-of-10 rays $(b \cdot 10^{e_1}, b \cdot 10^{e_2}, b \cdot 10^{e_3})$, forbidden modulo-9 classes, one-digit trailing denominator pairs ($1 \le b_2, b_3 \le 9$, including all three-single-digit triples), and uniform effective height bounds for fixed $(m_2, m_3)$ are closed.
- **Branch A2 and the $r=24$ core ray**: Only 13 first blocks $(b_1, a_1)$ survive. Odd tails satisfy $m_3 \le 6$ and $m_2 < 10^{294400}$. Denominators with 1-to-4-digit significands leave only the double-minus ray $r=24$, and every fixed significand $r$ has finitely many solutions. On $r=24$, exponents $3 \le E \le 2418705$ are empty. The [interval certificate](proofs/a2-ray24-gap.md#window-certificate) uses 42 centres to cover the extension beyond $225000$. The [dual counting test](proofs/a2-ray24-returns.md) gives a sufficient intersection bound for the remaining exponents. At each larger exponent there are at most two solutions. A Euclidean stopping rule and a reduced Gaussian basis each determine whether the first pair exists on a given branch. Large-gcd subsets ($q \ge z^{1-\varepsilon}$), arbitrary-degree curves of genus $\le 1$, explicit cubic relations, $\lvert c \rvert \le 4$ cubics, and multiplicative windows $[E_1, \frac{38}{37}E_1 - 4]$ are effectively closed. The [joint count on two marked lines](proofs/a2-ray24.md#joint-count) makes the ray decidable assuming Theorem A of the December 2026 Vojta preprint. The [quartic sieve](proofs/a2-ray24.md#quartic-sieve) rules out the lowest remaining curve shape with coefficient maximum at most 6 or absolute sum at most 32 for every exponent. The full exceptional set remains open.
- **DD** closes the upper cone $`n_3\ge9S_{12}+2`$. For [odd one-digit tails](proofs/dd-odd-depth.md), both prefix factors constrain the high dyadic depths. The [slope bound](proofs/dd-odd-slope.md#statement) gives $`w\le(1/(4\log_{10}2)+o(1))m_2`$ when $\log\gcd(b_1,b_2)=o(m_2)$. In the canonical window $t_2=1$, $\delta\le1/2$, the [finite test](proofs/dd-odd-windows.md#canonical) covers $S\le8$ alongside the asymptotic entropy and $Z\equiv3\bmod4$ results.
- **A1** satisfies [the relative bound](proofs/a1-two-denominators.md#theorem) $g+k+m_3\ll m_1+m_2$. Fixing the first two denominators therefore gives finiteness with all three numerators moving. The [first JS boundaries](proofs/a1-boundary-depth.md#bounds) satisfy $g\ll r$ on the contact wall and $k\ll g$ on the radius shell. These constants are ineffective. [Balanced denominators](proofs/a1-balanced-windows.md) admit explicit length bounds for $b\ge1$, with [stronger results for pure equal prefixes](proofs/a1-pure-depth.md) and a finite exclusion through $e=18$ for every $g$ starting at $e=1$.

---

## Repository Map

| Path | Responsibility and Contents |
|---|---|
| [docs/frontier.md](docs/frontier.md) | Three-tier open frontier map, six proven $r=24$ barriers, and paper outline |
| [proofs/common.md](proofs/common.md) | Carrier partition, integer sphere recovery, prime-power complement divisibility, Gaussian norm, and height bounds |
| [proofs/a2-reduction.md](proofs/a2-reduction.md) | A2 13 first blocks, odd-tail effective bound $m_2 < 10^{100000+32400 m_3}$, even-tail 2/5-adic split, and smooth closure |
| [proofs/a2-special-denominators.md](proofs/a2-special-denominators.md) | Reductions for $b_2 = r \cdot 10^t$, bidirectional recovery for $r=24$, and fixed-head 19D Subspace finiteness |
| [proofs/a2-ray24.md](proofs/a2-ray24.md) | First-pair tests, six-dimensional reduction, polynomial avoidance and the $E \le 2418705$ certificate |
| [proofs/a2-deep-even.md](proofs/a2-deep-even.md) | A2 deep-even local geometry, $q/f$-height collapse, minus-sign quartic $\mathcal{H}_4$, and fixed-3/shared-7 lifts |
| [proofs/dd.md](proofs/dd.md) | DD gap/surplus system, upper-cone exclusions, canonical Schmidt frontier, and asymptotic theorems |
| [proofs/a1.md](proofs/a1.md) | A1 rational-contact equation, four-layer partition, JS stability proof, and balanced/equal-prefix exclusions |
| [proofs/dd-odd-depth.md](proofs/dd-odd-depth.md) | DD complementary divisibilities, the tail 5 and prime powers of both prefix factors |
| [proofs/dd-first-factor.md](proofs/dd-first-factor.md) | Removing the surplus from the bound on the first prefix factor |
| [proofs/dd-odd-slope.md](proofs/dd-odd-slope.md) | DD joint asymptotic bound at 2 and 5 |
| [proofs/dd-slope-directions.md](proofs/dd-slope-directions.md) | Unconditional restrictions on limiting directions and rational strips for odd DD tails |
| [proofs/dd-moving-divisor.md](proofs/dd-moving-divisor.md) | Algebraicity of the projective numerator point under (V) for arbitrary common divisor |
| [proofs/dd-dyadic-gap.md](proofs/dd-dyadic-gap.md) | Both signs of the polynomial sphere at every dyadic depth, finite strips and $m_2\ll\log(2D)$ under (V) with a moving cofactor |
| [proofs/dd-two-weights.md](proofs/dd-two-weights.md) | Two dyadic weights on the polynomial sphere, both prefix orders, and the bound $m_2\ll\log(2DU)$ for $w\ge2$ under (V) |
| [proofs/dd-odd-descent.md](proofs/dd-odd-descent.md) | Reflection of the sphere, exclusion of square constants, and bounds on the prefix ratio at high depth |
| [proofs/dd-power-test.md](proofs/dd-power-test.md) | Two binomial tests, displacement on a ray, and a conditional bound on the last length at arbitrary dyadic depth |
| [proofs/dd-odd-torus.md](proofs/dd-odd-torus.md) | Conditional reduction for small common divisors and finiteness of the tail-5 progression |
| [proofs/dd-odd-windows.md](proofs/dd-odd-windows.md) | DD dyadic factors, finite exclusions and a canonical calculation |
| [proofs/a1-two-denominators.md](proofs/a1-two-denominators.md) | General A1 finiteness for fixed prefix denominators |
| [proofs/a1-boundary-depth.md](proofs/a1-boundary-depth.md) | A1 relative bounds on the three first JS boundaries |
| [proofs/a1-contact-windows.md](proofs/a1-contact-windows.md) | A1 contact wall, radius and curvature inequalities and finite checks |
| [proofs/a1-balanced-windows.md](proofs/a1-balanced-windows.md) | A1 effective length bounds and pure equal prefixes |
| [proofs/a1-pure-depth.md](proofs/a1-pure-depth.md) | Moving exponents and the two factors of the sphere when $\delta>g$ |
| [proofs/window-units.md](proofs/window-units.md) | Relative Laurent coordinates and reduction of the two missing points under (V) |
| [proofs/a1-shell-low.md](proofs/a1-shell-low.md) | Reduction to shallow first depths on both pure-second-block shells with $n_3\le2g$, $v_5(b_3)\ge\nu$ under (V) |
| [proofs/a1-shell-depth.md](proofs/a1-shell-depth.md) | Conditional finiteness on both first shells for exceptional tail depths with arbitrary first dyadic depth |
| [proofs/a1-js-rays.md](proofs/a1-js-rays.md) | Fixed polynomial families for all six blocks on the ordinary JS boundaries under (V), with a square obstruction and uniqueness for fixed signs |
| [proofs/a1-js-polynomial.md](proofs/a1-js-polynomial.md) | Fixed polynomial parametrizations and exclusion of nonreal ends on the ordinary JS boundaries under (V) |
| [proofs/a1-curvature.md](proofs/a1-curvature.md) | Conditional finiteness on both sides of the shallow first curvature shell for $k\ge g$ |
| [proofs/a1-wall-curve.md](proofs/a1-wall-curve.md) | Conditional exclusion of a split curve and two local bounds on the regular contact wall |
| [proofs/window-curve.md](proofs/window-curve.md) | Constant-term extraction on a relative curve with two missing points under (V) |
| [proofs/a1-wall-depth.md](proofs/a1-wall-depth.md) | Six-term endpoint estimate and conditional finiteness at high first-block depth on the wall with $n_3\le2g$ |
| [proofs/a1-js-torus.md](proofs/a1-js-torus.md) | Conditional finiteness for the near-beta contact wall and two shallow JS shells |
| [proofs/window-torus.md](proofs/window-torus.md) | A differential test and a torus reduction conditional on the truncated height inequality (V) |
| [proofs/a1-pure-directions.md](proofs/a1-pure-directions.md) | Unconditional restrictions on simultaneous limiting directions with a prescribed divisor or cofactor |
| [proofs/a1-pure-rays.md](proofs/a1-pure-rays.md) | Unconditional conic approximation for affine length families with a prescribed divisor polynomial |
| [proofs/a1-pure-inert.md](proofs/a1-pure-inert.md) | Separation from the large-divisor endpoint and dyadic restrictions on the displacements |
| [proofs/a1-pure-norm.md](proofs/a1-pure-norm.md) | Real and dyadic comparison on pure A1 rays and conditional separation at equal word depth |
| [proofs/a1-pure-torus.md](proofs/a1-pure-torus.md) | Conditional finiteness for each fixed $g$ in the pure balanced family |
| [proofs/a1-moving-slope.md](proofs/a1-moving-slope.md) | The strict half-slope with moving $g$ |
| [proofs/a1-slope-directions.md](proofs/a1-slope-directions.md) | Unconditional finiteness in every fixed rational strip and finitely many positive limiting directions away from zero for bounded sign data |
| [proofs/a1-pure-slope.md](proofs/a1-pure-slope.md) | A strict half-slope bound at $g=0$ using the two factors of the sphere |
| [proofs/window-arithmetic.md](proofs/window-arithmetic.md) | Exact ternary quadratic enumeration for both branches |
| [proofs/a2-ray24-gap.md](proofs/a2-ray24-gap.md) | Exterior powers, successive minima and the interval certificate |
| [proofs/a2-ray24-minimal-frame.md](proofs/a2-ray24-minimal-frame.md) | Minimal dimension for positive formal contact gain and uniqueness of the six forms |
| [proofs/a2-ray24-intersection.md](proofs/a2-ray24-intersection.md) | Joint counting bounds, their rank restrictions and the remaining estimate |
| [proofs/a2-ray24-diagonal.md](proofs/a2-ray24-diagonal.md) | One scalar test, with uniform asymptotics for shifted and weakened congruences |
| [proofs/a2-ray24-digit-gap.md](proofs/a2-ray24-digit-gap.md) | A polynomial approximation test with a common exceptional factor of degree at most five |
| [proofs/a2-ray24-digit-plane.md](proofs/a2-ray24-digit-plane.md) | A gap after the first direction and at most one simple root with additional rational columns |
| [proofs/a2-ray24-digit-window.md](proofs/a2-ray24-digit-window.md) | At most six solutions per interval $[e,25e/24-9]$ by comparing four Gaussian bases |
| [proofs/a2-ray24-digit-transport-crt.md](proofs/a2-ray24-digit-transport-crt.md) | A single large partial quotient on the combined modulus and [reconstruction from one vector](proofs/a2-ray24-digit-transport-split.md) at any factorization |
| [proofs/a2-ray24-digit-transport.md](proofs/a2-ray24-digit-transport.md) | Contact bound with nested bases and an [extension to variable common divisors](proofs/a2-ray24-digit-transport-content.md) |
| [proofs/a2-ray24-digit-quaternion.md](proofs/a2-ray24-digit-quaternion.md) | Effective avoidance of curves for [all 480 templates](proofs/a2-ray24-digit-quaternion-templates.md) and a [second-minimum bound on every plane](proofs/a2-ray24-digit-quaternion-planes.md) |
| [proofs/a2-ray24-digit-biquaternion.md](proofs/a2-ray24-digit-biquaternion.md) | Both quaternion lifts, [moving lines](proofs/a2-ray24-digit-biquaternion-lines.md), [unit powers](proofs/a2-ray24-digit-biquaternion-units.md) and [simultaneous directions](proofs/a2-ray24-digit-biquaternion-directions.md) |
| [proofs/a2-ray24-digit-synchrony.md](proofs/a2-ray24-digit-synchrony.md) | Uniqueness of a projection coincidence, [mixed linear equations](proofs/a2-ray24-digit-synchrony-linear.md), [Gaussian interpolation](proofs/a2-ray24-digit-synchrony-interpolation.md) and [generic orders](proofs/a2-ray24-digit-synchrony-torus.md) |
| [proofs/a2-ray24-digit-projective-curves.md](proofs/a2-ray24-digit-projective-curves.md) | Unconditional coefficient bounds on every projective curve in the decimal and Gaussian coordinates |
| [proofs/a2-ray24-digit-single.md](proofs/a2-ray24-digit-single.md) | Trace errors forced by one solution at [seven scales](proofs/a2-ray24-digit-single-chain.md) and for a [common projection](proofs/a2-ray24-digit-single-scales.md) |
| [proofs/a2-ray24-fourth-root.md](proofs/a2-ray24-fourth-root.md) | A scalar residue, square test and exact Gaussian image of the fourth-precision lattice |
| [proofs/a2-ray24-fourth-sieve.md](proofs/a2-ray24-fourth-sieve.md) | All-exponent short-vector exclusion and reconstruction by two centred residues |
| [proofs/a2-ray24-compact.md](proofs/a2-ray24-compact.md) | A ternary lattice of fixed covolume and a separation bound with variable branch offset |
| [proofs/a2-ray24-compact-direction.md](proofs/a2-ray24-compact-direction.md) | One congruence at 5, arbitrary projective equations and bilinear relations between two scalar rotations |
| [proofs/a2-ray24-signed-fibre.md](proofs/a2-ray24-signed-fibre.md) | Unconditional coefficient bound on all rational curves and on curves with bounded torsion of the signed zero divisor |
| [proofs/a2-ray24-signed-order.md](proofs/a2-ray24-signed-order.md) | Effective test for the signed class in every genus and a polynomial bound in the logarithmic coefficient height for every torsion order |
| [proofs/a2-ray24-angular-effective.md](proofs/a2-ray24-angular-effective.md) | Effective angular growth and spacing from a reduced pair of 5-adic logarithms |
| [proofs/a2-ray24-angular-thue.md](proofs/a2-ray24-angular-thue.md) | An angular Thue equation and a uniform power bound in the split case |
| [proofs/a2-ray24-angle-directions.md](proofs/a2-ray24-angle-directions.md) | Seven split directions at most in the stated ball, and a forced dihedral quartic on a smooth genus-one curve |
| [proofs/a2-ray24-angle-joint.md](proofs/a2-ray24-angle-joint.md) | Simultaneous two-descent, [denominator rigidity](proofs/a2-ray24-angle-joint-rigidity.md), the [Mordell–Weil group](proofs/a2-ray24-angle-joint-rank.md) and [all rational sections](proofs/a2-ray24-angle-joint-sections.md) |
| [proofs/a2-ray24-angle-integral-isolation.md](proofs/a2-ray24-angle-integral-isolation.md) | All-exponent isolation on a family of directions, [specialized subgroups](proofs/a2-ray24-angle-integral.md), [sections over a quadratic field](proofs/a2-ray24-angle-integral-sections.md) and [their heights](proofs/a2-ray24-angle-integral-heights.md) |
| [proofs/a2-ray24-angle-basis.md](proofs/a2-ray24-angle-basis.md) | Sign restrictions on a full basis and in a [ball of directions](proofs/a2-ray24-angle-basis-ball.md), [real approximation](proofs/a2-ray24-angle-basis-height.md) and [imaginary class orders](proofs/a2-ray24-angle-basis-class.md) |
| [proofs/a2-ray24-angle-approx.md](proofs/a2-ray24-angle-approx.md) | Separation of exceptional short vectors by cancellation at two scales |
| [proofs/a2-ray24-rotated-gram.md](proofs/a2-ray24-rotated-gram.md) | Effective coefficient bounds for polynomial relations modulo the fixed determinant |
| [proofs/a2-ray24-gram-congruences.md](proofs/a2-ray24-gram-congruences.md) | Two linear congruences at 5, one at 2 under a discriminant condition, and a bound for collinear residues |
| [proofs/a2-ray24-gram-elimination.md](proofs/a2-ray24-gram-elimination.md) | Effective joint bound for an arbitrary curve and one linear congruence of any discriminant on the rotation |
| [proofs/a2-ray24-gram-local.md](proofs/a2-ray24-gram-local.md) | Periodic two-prime test and a bounded list of possible numerators for a fixed non-trace row |
| [proofs/a2-ray24-graph-height.md](proofs/a2-ray24-graph-height.md) | Unconditional height bounds for all rank-two intersections, sharper at fixed quadratic field |
| [proofs/a2-ray24-rank-three-height.md](proofs/a2-ray24-rank-three-height.md) | Unconditional height bound at rank three, a [power bound for a square determinant](proofs/a2-ray24-parametric-basis.md) and three separated exponents |
| [proofs/a2-ray24-spectra-k.md](proofs/a2-ray24-spectra-k.md) | Conditional prime factor bounds, with limits on the [shifted](proofs/a2-ray24-spectra-shift.md) and [coordinate](proofs/a2-ray24-spectra-pivots.md) comparisons |
| [proofs/a2-ray24-spectra-mixed-pade.md](proofs/a2-ray24-spectra-mixed-pade.md) | Conditional bounds for exact prime multiplicities in the quadratic factor, a [uniform version](proofs/a2-ray24-spectra-mixed.md) and the [limit for squarefree values](proofs/a2-ray24-spectra-mixed-limit.md) |
| [proofs/a2-ray24-spectra-both-shape.md](proofs/a2-ray24-spectra-both-shape.md) | Unconditional shape at a single point, [conditional bounds through first degree three](proofs/a2-ray24-spectra-both-overlap.md) and [limits of the simultaneous comparison](proofs/a2-ray24-spectra-both-powers.md) |
| [proofs/a2-ray24-spectra-shape-power.md](proofs/a2-ray24-spectra-shape-power.md) | Conditional power bound in all bidegrees, [local contact](proofs/a2-ray24-spectra-shape-contact.md), [unconditional factor compression](proofs/a2-ray24-spectra-shape-compression.md) and a [conditional square-value test](proofs/a2-ray24-spectra-shape-square.md) |
| [proofs/a2-ray24-spectra-threshold-centres.md](proofs/a2-ray24-spectra-threshold-centres.md) | Conditional bounds at two conjugate centres and a [third-order angular and multiplicity estimate](proofs/a2-ray24-spectra-threshold-pell.md) |
| [checks/ray24/](checks/ray24/cayley_vojta.py) | Symbolic, quaternion, Bruhat, Cayley–Vojta, and C++/GMP 2D lattice audits for $r=24$ |
| [checks/a2/](checks/a2/rational_recovery.py) | Audits for special second denominators, Bugeaud exponent cycles, and quartic transport $\mathcal{H}_4$ |
| [checks/dd/canonical_asymptotics.py](checks/dd/canonical_asymptotics.py) | Shared-budget, two-sheet projection, and $Z \equiv 3 \pmod{4}$ audits for DD |
| [checks/a1/joint_surplus.py](checks/a1/joint_surplus.py) | Algebraic identities, parameter-grid regressions, and contact-wall audits for A1 |

---

## Verification

The optional [marked-line audit](checks/ray24/joint_count.py) runs with `python3 checks/ray24/joint_count.py` in a SageMath Python environment. The [integer lemmas](checks/ray24/JointCount.lean) use Lean 4.36.0 with Mathlib on the import path.
The [modular exclusion](checks/ray24/FourthSieve.lean) was checked with Lean and Mathlib 4.33.1 using `lean checks/ray24/FourthSieve.lean` with Mathlib on the import path.

The [ternary enumeration](checks/ray24/compact.py) uses `cypari2` for basis reduction. The interval generators also require `cypari2` and `fpylll`. The quick coverage check reads the saved endpoints. The full run reconstructs six witnesses for each lattice. Run all three generators in the block below to cover the prefix, the next 34 centres and the final eight. The last generator also verifies the dual bound at its centres.

The following checks cover the contact and intersection arguments, including the algebra used in the conditional estimates. They do not verify the external preprints.

```bash
for check in angular angular_effective angular_rank angular_thue compact compact_direction diagonal digit_gap \
    double_cover dual_returns fibre_bounds \
    fourth_root fourth_sieve gram_congruences gram_elimination gram_local graph_height intersection \
    jet_flags joint_contacts kummer minima minimal_frame octic optimal_chains pencils \
    ramified_jets rank_three_height root_projection rotated_gram signed_fibre signed_order \
    singular spectral_frame three_forms \
    variable_columns weighted_fibres; do
    python3 "checks/ray24/$check.py" || exit 1
done
for check in checks/ray24/{angle,digit,spectra}_agent*.py; do
    python3 "$check" || exit 1
done
```

The Python and lattice checks require Python 3.11+ (`sympy`, `gmpy2`) and `g++` with GMP C++ development headers (`gmpxx.h`) to compile [lattice_scan.cpp](checks/ray24/lattice_scan.cpp). Run from the repository root:

```bash
python3 checks/ray24/cayley_vojta.py
python3 checks/ray24/contact_subspace.py
python3 checks/ray24/marked_weights.py
python3 checks/ray24/six_frame.py
python3 checks/ray24/exterior_gap.py
python3 checks/ray24/check_windows.py      # Identities and coverage of the saved intervals
python3 research/ray24/prefix.py           # E=3..2000 and 82 interval centres
python3 research/ray24/run_windows.py      # Next 34 centres, through E=2037712
python3 research/ray24/three_sixteenths.py # Final eight, through E=2418705
python3 checks/ray24/quaternion_lifts.py
python3 checks/ray24/lattice_scan.py        # Audits 13 <= E <= 2000 and E=1285 boundary; pass --full for E <= 200000
g++ -std=c++17 -O3 -fopenmp checks/ray24/quartic_sieve.cpp -o /tmp/ray24-quartic
OMP_NUM_THREADS=12 /tmp/ray24-quartic      # All exponents, bounded quartic coefficients
python3 checks/ray24/first_pair.py          # E=200010..225000, optional cypari2 acceleration
python3 checks/ray24/lattice_scan.py --advance 100   # Advance the older individual scan from checks/ray24/scan_state.txt
python3 checks/a2/rational_recovery.py
python3 checks/a2/decimal_divisor.py
python3 checks/a2/decimal_rays.py
python3 checks/a2/quartic_transport.py
python3 checks/dd/canonical_asymptotics.py
python3 checks/a1/joint_surplus.py
```
