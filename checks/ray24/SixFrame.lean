import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.GCongr
import Mathlib.RingTheory.Coprime.Basic

/-! Integer nonvanishing for the six-dimensional frame in a2-ray24.md.
The input divisibility follows by clearing the denominators of the conic. -/
namespace Ray24

theorem deep_form {K : Type*} [Field K] (s k X Z U C : K)
    (hs : s^2 = -31) (hq : 4*(X^2 + 31*k^2) = Z*k*U - 4*C*Z^2) :
    k*(248*k + 8*s*X - Z*U) = -4*((X-s*k)^2 + C*Z^2) := by
  have h := congrArg (fun t => 4*k^2*t) hs
  linear_combination hq + h

private theorem small_pair {a b k X m : ℤ}
    (cop : IsCoprime m k) (hq : m ∣ 4*(X^2 + 31*k^2))
    (h : m ∣ a*k+b*X) (hs : 4*(a^2+31*b^2) < m) : a = 0 ∧ b = 0 := by
  have hd : m ∣ 4*(a^2+31*b^2)*(k*k) := by
    rw [show 4*(a^2+31*b^2)*(k*k) =
      (a*k+b*X)*(4*(a*k-b*X)) + 4*(X^2+31*k^2)*b^2 by ring]
    exact dvd_add (dvd_mul_of_dvd_left h _) (dvd_mul_of_dvd_left hq _)
  have hp := (cop.mul_right cop).dvd_of_dvd_mul_right hd
  have hzero : 4*(a^2+31*b^2) ≤ 0 := by
    by_contra! hpos
    exact (not_le.mpr hs) (Int.le_of_dvd hpos hp)
  constructor <;> nlinarith [sq_nonneg a, sq_nonneg b]

private theorem vanishes {t a b : ℤ} (ht : 0 < t) (h : a*t = b)
    (hb : |b| < t) : a = 0 := by
  by_contra hn
  rw [← h, abs_mul, abs_of_pos ht] at hb
  nlinarith [Int.one_le_abs hn]

theorem six_nonvanishing {z k X a b c d e f : ℤ}
    (hz : 1000 ≤ z) (hk : 5*z < k) (hk' : k < 6*z)
    (hx : -139*z^2 < X) (hx' : X < -119*z^2)
    (cop : IsCoprime z k) (hq : z^2 ∣ 4*(X^2 + 31*k^2))
    (ha : 100*|a| < z) (hb : 100*|b| < z)
    (hc : 100*|c| < z) (hd : 100*|d| < z) (he : 100*|e| < z)
    (rel : a*k + b*X + z^2*(c*k+d*z+e*X+f*z^2*(2639*k+14880*z)) = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 ∧ e = 0 ∧ f = 0 := by
  have zp : 0 < z := by linarith
  have kp : 0 < k := by linarith
  have xn : X < 0 := by nlinarith
  have hm : IsCoprime (z^2) k := by rw [sq]; exact cop.mul_left cop
  have hdiv : z^2 ∣ a*k+b*X := by
    refine ⟨-(c*k+d*z+e*X+f*z^2*(2639*k+14880*z)), ?_⟩
    linarith
  have hs : 4*(a^2+31*b^2) < z^2 := by
    have h1 := pow_le_pow_left₀ (by positivity) ha.le 2
    have h2 := pow_le_pow_left₀ (by positivity) hb.le 2
    rw [mul_pow, sq_abs] at h1 h2
    nlinarith
  obtain ⟨rfl, rfl⟩ := small_pair hm hq hdiv hs
  simp only [zero_mul, zero_add] at rel
  have red := (mul_eq_zero.mp rel).resolve_left (by positivity)
  have hcd : |c*k+d*z| < z^2 := by
    apply lt_of_le_of_lt (abs_add_le _ _)
    rw [abs_mul, abs_mul, abs_of_pos kp, abs_of_pos zp]
    nlinarith [mul_lt_mul_of_pos_right hc kp, mul_lt_mul_of_pos_right hd zp,
      mul_lt_mul_of_pos_right hk' zp]
  have htot : |c*k+d*z+e*X| < 3*z^3 := by
    apply lt_of_le_of_lt (abs_add_le _ _)
    rw [abs_mul, abs_of_neg xn]
    nlinarith [mul_lt_mul_of_pos_right he (neg_pos.mpr xn),
      mul_lt_mul_of_pos_right hx zp, mul_le_mul_of_nonneg_right hz (sq_nonneg z)]
  have hf : f = 0 := by
    apply vanishes (t := z^2*(2639*k+14880*z)) (b := -(c*k+d*z+e*X)) (by positivity)
    · linarith
    · rw [abs_neg]
      nlinarith [mul_pos (sq_pos_of_pos zp) kp, pow_pos zp 3]
  rw [hf, zero_mul, zero_mul, add_zero] at red
  have he0 : e = 0 := by
    apply vanishes (neg_pos.mpr xn) (b := c*k+d*z)
    · linarith
    · nlinarith
  rw [he0, zero_mul, add_zero] at red
  have hck : z ∣ c*k := ⟨-d, by linarith⟩
  have hcz := cop.dvd_of_dvd_mul_right hck
  have hc0 : c = 0 := by
    by_contra hne
    linarith [Int.le_of_dvd (abs_pos.mpr hne) ((dvd_abs z c).mpr hcz)]
  rw [hc0, zero_mul, zero_add] at red
  exact ⟨rfl, rfl, hc0, (mul_eq_zero.mp red).resolve_right zp.ne', he0, hf⟩

end Ray24
