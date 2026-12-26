import Mathlib.Data.Int.ModEq
import Mathlib.Tactic.Ring

/-!
The finite implication used in a2-ray24-fourth-sieve.md.
The last computation uses native_decide. Its moduli are independent of
the table of counts in fourth_sieve.py. Only the power periods matter.
-/

namespace Ray24

def lhs (n : ℤ) : ℤ := 4 * n ^ 2

def rhs (z Q P : ℤ) : ℤ := (2639 * z ^ 2 - 124) * P + 11250 * z ^ 2 * Q

def lhs' (b : ℤ) : ℤ := 62500 * b ^ 2

def rhs' (z u n P : ℤ) : ℤ :=
  246016 * z ^ 2 * P + 248000 * z * u * n + 15625 * (2639 * z ^ 2 - 124) * u ^ 2

def passes (Q u P : ℤ) (D i p : ℕ) : Bool :=
  if p ≤ 1 ∨ (10 : ℤ) ^ D % p ≠ 1 then true else
  let z := (10 : ℤ) ^ i % p
  let v := rhs z Q P % p
  (List.range p).any fun n =>
    decide (lhs n % p = v) &&
      let v' := rhs' z u n P % p
      (List.range p).any fun b => decide (lhs' b % p = v')

theorem residue (x : ℤ) {p : ℕ} (h : 1 < p) :
    ∃ y ∈ List.range p, (y : ℤ) ≡ x [ZMOD p] := by
  have hp : (0 : ℤ) < p := by omega
  refine ⟨(x % p).toNat, List.mem_range.mpr ?_, ?_⟩
  · have := Int.emod_lt_of_pos x hp
    omega
  · rw [Int.toNat_of_nonneg (Int.emod_nonneg x hp.ne')]
    exact Int.emod_emod x p

theorem passes_of_lift {Q u P n b : ℤ} {E D i : ℕ}
    (h₁ : lhs n = rhs (10 ^ E) Q P) (h₂ : lhs' b = rhs' (10 ^ E) u n P)
    (d : ℕ) (hd : E = i + D * d) (p : ℕ) :
    passes Q u P D i p = true := by
  unfold passes
  split
  · rfl
  next h =>
    have hp : 1 < p := by omega
    have hp' : (1 : ℤ) < p := by omega
    have he : (10 : ℤ) ^ D ≡ 1 [ZMOD p] := by
      show (10 : ℤ) ^ D % p = 1 % (p : ℤ)
      rw [Int.emod_eq_of_lt (by decide) hp']
      exact of_not_not (fun hn => h (Or.inr hn))
    have hz : (10 : ℤ) ^ i % p ≡ (10 : ℤ) ^ E [ZMOD p] := by
      rw [hd, pow_add, pow_mul]
      have h1 := (he.pow d).mul_left ((10 : ℤ) ^ i)
      rw [one_pow, mul_one] at h1
      exact Int.ModEq.trans (Int.emod_emod _ _) h1.symm
    obtain ⟨x, hx, hn⟩ := residue n hp
    obtain ⟨y, hy, hb⟩ := residue b hp
    have hc := ((hz.pow 2).mul_left 2639).sub (Int.ModEq.refl 124)
    refine List.any_eq_true.mpr ⟨x, hx, Bool.and_eq_true_iff.mpr ⟨decide_eq_true ?_, ?_⟩⟩
    · have hr := (hc.mul_right P).add (((hz.pow 2).mul_left 11250).mul_right Q)
      have hl : lhs x ≡ lhs n [ZMOD p] := (hn.pow 2).mul_left 4
      rw [h₁] at hl
      exact hl.trans hr.symm
    · refine List.any_eq_true.mpr ⟨y, hy, decide_eq_true ?_⟩
      have hr := ((((hz.pow 2).mul_left 246016).mul_right P).add
        (((hz.mul_left 248000).mul_right u).mul hn)).add
          ((hc.mul_left 15625).mul_right (u ^ 2))
      have hl : lhs' y ≡ lhs' b [ZMOD p] := (hb.pow 2).mul_left 62500
      rw [h₂] at hl
      exact hl.trans hr.symm

def survives (Q u P : ℤ) (D i : ℕ) : List (ℕ × List ℕ) → Bool
  | [] => true
  | (k, ms) :: rest =>
    if k = 0 then true else
    (List.range k).any fun j =>
      let i' := i + D * j
      (ms.all (passes Q u P (D * k) i')) && survives Q u P (D * k) i' rest

theorem survives_of_lift {Q u P n b : ℤ} {E : ℕ}
    (h₁ : lhs n = rhs (10 ^ E) Q P) (h₂ : lhs' b = rhs' (10 ^ E) u n P)
    (steps : List (ℕ × List ℕ)) (D i d : ℕ) (hd : E = i + D * d) :
    survives Q u P D i steps = true := by
  induction steps generalizing D i d with
  | nil => rfl
  | cons pair rest ih =>
    obtain ⟨k, ms⟩ := pair
    rw [survives]
    split
    · rfl
    next hk =>
      have he : E = (i + D * (d % k)) + D * k * (d / k) := by
        calc
          E = i + D * (d % k + k * (d / k)) := by rw [Nat.mod_add_div, hd]
          _ = _ := by ring
      refine List.any_eq_true.mpr ⟨d % k, List.mem_range.mpr
        (Nat.mod_lt d (Nat.pos_of_ne_zero hk)), Bool.and_eq_true_iff.mpr ⟨?_, ?_⟩⟩
      · exact List.all_eq_true.mpr (fun p _ => passes_of_lift h₁ h₂ _ he p)
      · exact ih _ _ _ he

def stages : List (ℕ × List ℕ) :=
  [(2, [3, 11]), (3, [7, 13, 37]), (2, [101]), (2, [73, 137]),
   (5, [31, 41, 61, 211, 241, 271]), (7, [29, 43, 71, 127, 239, 281, 421]),
   (2, [17, 113, 337])]

def found : Bool :=
  (List.range 427).any fun i =>
    let Q := (i : ℤ) - 213
    (List.range 108).any fun j =>
      let P := (j : ℤ) ^ 2 + 18 * Q
      decide (Q ≠ 0 ∧ 0 < P ∧ P < 16384 ∧ 3264 * P > 625 * (j : ℤ) ^ 2) &&
      (List.range 6).any fun t => survives Q (t + 1) P 1 0 stages

theorem no_short_parameters (E : ℕ) (Q u a P n b : ℤ)
    (hQ : -213 ≤ Q ∧ Q ≤ 213 ∧ Q ≠ 0)
    (hu : 1 ≤ u ∧ u ≤ 6) (ha : 0 ≤ a ∧ a ≤ 107)
    (hP : P = a ^ 2 + 18 * Q) (h : 0 < P ∧ P < 16384 ∧ 3264 * P > 625 * a ^ 2)
    (h₁ : 4 * n ^ 2 = (2639 * (10 ^ E) ^ 2 - 124) * P + 11250 * (10 ^ E) ^ 2 * Q)
    (h₂ : 62500 * b ^ 2 = 246016 * (10 ^ E) ^ 2 * P +
      248000 * 10 ^ E * u * n + 15625 * (2639 * (10 ^ E) ^ 2 - 124) * u ^ 2) :
    False := by
  have he : found = true := by
    refine List.any_eq_true.mpr ⟨(Q + 213).toNat, List.mem_range.mpr (by omega), ?_⟩
    refine List.any_eq_true.mpr ⟨a.toNat, List.mem_range.mpr (by omega), ?_⟩
    dsimp only
    rw [show ((Q + 213).toNat : ℤ) - 213 = Q by omega, Int.toNat_of_nonneg ha.1, ← hP]
    refine Bool.and_eq_true_iff.mpr ⟨decide_eq_true ⟨hQ.2.2, h⟩, ?_⟩
    refine List.any_eq_true.mpr ⟨(u - 1).toNat, List.mem_range.mpr (by omega), ?_⟩
    rw [show ((u - 1).toNat : ℤ) + 1 = u by omega]
    exact survives_of_lift (Q := Q) (n := n) (b := b) (E := E)
      h₁ h₂ stages 1 0 E (by omega)
  have hf : found = false := by native_decide
  rw [hf] at he
  contradiction

end Ray24
