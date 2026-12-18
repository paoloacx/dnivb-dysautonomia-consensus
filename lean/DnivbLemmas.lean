/-
  DnivbLemmas.lean
  Formalized mathematical lemmas for the DNIVB Dysautonomia Research Draft.
  Toolchain: Lean 4 (v4.14.0), zero external dependencies, zero `sorry`, zero custom global axioms.

  STRICT EPISTEMIC SCOPE:
  This file formally verifies ONLY the algebraic and boundary-inequality mathematical lemmas
  stated below, parametrically over the custom OrderedFieldInterface R defined here.
  This standalone file imports no Mathlib and provides no OrderedFieldInterface instance
  for ℝ or ℚ; compilation therefore does not instantiate these theorems at real numbers.
    1. Hill function bounds (0 ≤ z² / (K² + z²) < 1 for K > 0).
    2. M3 4D ODE boundary subtangentiality on [0, 1]⁴ (Nagumo condition) under the four
       convex capacity constraints, including the weak inequality ≤ 0 on x₁ = 1 and strict
       inequality < 0 on x₂ = 1, x₃ = 1, x₄ = 1 when bᵢ > 0.
    3. 2×2 factorial algebraic identities (marginal main effects θ_A = θ_B = δ/2 under
       null monotherapy simple effects, interaction decomposition, directional synergy).
    4. Maurer-Bretz H3-specific weight conservation under the stated sum assumptions and
       exact post-H3-rejection weights (3/8, 3/8, 1/4, 0). The arbitrary-hypothesis
       generalization is not formalized here.

  It does NOT certify biological truth of DNIVB, clinical efficacy or safety of any therapy,
  biomarker validity, or empirical/bibliographic assumptions.
-/

namespace Dnivb

/-- Minimal custom algebraic interface for these parametric proofs.
    No instance for ℝ, ℚ, or another concrete type is provided in this file. -/
class OrderedFieldInterface (R : Type) extends Add R, Sub R, Mul R, Div R, Neg R, LE R, LT R where
  zero : R
  one  : R
  add_comm   : ∀ a b : R, a + b = b + a
  add_assoc  : ∀ a b c : R, (a + b) + c = a + (b + c)
  zero_add   : ∀ a : R, zero + a = a
  add_neg    : ∀ a : R, a + (-a) = zero
  sub_eq     : ∀ a b : R, a - b = a + (-b)
  mul_comm   : ∀ a b : R, a * b = b * a
  mul_assoc  : ∀ a b c : R, (a * b) * c = a * (b * c)
  one_mul    : ∀ a : R, one * a = a
  left_distrib : ∀ a b c : R, a * (b + c) = a * b + a * c
  div_eq     : ∀ a b : R, a / b = a * (one / b)
  mul_inv    : ∀ a : R, a ≠ zero → a * (one / a) = one
  zero_lt_one : zero < one
  le_refl    : ∀ a : R, a ≤ a
  le_trans   : ∀ {a b c : R}, a ≤ b → b ≤ c → a ≤ c
  lt_of_lt_of_le : ∀ {a b c : R}, a < b → b ≤ c → a < c
  lt_of_le_of_lt : ∀ {a b c : R}, a ≤ b → b < c → a < c
  le_of_lt   : ∀ {a b : R}, a < b → a ≤ b
  lt_of_le_of_ne : ∀ {a b : R}, a ≤ b → a ≠ b → a < b
  add_le_add : ∀ {a b c d : R}, a ≤ b → c ≤ d → a + c ≤ b + d
  add_lt_add_left : ∀ {a b : R} (c : R), a < b → c + a < c + b
  mul_nonneg : ∀ {a b : R}, zero ≤ a → zero ≤ b → zero ≤ a * b
  mul_pos    : ∀ {a b : R}, zero < a → zero < b → zero < a * b
  sq_nonneg  : ∀ a : R, zero ≤ a * a
  ne_of_gt   : ∀ {a b : R}, b < a → a ≠ b

section FieldHelpers

variable {R : Type} [OrderedFieldInterface R]

local notation "𝟎" => OrderedFieldInterface.zero (R := R)
local notation "𝟏" => OrderedFieldInterface.one (R := R)
local notation "𝟐" => (OrderedFieldInterface.one (R := R) + OrderedFieldInterface.one (R := R))

theorem add_zero (a : R) : a + 𝟎 = a := by
  rw [OrderedFieldInterface.add_comm, OrderedFieldInterface.zero_add]

theorem mul_one (a : R) : a * 𝟏 = a := by
  rw [OrderedFieldInterface.mul_comm, OrderedFieldInterface.one_mul]

theorem right_distrib (a b c : R) : (a + b) * c = a * c + b * c := by
  rw [OrderedFieldInterface.mul_comm, OrderedFieldInterface.left_distrib,
      OrderedFieldInterface.mul_comm c a, OrderedFieldInterface.mul_comm c b]

theorem neg_add (a : R) : (-a) + a = 𝟎 := by
  rw [OrderedFieldInterface.add_comm, OrderedFieldInterface.add_neg]

theorem add_neg_cancel_right (a b : R) : (a + b) + (-b) = a := by
  rw [OrderedFieldInterface.add_assoc, OrderedFieldInterface.add_neg, add_zero]

theorem mul_zero (a : R) : a * 𝟎 = 𝟎 := by
  have h1 : a * 𝟎 + a * 𝟎 = a * 𝟎 := by
    rw [← OrderedFieldInterface.left_distrib, OrderedFieldInterface.zero_add]
  have h2 := congrArg (fun t => t + (-(a * 𝟎))) h1
  dsimp only at h2
  rw [add_neg_cancel_right, OrderedFieldInterface.add_neg] at h2
  exact h2

theorem zero_mul (a : R) : 𝟎 * a = 𝟎 := by
  rw [OrderedFieldInterface.mul_comm, mul_zero]

theorem neg_mul (a b : R) : (-a) * b = -(a * b) := by
  have h1 : a * b + (-a) * b = 𝟎 := by
    rw [← right_distrib, OrderedFieldInterface.add_neg, zero_mul]
  have h2 := congrArg (fun t => (-(a * b)) + t) h1
  dsimp only at h2
  rw [← OrderedFieldInterface.add_assoc, neg_add, OrderedFieldInterface.zero_add, add_zero] at h2
  exact h2

theorem mul_neg (a b : R) : a * (-b) = -(a * b) := by
  rw [OrderedFieldInterface.mul_comm, neg_mul, OrderedFieldInterface.mul_comm]

theorem neg_add_distrib (a b : R) : -(a + b) = (-a) + (-b) := by
  have h1 : (a + b) + ((-a) + (-b)) = 𝟎 := by
    calc (a + b) + ((-a) + (-b))
        = (a + (-a)) + (b + (-b)) := by
            rw [OrderedFieldInterface.add_assoc, ← OrderedFieldInterface.add_assoc b (-a),
                OrderedFieldInterface.add_comm b (-a), OrderedFieldInterface.add_assoc (-a) b,
                ← OrderedFieldInterface.add_assoc]
      _ = 𝟎 + 𝟎 := by rw [OrderedFieldInterface.add_neg, OrderedFieldInterface.add_neg]
      _ = 𝟎 := OrderedFieldInterface.zero_add 𝟎
  have h2 := congrArg (fun t => (-(a + b)) + t) h1
  dsimp only at h2
  rw [← OrderedFieldInterface.add_assoc, neg_add, OrderedFieldInterface.zero_add, add_zero] at h2
  exact h2.symm

theorem add_le_add_left {a b : R} (h : a ≤ b) (c : R) : c + a ≤ c + b :=
  OrderedFieldInterface.add_le_add (OrderedFieldInterface.le_refl c) h

theorem add_le_add_right {a b : R} (h : a ≤ b) (c : R) : a + c ≤ b + c :=
  OrderedFieldInterface.add_le_add h (OrderedFieldInterface.le_refl c)

theorem add_lt_add_right {a b : R} (h : a < b) (c : R) : a + c < b + c := by
  rw [OrderedFieldInterface.add_comm a c, OrderedFieldInterface.add_comm b c]
  exact OrderedFieldInterface.add_lt_add_left c h

theorem add_nonneg {a b : R} (ha : 𝟎 ≤ a) (hb : 𝟎 ≤ b) : 𝟎 ≤ a + b := by
  have h := OrderedFieldInterface.add_le_add ha hb
  rw [OrderedFieldInterface.zero_add] at h
  exact h

theorem sub_nonpos_of_le {a b : R} (h : a ≤ b) : a - b ≤ 𝟎 := by
  rw [OrderedFieldInterface.sub_eq]
  have h1 := add_le_add_right h (-b)
  rw [OrderedFieldInterface.add_neg] at h1
  exact h1

theorem sub_neg_of_lt {a b : R} (h : a < b) : a - b < 𝟎 := by
  rw [OrderedFieldInterface.sub_eq]
  have h1 := add_lt_add_right h (-b)
  rw [OrderedFieldInterface.add_neg] at h1
  exact h1

theorem sub_nonneg_of_le {a b : R} (h : b ≤ a) : 𝟎 ≤ a - b := by
  rw [OrderedFieldInterface.sub_eq]
  have h1 := add_le_add_right h (-b)
  rw [OrderedFieldInterface.add_neg] at h1
  exact h1

theorem mul_le_mul_of_nonneg_left {a b c : R} (h : a ≤ b) (hc : 𝟎 ≤ c) : c * a ≤ c * b := by
  have h1 : 𝟎 ≤ c * (b - a) := OrderedFieldInterface.mul_nonneg hc (sub_nonneg_of_le h)
  rw [OrderedFieldInterface.sub_eq, OrderedFieldInterface.left_distrib, mul_neg] at h1
  have h2 := add_le_add_right h1 (c * a)
  rw [OrderedFieldInterface.zero_add, OrderedFieldInterface.add_assoc, neg_add, add_zero] at h2
  exact h2

theorem mul_lt_mul_of_pos_left {a b c : R} (h : a < b) (hc : 𝟎 < c) : c * a < c * b := by
  have hba : 𝟎 < b - a := by
    rw [OrderedFieldInterface.sub_eq]
    have h0 := add_lt_add_right h (-a)
    rw [OrderedFieldInterface.add_neg] at h0
    exact h0
  have h1 : 𝟎 < c * (b - a) := OrderedFieldInterface.mul_pos hc hba
  rw [OrderedFieldInterface.sub_eq, OrderedFieldInterface.left_distrib, mul_neg] at h1
  have h2 := add_lt_add_right h1 (c * a)
  rw [OrderedFieldInterface.zero_add, OrderedFieldInterface.add_assoc, neg_add, add_zero] at h2
  exact h2

theorem inv_pos {a : R} (ha : 𝟎 < a) : 𝟎 < 𝟏 / a := by
  have hne : a ≠ 𝟎 := OrderedFieldInterface.ne_of_gt ha
  have hsq : 𝟎 ≤ (𝟏 / a) * (𝟏 / a) := OrderedFieldInterface.sq_nonneg (𝟏 / a)
  have heq : 𝟏 / a = a * ((𝟏 / a) * (𝟏 / a)) := by
    rw [← OrderedFieldInterface.mul_assoc, OrderedFieldInterface.mul_inv a hne, OrderedFieldInterface.one_mul]
  have hnonneg : 𝟎 ≤ 𝟏 / a := by
    rw [heq]
    exact OrderedFieldInterface.mul_nonneg (OrderedFieldInterface.le_of_lt ha) hsq
  have hinv_ne : 𝟎 ≠ 𝟏 / a := by
    intro hzero
    have h1 := OrderedFieldInterface.mul_inv a hne
    rw [← hzero, mul_zero] at h1
    exact OrderedFieldInterface.ne_of_gt (OrderedFieldInterface.zero_lt_one (R := R)) h1.symm
  exact OrderedFieldInterface.lt_of_le_of_ne hnonneg hinv_ne

theorem two_pos : (𝟎 : R) < 𝟐 := by
  have h1 : (𝟎 : R) < 𝟏 := OrderedFieldInterface.zero_lt_one
  have h2 : (𝟏 : R) < 𝟏 + 𝟏 := by
    have h := OrderedFieldInterface.add_lt_add_left 𝟏 h1
    rw [add_zero] at h
    exact h
  exact OrderedFieldInterface.lt_of_lt_of_le h1 (OrderedFieldInterface.le_of_lt h2)

theorem div_self_eq_one {a : R} (ha : a ≠ 𝟎) : a / a = 𝟏 := by
  rw [OrderedFieldInterface.div_eq, OrderedFieldInterface.mul_inv a ha]

/-!
================================================================================
SECTION 1: Hill Function Bounds (0 ≤ z² / (K² + z²) < 1 for K > 0)
================================================================================
-/

/-- Quadratic Hill function H₂(z, K) = z² / (K² + z²). -/
def hill2 (z K : R) : R := (z * z) / (K * K + z * z)

theorem hill2_denom_pos {K : R} (hK : 𝟎 < K) (z : R) : 𝟎 < K * K + z * z := by
  have hK2 : 𝟎 < K * K := OrderedFieldInterface.mul_pos hK hK
  have hz2 : 𝟎 ≤ z * z := OrderedFieldInterface.sq_nonneg z
  have h := add_le_add_left hz2 (K * K)
  rw [add_zero] at h
  exact OrderedFieldInterface.lt_of_lt_of_le hK2 h

/-- Lemma 1a: For K > 0 and any z, 0 ≤ z² / (K² + z²). -/
theorem hill2_nonneg {K : R} (hK : 𝟎 < K) (z : R) : 𝟎 ≤ hill2 z K := by
  unfold hill2
  rw [OrderedFieldInterface.div_eq]
  have hden : 𝟎 < K * K + z * z := hill2_denom_pos hK z
  exact OrderedFieldInterface.mul_nonneg (OrderedFieldInterface.sq_nonneg z) (OrderedFieldInterface.le_of_lt (inv_pos hden))

/-- Lemma 1b: For K > 0 and any z, z² / (K² + z²) < 1. -/
theorem hill2_lt_one {K : R} (hK : 𝟎 < K) (z : R) : hill2 z K < 𝟏 := by
  unfold hill2
  have hK2 : 𝟎 < K * K := OrderedFieldInterface.mul_pos hK hK
  have hden : 𝟎 < K * K + z * z := hill2_denom_pos hK z
  have hinv : 𝟎 < 𝟏 / (K * K + z * z) := inv_pos hden
  have hlt : z * z < K * K + z * z := by
    have h := add_lt_add_right hK2 (z * z)
    rw [OrderedFieldInterface.zero_add] at h
    exact h
  have hmul := mul_lt_mul_of_pos_left hlt hinv
  rw [OrderedFieldInterface.mul_comm (𝟏 / (K * K + z * z)) (z * z),
      OrderedFieldInterface.mul_comm (𝟏 / (K * K + z * z)) (K * K + z * z),
      OrderedFieldInterface.mul_inv (K * K + z * z) (OrderedFieldInterface.ne_of_gt hden),
      ← OrderedFieldInterface.div_eq] at hmul
  exact hmul

/-!
================================================================================
SECTION 2: M3 4D ODE Boundary Subtangentiality on [0, 1]⁴ (Nagumo Condition)
================================================================================
-/

/-- Scaled vector field components τᵢ · dxᵢ/dt for the 4D model M3. -/
def m3_f1 (c10 w13 w14 T u1 x1 x3 x4 : R) : R :=
  c10 * T + w13 * x3 + w14 * x4 - (𝟏 + u1) * x1

def m3_f2 (b2 w23 K2 u2 x1 x2 x3 : R) : R :=
  b2 * hill2 x1 K2 + w23 * x3 - (𝟏 + u2) * x2

def m3_f3 (b3 w32 K3 eta S x1 x2 x3 : R) : R :=
  b3 * hill2 (x1 + eta * S) K3 + w32 * x2 - x3

def m3_f4 (c40 b4 K4 T u4 x2 x4 : R) : R :=
  c40 * T + b4 * hill2 x2 K4 - (𝟏 + u4) * x4

-- Lower faces xᵢ = 0 (all ≥ 0)

theorem m3_f1_lower_nonneg {c10 w13 w14 T u1 x3 x4 : R}
    (hc10 : 𝟎 ≤ c10) (hw13 : 𝟎 ≤ w13) (hw14 : 𝟎 ≤ w14)
    (hT : 𝟎 ≤ T) (hx3 : 𝟎 ≤ x3) (hx4 : 𝟎 ≤ x4) :
    𝟎 ≤ m3_f1 c10 w13 w14 T u1 𝟎 x3 x4 := by
  unfold m3_f1
  rw [mul_zero, OrderedFieldInterface.sub_eq]
  have hneg0 : -(𝟎 : R) = 𝟎 := by
    have h := OrderedFieldInterface.zero_add (-(𝟎 : R))
    rw [OrderedFieldInterface.add_neg] at h
    exact h.symm
  rw [hneg0, add_zero]
  exact add_nonneg (add_nonneg (OrderedFieldInterface.mul_nonneg hc10 hT)
                               (OrderedFieldInterface.mul_nonneg hw13 hx3))
                   (OrderedFieldInterface.mul_nonneg hw14 hx4)

theorem m3_f2_lower_nonneg {b2 w23 K2 u2 x1 x3 : R}
    (hb2 : 𝟎 ≤ b2) (hw23 : 𝟎 ≤ w23) (hK2 : 𝟎 < K2) (hx3 : 𝟎 ≤ x3) :
    𝟎 ≤ m3_f2 b2 w23 K2 u2 x1 𝟎 x3 := by
  unfold m3_f2
  rw [mul_zero, OrderedFieldInterface.sub_eq]
  have hneg0 : -(𝟎 : R) = 𝟎 := by
    have h := OrderedFieldInterface.zero_add (-(𝟎 : R))
    rw [OrderedFieldInterface.add_neg] at h
    exact h.symm
  rw [hneg0, add_zero]
  exact add_nonneg (OrderedFieldInterface.mul_nonneg hb2 (hill2_nonneg hK2 x1))
                   (OrderedFieldInterface.mul_nonneg hw23 hx3)

theorem m3_f3_lower_nonneg {b3 w32 K3 eta S x1 x2 : R}
    (hb3 : 𝟎 ≤ b3) (hw32 : 𝟎 ≤ w32) (hK3 : 𝟎 < K3) (hx2 : 𝟎 ≤ x2) :
    𝟎 ≤ m3_f3 b3 w32 K3 eta S x1 x2 𝟎 := by
  unfold m3_f3
  rw [OrderedFieldInterface.sub_eq]
  have hneg0 : -(𝟎 : R) = 𝟎 := by
    have h := OrderedFieldInterface.zero_add (-(𝟎 : R))
    rw [OrderedFieldInterface.add_neg] at h
    exact h.symm
  rw [hneg0, add_zero]
  exact add_nonneg (OrderedFieldInterface.mul_nonneg hb3 (hill2_nonneg hK3 (x1 + eta * S)))
                   (OrderedFieldInterface.mul_nonneg hw32 hx2)

theorem m3_f4_lower_nonneg {c40 b4 K4 T u4 x2 : R}
    (hc40 : 𝟎 ≤ c40) (hb4 : 𝟎 ≤ b4) (hK4 : 𝟎 < K4) (hT : 𝟎 ≤ T) :
    𝟎 ≤ m3_f4 c40 b4 K4 T u4 x2 𝟎 := by
  unfold m3_f4
  rw [mul_zero, OrderedFieldInterface.sub_eq]
  have hneg0 : -(𝟎 : R) = 𝟎 := by
    have h := OrderedFieldInterface.zero_add (-(𝟎 : R))
    rw [OrderedFieldInterface.add_neg] at h
    exact h.symm
  rw [hneg0, add_zero]
  exact add_nonneg (OrderedFieldInterface.mul_nonneg hc40 hT)
                   (OrderedFieldInterface.mul_nonneg hb4 (hill2_nonneg hK4 x2))

-- Upper face x₁ = 1 (weak inequality ≤ 0; tangency possible when saturated)

theorem m3_f1_upper_nonpos {c10 w13 w14 T u1 x3 x4 : R}
    (hc10 : 𝟎 ≤ c10) (hw13 : 𝟎 ≤ w13) (hw14 : 𝟎 ≤ w14)
    (hT1 : T ≤ 𝟏) (hx3 : x3 ≤ 𝟏) (hx4 : x4 ≤ 𝟏) (hu1 : 𝟎 ≤ u1)
    (hcap : c10 + w13 + w14 ≤ 𝟏) :
    m3_f1 c10 w13 w14 T u1 𝟏 x3 x4 ≤ 𝟎 := by
  unfold m3_f1
  rw [mul_one]
  have h1 : c10 * T ≤ c10 := by
    have h := mul_le_mul_of_nonneg_left hT1 hc10; rw [mul_one] at h; exact h
  have h2 : w13 * x3 ≤ w13 := by
    have h := mul_le_mul_of_nonneg_left hx3 hw13; rw [mul_one] at h; exact h
  have h3 : w14 * x4 ≤ w14 := by
    have h := mul_le_mul_of_nonneg_left hx4 hw14; rw [mul_one] at h; exact h
  have hsum : c10 * T + w13 * x3 + w14 * x4 ≤ 𝟏 :=
    OrderedFieldInterface.le_trans (OrderedFieldInterface.add_le_add (OrderedFieldInterface.add_le_add h1 h2) h3) hcap
  have h1u : 𝟏 ≤ 𝟏 + u1 := by
    have h := add_le_add_left hu1 𝟏; rw [add_zero] at h; exact h
  exact sub_nonpos_of_le (OrderedFieldInterface.le_trans hsum h1u)

-- Upper faces x₂ = 1, x₃ = 1, x₄ = 1 (strictly < 0 when bᵢ > 0)

theorem m3_f2_upper_neg {b2 w23 K2 u2 x1 x3 : R}
    (hb2 : 𝟎 < b2) (hw23 : 𝟎 ≤ w23) (hK2 : 𝟎 < K2)
    (hx3 : x3 ≤ 𝟏) (hu2 : 𝟎 ≤ u2) (hcap : b2 + w23 ≤ 𝟏) :
    m3_f2 b2 w23 K2 u2 x1 𝟏 x3 < 𝟎 := by
  unfold m3_f2
  rw [mul_one]
  have h1 : b2 * hill2 x1 K2 < b2 := by
    have h := mul_lt_mul_of_pos_left (hill2_lt_one hK2 x1) hb2; rw [mul_one] at h; exact h
  have h2 : w23 * x3 ≤ w23 := by
    have h := mul_le_mul_of_nonneg_left hx3 hw23; rw [mul_one] at h; exact h
  have hlt1 : b2 * hill2 x1 K2 + w23 * x3 < b2 + w23 :=
    OrderedFieldInterface.lt_of_le_of_lt (add_le_add_left h2 (b2 * hill2 x1 K2)) (add_lt_add_right h1 w23)
  have h1u : 𝟏 ≤ 𝟏 + u2 := by
    have h := add_le_add_left hu2 𝟏; rw [add_zero] at h; exact h
  exact sub_neg_of_lt (OrderedFieldInterface.lt_of_lt_of_le hlt1 (OrderedFieldInterface.le_trans hcap h1u))

theorem m3_f3_upper_neg {b3 w32 K3 eta S x1 x2 : R}
    (hb3 : 𝟎 < b3) (hw32 : 𝟎 ≤ w32) (hK3 : 𝟎 < K3)
    (hx2 : x2 ≤ 𝟏) (hcap : b3 + w32 ≤ 𝟏) :
    m3_f3 b3 w32 K3 eta S x1 x2 𝟏 < 𝟎 := by
  unfold m3_f3
  have h1 : b3 * hill2 (x1 + eta * S) K3 < b3 := by
    have h := mul_lt_mul_of_pos_left (hill2_lt_one hK3 (x1 + eta * S)) hb3; rw [mul_one] at h; exact h
  have h2 : w32 * x2 ≤ w32 := by
    have h := mul_le_mul_of_nonneg_left hx2 hw32; rw [mul_one] at h; exact h
  have hlt1 : b3 * hill2 (x1 + eta * S) K3 + w32 * x2 < b3 + w32 :=
    OrderedFieldInterface.lt_of_le_of_lt (add_le_add_left h2 (b3 * hill2 (x1 + eta * S) K3)) (add_lt_add_right h1 w32)
  exact sub_neg_of_lt (OrderedFieldInterface.lt_of_lt_of_le hlt1 hcap)

theorem m3_f4_upper_neg {c40 b4 K4 T u4 x2 : R}
    (hc40 : 𝟎 ≤ c40) (hb4 : 𝟎 < b4) (hK4 : 𝟎 < K4)
    (hT1 : T ≤ 𝟏) (hu4 : 𝟎 ≤ u4) (hcap : c40 + b4 ≤ 𝟏) :
    m3_f4 c40 b4 K4 T u4 x2 𝟏 < 𝟎 := by
  unfold m3_f4
  rw [mul_one]
  have h1 : c40 * T ≤ c40 := by
    have h := mul_le_mul_of_nonneg_left hT1 hc40; rw [mul_one] at h; exact h
  have h2 : b4 * hill2 x2 K4 < b4 := by
    have h := mul_lt_mul_of_pos_left (hill2_lt_one hK4 x2) hb4; rw [mul_one] at h; exact h
  have hlt1 : c40 * T + b4 * hill2 x2 K4 < c40 + b4 :=
    OrderedFieldInterface.lt_of_le_of_lt (add_le_add_right h1 (b4 * hill2 x2 K4))
                                (OrderedFieldInterface.add_lt_add_left c40 h2)
  have h1u : 𝟏 ≤ 𝟏 + u4 := by
    have h := add_le_add_left hu4 𝟏; rw [add_zero] at h; exact h
  exact sub_neg_of_lt (OrderedFieldInterface.lt_of_lt_of_le hlt1 (OrderedFieldInterface.le_trans hcap h1u))

/-!
================================================================================
SECTION 3: 2×2 Factorial Algebraic Identities & Directional Synergy
================================================================================
-/

/-- Marginal main effect of Factor A: θ_A = ((μ_A0 - μ_00) + (μ_AB - μ_0B)) / 2. -/
def thetaA (mu00 muA0 mu0B muAB : R) : R := ((muA0 - mu00) + (muAB - mu0B)) / 𝟐

/-- Marginal main effect of Factor B: θ_B = ((μ_0B - μ_00) + (μ_AB - μ_A0)) / 2. -/
def thetaB (mu00 muA0 mu0B muAB : R) : R := ((mu0B - mu00) + (muAB - muA0)) / 𝟐

/-- Factorial interaction: θ_int = (μ_AB - μ_A0) - (μ_0B - μ_00). -/
def thetaInt (mu00 muA0 mu0B muAB : R) : R := (muAB - muA0) - (mu0B - mu00)

/-- Lemma 3a: When both monotherapy simple effects are null (μ_A0 = μ_00, μ_0B = μ_00),
    the marginal main effects equal δ/2 (NOT zero) where δ = μ_AB - μ_00, and θ_int = δ. -/
theorem factorial_null_monotherapies (mu00 muAB : R) :
    thetaA mu00 mu00 mu00 muAB = (muAB - mu00) / 𝟐 ∧
    thetaB mu00 mu00 mu00 muAB = (muAB - mu00) / 𝟐 ∧
    thetaInt mu00 mu00 mu00 muAB = muAB - mu00 := by
  have hself : mu00 - mu00 = 𝟎 := by rw [OrderedFieldInterface.sub_eq, OrderedFieldInterface.add_neg]
  have hneg0 : -(𝟎 : R) = 𝟎 := by
    have h := OrderedFieldInterface.zero_add (-(𝟎 : R)); rw [OrderedFieldInterface.add_neg] at h; exact h.symm
  refine ⟨?_, ?_, ?_⟩
  · unfold thetaA; rw [hself, OrderedFieldInterface.zero_add]
  · unfold thetaB; rw [hself, OrderedFieldInterface.zero_add]
  · unfold thetaInt; rw [hself, OrderedFieldInterface.sub_eq, hneg0, add_zero]

/-- Lemma 3b: Exact interaction decomposition θ_int = (μ_AB - μ_00) - ((μ_A0 - μ_00) + (μ_0B - μ_00)). -/
theorem factorial_interaction_decomposition (mu00 muA0 mu0B muAB : R) :
    thetaInt mu00 muA0 mu0B muAB = (muAB - mu00) - ((muA0 - mu00) + (mu0B - mu00)) := by
  unfold thetaInt
  rw [OrderedFieldInterface.sub_eq, OrderedFieldInterface.sub_eq, OrderedFieldInterface.sub_eq,
      OrderedFieldInterface.sub_eq, OrderedFieldInterface.sub_eq, OrderedFieldInterface.sub_eq]
  rw [neg_add_distrib, neg_add_distrib, neg_add_distrib, neg_add_distrib]
  have hnegneg : -(-mu00) = mu00 := by
    have h1 := OrderedFieldInterface.add_neg (-mu00)
    have h2 := congrArg (fun t => mu00 + t) h1
    dsimp only at h2
    rw [← OrderedFieldInterface.add_assoc, OrderedFieldInterface.add_neg, OrderedFieldInterface.zero_add, add_zero] at h2
    exact h2
  rw [hnegneg]
  -- Simplify RHS: (muAB + (-mu00)) + (((-muA0) + mu00) + ((-mu0B) + mu00))
  -- Cancel (-mu00) + mu00 = 0
  calc (muAB + (-muA0)) + ((-mu0B) + mu00)
      = (muAB + (-muA0)) + (𝟎 + ((-mu0B) + mu00)) := by rw [OrderedFieldInterface.zero_add]
    _ = (muAB + (-muA0)) + (((-mu00) + mu00) + ((-mu0B) + mu00)) := by rw [neg_add]
    _ = (muAB + (-mu00)) + (((-muA0) + mu00) + ((-mu0B) + mu00)) := by
          rw [OrderedFieldInterface.add_assoc muAB (-muA0),
              OrderedFieldInterface.add_assoc muAB (-mu00),
              ← OrderedFieldInterface.add_assoc (-muA0) ((-mu00) + mu00),
              ← OrderedFieldInterface.add_assoc (-muA0) (-mu00) mu00,
              OrderedFieldInterface.add_comm (-muA0) (-mu00),
              OrderedFieldInterface.add_assoc (-mu00) (-muA0) mu00,
              OrderedFieldInterface.add_assoc (-mu00) ((-muA0) + mu00)]

/-- Lemma 3c: Under negative-is-better coding (ΔY < 0 = improvement),
    θ_int < 0 implies strict superadditivity μ_AB - μ_00 < δ_A0 + δ_0B. -/
theorem factorial_synergy_superadditivity {mu00 muA0 mu0B muAB : R}
    (h : thetaInt mu00 muA0 mu0B muAB < 𝟎) :
    muAB - mu00 < (muA0 - mu00) + (mu0B - mu00) := by
  rw [factorial_interaction_decomposition, OrderedFieldInterface.sub_eq] at h
  have h1 := add_lt_add_right h ((muA0 - mu00) + (mu0B - mu00))
  rw [OrderedFieldInterface.add_assoc, neg_add, add_zero, OrderedFieldInterface.zero_add] at h1
  exact h1

/-!
================================================================================
SECTION 4: Maurer-Bretz Graphical Procedure Weight Conservation
================================================================================
-/

/-- Lemma 4a (H3-specific conservation): For 5 hypotheses with active weights summing to 1,
    if node 3 is rejected with outgoing transition weights g31 + g32 + g34 + g35 = 1,
    the updated weights w'_j = w_j + w_3 * g_{3j} (j ≠ 3) still sum to 1.
    This theorem does not formalize rejection of an arbitrary hypothesis. -/
theorem maurer_bretz_reject3_preserves_sum
    {w1 w2 w3 w4 w5 g31 g32 g34 g35 : R}
    (hw : w1 + w2 + w3 + w4 + w5 = 𝟏)
    (hg : g31 + g32 + g34 + g35 = 𝟏) :
    (w1 + w3 * g31) + (w2 + w3 * g32) + (w4 + w3 * g34) + (w5 + w3 * g35) = 𝟏 := by
  calc (w1 + w3 * g31) + (w2 + w3 * g32) + (w4 + w3 * g34) + (w5 + w3 * g35)
      = (w1 + w2 + w4 + w5) + (w3 * g31 + w3 * g32 + w3 * g34 + w3 * g35) := by
          -- Reassociate and commute the 8 summands cleanly
          rw [OrderedFieldInterface.add_assoc w1 (w3 * g31),
              ← OrderedFieldInterface.add_assoc (w3 * g31) w2 (w3 * g32),
              OrderedFieldInterface.add_comm (w3 * g31) w2,
              OrderedFieldInterface.add_assoc w2 (w3 * g31) (w3 * g32),
              ← OrderedFieldInterface.add_assoc w1 w2 (w3 * g31 + w3 * g32)]
          rw [OrderedFieldInterface.add_assoc (w1 + w2) (w3 * g31 + w3 * g32) (w4 + w3 * g34),
              ← OrderedFieldInterface.add_assoc (w3 * g31 + w3 * g32) w4 (w3 * g34),
              OrderedFieldInterface.add_comm (w3 * g31 + w3 * g32) w4,
              OrderedFieldInterface.add_assoc w4 (w3 * g31 + w3 * g32) (w3 * g34),
              ← OrderedFieldInterface.add_assoc (w1 + w2) w4 ((w3 * g31 + w3 * g32) + w3 * g34)]
          rw [OrderedFieldInterface.add_assoc (w1 + w2 + w4) ((w3 * g31 + w3 * g32) + w3 * g34) (w5 + w3 * g35),
              ← OrderedFieldInterface.add_assoc ((w3 * g31 + w3 * g32) + w3 * g34) w5 (w3 * g35),
              OrderedFieldInterface.add_comm ((w3 * g31 + w3 * g32) + w3 * g34) w5,
              OrderedFieldInterface.add_assoc w5 ((w3 * g31 + w3 * g32) + w3 * g34) (w3 * g35),
              ← OrderedFieldInterface.add_assoc (w1 + w2 + w4) w5 (((w3 * g31 + w3 * g32) + w3 * g34) + w3 * g35)]
    _ = (w1 + w2 + w4 + w5) + w3 * (g31 + g32 + g34 + g35) := by
          rw [← OrderedFieldInterface.left_distrib, ← OrderedFieldInterface.left_distrib, ← OrderedFieldInterface.left_distrib]
    _ = (w1 + w2 + w4 + w5) + w3 := by rw [hg, mul_one]
    _ = w1 + w2 + w3 + w4 + w5 := by
          rw [OrderedFieldInterface.add_assoc (w1 + w2) w4 w5,
              OrderedFieldInterface.add_assoc (w1 + w2) (w4 + w5) w3,
              OrderedFieldInterface.add_comm (w4 + w5) w3,
              ← OrderedFieldInterface.add_assoc (w1 + w2) w3 (w4 + w5),
              ← OrderedFieldInterface.add_assoc (w1 + w2 + w3) w4 w5]
    _ = 𝟏 := hw

/-- Lemma 4b (Exact Stage 2 weights): Under initial weights (1/4, 1/4, 1/2, 0, 0) and
    row 3 transition weights (1/4, 1/4, 1/2, 0), rejecting H3 yields exact weights
    (3/8, 3/8, 1/4, 0) summing to 1. Verified over exact integers scaled by 8: 3 + 3 + 2 + 0 = 8. -/
theorem maurer_bretz_stage2_H3_update_exact :
    let w1 := 2; let w2 := 2; let w3 := 4; let w4 := 0; let w5 := 0 -- eighths (sum = 8)
    let w1' := w1 + w3 * 1 / 4  -- 2 + 1 = 3 eighths (3/8)
    let w2' := w2 + w3 * 1 / 4  -- 2 + 1 = 3 eighths (3/8)
    let w4' := w4 + w3 * 2 / 4  -- 0 + 2 = 2 eighths (1/4)
    let w5' := w5 + w3 * 0 / 4  -- 0
    w1 + w2 + w3 + w4 + w5 = 8 ∧
    w1' = 3 ∧ w2' = 3 ∧ w4' = 2 ∧ w5' = 0 ∧
    w1' + w2' + w4' + w5' = 8 := by
  decide

end FieldHelpers
end Dnivb
