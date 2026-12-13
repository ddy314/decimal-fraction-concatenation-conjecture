import Mathlib.Algebra.Prime.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.GCongr

/-! Integer part of the joint-count obstruction. Here u = -X and q is the
    primitive contact value after removing the fixed factor 25. -/
namespace Ray24

theorem contact_identity (N k z : ℤ) :
    100 * ((31*N - 30*z*k)^2 + 31*k^2) -
      z^2 * (65975*k^2 + 372000*z*k - 2214144*z^2) =
    31 * (3100*N^2 - 6000*z*N*k + (100 + 775*z^2)*k^2 -
      12000*z^3*k + 71424*z^4) := by ring

theorem contact_bounds {z k q : ℤ} (hz : 0 < z)
    (lo : 5*z < k) (hi : k < 6*z)
    (hq : 25*q = 65975*k^2 + 372000*z*k - 2214144*z^2) :
    50000*z^2 < q ∧ q < 100000*z^2 := by
  have hk : 0 < k := by linarith
  constructor
  · nlinarith [mul_pos (sub_pos.mpr lo) hk, mul_pos (sub_pos.mpr lo) hz]
  · nlinarith [mul_pos (sub_pos.mpr hi) hk, mul_pos (sub_pos.mpr hi) hz]

-- The homogeneous equations of the marked lines give the four disjuncts.
-- p is outside S, so it divides neither the decimal base nor z.
theorem joint_support {p u k z q : ℤ} (hp : Prime p)
    (hz : ¬p ∣ z) (h25 : ¬p ∣ 25) (h100 : ¬p ∣ 100)
    (he : 100 * (u^2 + 31*k^2) = z^2 * (25*q)) :
    (p ∣ k ∨ p ∣ z ∨ p ∣ u^2 + 31*k^2 ∨ p ∣ 25*q) ↔ p ∣ k*q := by
  have hzz : ¬p ∣ z^2 := fun h => hz (hp.dvd_of_dvd_pow h)
  have both : p ∣ u^2 + 31*k^2 ↔ p ∣ q := by
    have equiv : (p ∣ 100 * (u^2 + 31*k^2)) ↔ p ∣ z^2 * (25*q) := by rw [he]
    simpa only [hp.dvd_mul, h100, hzz, h25, false_or] using equiv
  simp only [both, hp.dvd_mul, hz, h25, false_or, or_self]

-- Exponentiate the proposed inequality with epsilon = 1/6 and C = 0.
-- R is the product of the distinct counted primes, including overlaps only once.
theorem joint_gap {u k z q R : ℤ} (hz : 10^6 ≤ z)
    (hu : 119*z^2 < u) (hk : 5*z < k)
    (hq : q < 100000*z^2) (hr : 0 ≤ R) (hR : R ≤ k*q) :
    R^6 * (u*k) < (u*k^2)^6 := by
  have hzp : 0 < z := by linarith
  have hkp : 0 < k := by linarith
  have hup : 0 < u := by nlinarith
  have h₁ : R ≤ k*(100000*z^2) :=
    hR.trans (mul_le_mul_of_nonneg_left hq.le hkp.le)
  have h₂ : 595*z^3 ≤ u*k := by
    calc
      _ = (119*z^2)*(5*z) := by ring
      _ ≤ u*k := by gcongr
  have h₃ : (100000*z^2)^6 < (u*k)^5 := by
    calc
      _ = 100000^6*z^12 := by ring
      _ < 595^5*z^3*z^12 := by
        apply mul_lt_mul_of_pos_right _ (by positivity)
        have hm := pow_le_pow_left₀ (by norm_num : (0:ℤ) ≤ 10^6) hz 3
        linarith
      _ = (595*z^3)^5 := by ring
      _ ≤ _ := pow_le_pow_left₀ (by positivity) h₂ 5
  calc
    _ ≤ (k*(100000*z^2))^6 * (u*k) := by gcongr
    _ = (100000*z^2)^6 * (k^6*(u*k)) := by ring
    _ < (u*k)^5 * (k^6*(u*k)) := mul_lt_mul_of_pos_right h₃ (by positivity)
    _ = _ := by ring


-- For a prime not dividing z, substitute k=z*u, X=z*h in the contact
-- identity and in the auxiliary equation, then cancel z^2.
theorem quartic_scale (z u h a b c d e f g i j l n : ℤ) :
    let k := z*u
    let X := z*h
    a*k^4 + b*k^3*z + c*k^2*z^2 + d*k*z^3 + e*z^4 +
      f*k^2 + g*k*z + i*z^2 + X*(j*k + l*z) + n =
    z^4 * ((((a*u + b)*u + c)*u + d)*u + e) +
      z^2 * (((f*u + g)*u + i) + h*(j*u+l)) + n := by
  dsimp
  ring

theorem conic_scale (z u h : ℤ) :
    100*((z*h)^2 + 31*(z*u)^2) -
      z^2 * (65975*(z*u)^2 + 372000*z*(z*u) - 2214144*z^2) =
    z^2 * (100*(h^2 + 31*u^2) -
      z^2 * (65975*u^2 + 372000*u - 2214144)) := by ring

theorem quartic_local (k s a b c d : ℤ) :
    a*k^4 + b*k^2 + (s*k)*(c*k) + d =
    a*(k^2)^2 + (b+c*s)*k^2 + d := by ring

end Ray24
