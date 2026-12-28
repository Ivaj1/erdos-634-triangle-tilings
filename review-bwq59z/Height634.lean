import Std

/-!
Erdős 634. Ivaj. Arithmetic checks for the direction note.
Lean 4.12.0, standard library only. No tactic invoking native compilation.
Each external hypothesis below is visible in the theorem's type.
-/

namespace Height634

def total : List Nat → Nat
  | [] => 0
  | x :: xs => x + total xs

/-- Given pairwise disjoint paid parts, their list of populations bounds their number. -/
theorem paid (b : Nat) (xs : List Nat) (hl : ∀ x ∈ xs, 2*b ≤ x) :
    2*b * xs.length ≤ total xs := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    have h := hl x (by simp)
    have ht := ih (by intro y hy; exact hl y (by simp [hy]))
    simp only [List.length_cons, total, Nat.mul_succ]
    omega

/-- The local hull merge. Assumes the selected intervals meet the indicated gaps. -/
theorem merge (s left right child : Nat)
    (hc : s - 1 + (left+2)/3 + (right+2)/3 ≤ child) :
    1 + (3*(s-1)+left+right+2)/3 ≤ child+1 := by omega

/-- Counting the internal and external gaps in a single interval. -/
theorem gapCapacity (len gaps : Nat) (h : 3*(gaps-1) ≤ len+1) :
    gaps ≤ 1+(len+2)/3 := by omega

/-- A connected set of lower indices, then the additional three upper levels. -/
theorem indexBound (weight m span : Nat) (lo hi k : Int)
    (hm : 0 < m) (hmw : m ≤ weight)
    (hspan : span ≤ 3*(weight-m)+3*(m-1))
    (hwidth : hi-lo ≤ (span : Int)+3)
    (hneg : lo ≤ -3) (hpos : 3 ≤ hi) (hk : lo ≤ k ∧ k ≤ hi) :
    -((3*weight-3 : Nat) : Int) ≤ k ∧ k ≤ ((3*weight-3 : Nat) : Int) := by
  omega

/-- The narrow endpoint 16/25 satisfies 12 e² < 5 f², with integral arithmetic. -/
theorem narrow (e f : Nat) (hf : 0 < f) (h : 25*e ≤ 16*f) :
    12*(e*e) < 5*(f*f) := by
  have h1 := Nat.mul_le_mul_right e h
  have h2 := Nat.mul_le_mul_right f h
  rw [Nat.mul_assoc, Nat.mul_assoc, Nat.mul_comm f e] at h1
  rw [Nat.mul_assoc, Nat.mul_assoc] at h2
  have h3 := Nat.mul_pos hf hf
  omega

/-- A nonempty part divisible by b, of size other than b, costs at least 2b. -/
theorem secondMultiple (b n : Nat) (hn : 0 < n) (hd : b ∣ n) (hne : n ≠ b) :
    2*b ≤ n := by
  obtain ⟨u, hu⟩ := hd
  have h0 : u ≠ 0 := by
    intro h
    simp [h] at hu
    omega
  have h1 : u ≠ 1 := by
    intro h
    simp [h] at hu
    omega
  have h2 : 2 ≤ u := by omega
  have := Nat.mul_le_mul_left b h2
  omega

/-- In the parity step a nonzero even b cannot divide f² b twice for odd f². -/
theorem parityStep (b f2 : Nat) (hb : 0 < b) (hf : f2 % 2 = 1) :
    ¬ 2*b ∣ f2*b := by
  rintro ⟨k, hk⟩
  rw [Nat.mul_comm f2 b, Nat.mul_comm 2 b, Nat.mul_assoc] at hk
  have := Nat.eq_of_mul_eq_mul_left hb hk
  omega

/-- The projection gives n ≥ L (|J| + L - gcd(L,|J|)).
The gcd is bounded by both L and the positive current. -/
theorem currentCost (L j g n b : Nat) (hg : g ≤ j) (hb : b < L*L)
    (hn : L*(j+L-g) ≤ n) : b < n := by
  have h : L ≤ j+L-g := by omega
  have := Nat.mul_le_mul_left L h
  omega

/-- X=e², Y=f², total tiles 4*(3Y-X). Reserve a grid of Y tiles and allow
at most two exceptional units. The conclusion bounds 3*weight-3 directly. -/
theorem grid (X Y W : Nat) (h : 2*X < Y) (xs : List Nat)
    (hc : ∀ n ∈ xs, 2*(Y-X) ≤ n)
    (hr : total xs + Y ≤ 4*(3*Y-X)) (hw : W ≤ xs.length + 2) :
    3*W-3 ≤ 27 ∧ (12*X < 5*Y → 3*W-3 ≤ 24) := by
  have hp := paid (Y-X) xs hc
  constructor
  · apply Classical.byContradiction
    intro hbad
    have ht := Nat.mul_le_mul_left (2*(Y-X)) (show 9 ≤ xs.length by omega)
    omega
  · intro hs
    apply Classical.byContradiction
    intro hbad
    have ht := Nat.mul_le_mul_left (2*(Y-X)) (show 8 ≤ xs.length by omega)
    omega

/-- The grid-free route uses only one exceptional unit.
The hypothesis on the part count is the protected apex gap in the note. -/
theorem apex (X Y W : Nat) (h : 2*X < Y) (xs : List Nat)
    (hc : ∀ n ∈ xs, 2*(Y-X) ≤ n)
    (hr : total xs ≤ 4*(3*Y-X)) (hw : W ≤ xs.length + 1) :
    3*W-3 ≤ 27 ∧ (12*X < 5*Y → 3*W-3 ≤ 24) := by
  have hp := paid (Y-X) xs hc
  constructor
  · apply Classical.byContradiction
    intro hbad
    have ht := Nat.mul_le_mul_left (2*(Y-X)) (show 10 ≤ xs.length by omega)
    omega
  · intro hs
    apply Classical.byContradiction
    intro hbad
    have ht := Nat.mul_le_mul_left (2*(Y-X)) (show 9 ≤ xs.length by omega)
    omega

theorem both (X Y W : Nat) (h : 2*X < Y) (xs : List Nat)
    (hc : ∀ n ∈ xs, 2*(Y-X) ≤ n)
    (hr : total xs + Y ≤ 4*(3*Y-X)) (hw : W ≤ xs.length + 1) :
    3*W-3 ≤ 24 ∧ (12*X < 5*Y → 3*W-3 ≤ 21) := by
  have := grid X Y (W+1) h xs hc hr (by omega)
  omega

def firstSum : List (Int × Int) → Int
  | [] => 0
  | z :: zs => z.1 + firstSum zs
def secondSum : List (Int × Int) → Int
  | [] => 0
  | z :: zs => z.2 + secondSum zs

/-- Each pair is a positive denominator and its numerator after clearing a
common scale in the weighted height average. -/
theorem strictAverage (zs : List (Int × Int))
    (hs : ∀ z ∈ zs, z.1 < z.2 ∧ z.2 < 2*z.1) :
    zs ≠ [] → firstSum zs < secondSum zs ∧ secondSum zs < 2*firstSum zs := by
  induction zs with
  | nil => simp
  | cons z zs ih =>
    intro _
    have hz := hs z (by simp)
    by_cases ht : zs = []
    · subst zs
      simp [firstSum, secondSum, hz]
    · have h := ih (by intro w hw; exact hs w (by simp [hw])) ht
      simp only [firstSum, secondSum]
      omega

theorem noIntegerAverage (m : Int) (zs : List (Int × Int)) (hne : zs ≠ [])
    (hs : ∀ z ∈ zs, z.1 < z.2 ∧ z.2 < 2*z.1)
    (hm : secondSum zs = firstSum zs*m) : False := by
  obtain ⟨h₁,h₂⟩ := strictAverage zs hs hne
  have h : 0 ≤ firstSum zs := by omega
  rw [hm] at h₁ h₂
  have u := Int.lt_of_mul_lt_mul_left
    (show firstSum zs*1 < firstSum zs*m by simpa using h₁) h
  have v := Int.lt_of_mul_lt_mul_left
    (show firstSum zs*m < firstSum zs*2 by rw [Int.mul_comm _ 2]; exact h₂) h
  omega

/- Integer polynomial part of Lemma B. Coefficients are in descending order.
   The Bezout witness is explicit. Q clears only finitely many denominators. -/

theorem cancelPower (e f x y a : Int) (n : Nat)
    (hbez : x*e + y*f = 1) (hd : f ∣ a*e^n) : f ∣ a := by
  induction n with
  | zero => simpa [Int.pow_zero] using hd
  | succ n ih =>
    apply ih
    rw [Int.pow_succ, ← Int.mul_assoc] at hd
    obtain ⟨k,hk⟩ := hd
    refine ⟨x*k + y*(a*e^n), ?_⟩
    calc
      a*e^n = (a*e^n)*(x*e + y*f) := by rw [hbez, Int.mul_one]
      _ = x*(a*e^n*e) + f*(y*(a*e^n)) := by
        rw [Int.mul_add]
        congr 1 <;> ac_rfl
      _ = f*(x*k + y*(a*e^n)) := by
        rw [hk, Int.mul_add]
        ac_rfl

def homogenized (e f : Int) : List Int → Int
  | [] => 0
  | a :: xs => a*e^xs.length + f*homogenized e f xs

def linearValue (t : Nat → Int) : List Int → Int
  | [] => 0
  | a :: xs => a*t xs.length + linearValue t xs

/-- A version of the integrality implication expressed entirely over integers.
    t k represents Q times the linear functional evaluated at X^k. -/
theorem integralImage (e f x y Q : Int) (t : Nat → Int) (N : Nat)
    (hf : f ≠ 0) (hbez : x*e + y*f = 1)
    (step : ∀ k, k < N → f*Q ∣ f*t (k+1) - e*t k)
    (xs : List Int) (hlen : xs.length ≤ N+1) (hz : homogenized e f xs = 0) :
    f*Q ∣ linearValue t xs := by
  induction N generalizing xs with
  | zero =>
    cases xs with
    | nil => exact ⟨0,by simp [linearValue]⟩
    | cons a xs =>
      cases xs with
      | nil =>
        simp [homogenized, Int.pow_zero] at hz
        exact ⟨0,by simp [linearValue,hz]⟩
      | cons b xs => simp at hlen
  | succ N ih =>
    cases xs with
    | nil => exact ⟨0,by simp [linearValue]⟩
    | cons a ys =>
      cases ys with
      | nil =>
        simp [homogenized, Int.pow_zero] at hz
        exact ⟨0,by simp [linearValue,hz]⟩
      | cons b xs =>
        simp only [List.length_cons] at hlen
        have hd : f ∣ a*e^(xs.length+1) := by
          refine ⟨-homogenized e f (b::xs), ?_⟩
          rw [Int.mul_neg]
          rw [homogenized, List.length_cons] at hz
          omega
        obtain ⟨q,hq⟩ := cancelPower e f x y a (xs.length+1) hbez hd
        subst a
        have hz' : homogenized e f ((b+e*q)::xs) = 0 := by
          apply Int.eq_of_mul_eq_mul_left hf
          rw [Int.mul_zero]
          calc
            _ = homogenized e f ((f*q)::b::xs) := by
              simp only [homogenized,List.length_cons,Int.pow_succ,Int.add_mul,Int.mul_add]
              have h : f*(e*q*e^xs.length) = f*q*(e^xs.length*e) := by ac_rfl
              rw [h]
              omega
            _ = 0 := hz
        have hrec := ih (by intro k hk; exact step k (by omega)) ((b+e*q)::xs)
          (by rw [List.length_cons]; omega) hz'
        have hdiff : f*Q ∣ q*(f*t (xs.length+1) - e*t xs.length) := by
          obtain ⟨v,hv⟩ := step xs.length (by omega)
          exact ⟨q*v,by rw [hv]; ac_rfl⟩
        have key : linearValue t ((f*q)::b::xs) =
            q*(f*t (xs.length+1) - e*t xs.length) + linearValue t ((b+e*q)::xs) := by
          simp only [linearValue,List.length_cons,Int.add_mul,Int.mul_sub]
          have h : f*q*t (xs.length+1) = q*(f*t (xs.length+1)) := by ac_rfl
          have h' : e*q*t xs.length = q*(e*t xs.length) := by ac_rfl
          rw [h,h']
          omega
        rw [key]
        exact Int.dvd_add hdiff hrec

/-- Combine the divisibility implication with strict separation. The certificate,
    the basis change and the two cleared sum identities are mathematical inputs. -/
theorem obstruction (e f x y Q z : Int) (t : Nat → Int) (N : Nat)
    (hf : f ≠ 0) (hbez : x*e + y*f = 1)
    (step : ∀ k, k < N → f*Q ∣ f*t (k+1) - e*t k)
    (xs : List Int) (hlen : xs.length ≤ N+1) (hz : homogenized e f xs = 0)
    (ps : List (Int × Int)) (hne : ps ≠ [])
    (hs : ∀ p ∈ ps, p.1 < p.2 ∧ p.2 < 2*p.1)
    (hden : firstSum ps = f*Q)
    (hnum : secondSum ps = linearValue t xs - (f*Q)*z) : False := by
  obtain ⟨k,hk⟩ := integralImage e f x y Q t N hf hbez step xs hlen hz
  apply noIntegerAverage (k-z) ps hne hs
  rw [hden,hnum,hk,Int.mul_sub]

/-- The base depth 2b/f cannot be an integer when f > 2. -/
theorem nonintegralBase (e f u v : Int) (h : 2 < f) (hbez : u*e+v*f = 1) :
    ¬ f ∣ 2*(f*f-e*e) := by
  intro bad
  have he : f ∣ 2*e^2 := by
    have hff : f ∣ 2*(f*f) := ⟨2*f,by ac_rfl⟩
    have hd := Int.dvd_sub hff bad
    rw [Int.mul_sub, show 2*(f*f) - (2*(f*f)-2*(e*e)) = 2*(e*e) by omega] at hd
    simpa only [Int.pow_succ, Int.pow_zero, Int.one_mul] using hd
  obtain ⟨w, hw⟩ := cancelPower e f u v 2 2 hbez he
  by_cases hw' : 0 < w
  · have := Int.mul_le_mul_of_nonneg_left (show 1 ≤ w by omega) (show 0 ≤ f by omega)
    rw [Int.mul_one] at this
    omega
  · have := Int.mul_le_mul_of_nonneg_left (show w ≤ 0 by omega) (show 0 ≤ f by omega)
    rw [Int.mul_zero] at this
    omega

/-- For k < f, a whole cover of k*c cannot contain any b side.
    All input lengths are expressed using a=e*f, b=f²-e², c=f². -/
theorem shortCover (e f u v k x y z : Int) (he : 0 < e) (hef : e < f)
    (hbez : u*e+v*f = 1) (hk : k < f) (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z)
    (h : k*(f*f) = x*(e*f) + y*(f*f-e*e) + z*(f*f)) : y = 0 := by
  have hf : 0 < f := by omega
  have hd : f ∣ y*e^2 := by
    refine ⟨x*e + y*f + z*f - k*f, ?_⟩
    rw [Int.mul_sub, Int.mul_add, Int.mul_add, Int.pow_succ, Int.pow_succ,
      Int.pow_zero, Int.one_mul]
    rw [Int.mul_sub] at h
    have h1 : f*(x*e) = x*(e*f) := by ac_rfl
    have h2 : f*(y*f) = y*(f*f) := by ac_rfl
    have h3 : f*(z*f) = z*(f*f) := by ac_rfl
    have h4 : f*(k*f) = k*(f*f) := by ac_rfl
    rw [h1,h2,h3,h4]
    omega
  obtain ⟨s, hs⟩ := cancelPower e f u v y 2 hbez hd
  by_cases hy' : 0 < y
  · have hs' : 1 ≤ s := by
      apply Classical.byContradiction
      intro hbad
      have := Int.mul_le_mul_of_nonneg_left (show s ≤ 0 by omega) (show 0 ≤ f by omega)
      rw [Int.mul_zero] at this
      omega
    have h0 : k*f = x*e + s*(f*f-e*e) + z*f := by
      apply Int.eq_of_mul_eq_mul_left (show f ≠ 0 by omega)
      rw [Int.mul_add,Int.mul_add]
      have h1 : f*(x*e) = x*(e*f) := by ac_rfl
      have h2 : f*(s*(f*f-e*e)) = y*(f*f-e*e) := by rw [hs]; ac_rfl
      have h3 : f*(z*f) = z*(f*f) := by ac_rfl
      have h4 : f*(k*f) = k*(f*f) := by ac_rfl
      rw [h1,h2,h3,h4]
      exact h
    have h1 : (x-s*e)*e = f*(k-z-s*f) := by
      rw [Int.sub_mul,Int.mul_sub,Int.mul_sub,Int.mul_comm f k,Int.mul_comm f z]
      rw [Int.mul_sub] at h0
      have h2 : f*(s*f) = s*(f*f) := by ac_rfl
      rw [h2,Int.mul_assoc s e e]
      omega
    have hd' : f ∣ (x-s*e)*e^1 := by
      rw [Int.pow_succ, Int.pow_zero, Int.one_mul]
      exact ⟨k-z-s*f,h1⟩
    obtain ⟨t,ht⟩ := cancelPower e f u v (x-s*e) 1 hbez hd'
    have hst : 1 ≤ s+t := by
      apply Classical.byContradiction
      intro hbad
      have := Int.mul_le_mul_of_nonneg_left (show t ≤ -s by omega) (show 0 ≤ f by omega)
      rw [Int.mul_neg,Int.mul_comm f s] at this
      have hw := Int.mul_lt_mul_of_pos_left hef (show 0 < s by omega)
      omega
    have ht' : t*e = k-z-s*f := by
      apply Int.eq_of_mul_eq_mul_left (show f ≠ 0 by omega)
      rw [← Int.mul_assoc, ← ht]
      exact h1
    have hi := Int.mul_le_mul_of_nonneg_right hst (show 0 ≤ e by omega)
    have hj := Int.mul_le_mul_of_nonneg_right hs' (show 0 ≤ f-e by omega)
    rw [Int.add_mul, Int.one_mul] at hi
    rw [Int.one_mul, Int.mul_sub] at hj
    omega
  · omega

private theorem mulDvd (d a x : Int) (ha : d ∣ a) : d ∣ a*x := by
  obtain ⟨k,hk⟩ := ha
  exact ⟨k*x,by rw [hk, Int.mul_assoc]⟩

/-- The three cases of one descendant in the branch balance (Part I, §4).
The hypotheses encode the unit f modulo b, the two tile closures, the
first moment in the descendant, and the physical length identity. -/
theorem branchBalance (b f e u x y A B D G : Int)
    (hbez : x*f + y*b = 1) (hu : b ∣ u*f+e) (hv : b ∣ u*e+f)
    (hfirst : b ∣ f*A+e*B) (hlen : f*D-e*G=f*A) :
    b ∣ f*A+e*B ∧ b ∣ f*B+e*(D+u*G) ∧ b ∣ f*(D+u*G)+e*u*A := by
  have hswap : b ∣ f*B+e*A := by
    have h := Int.dvd_sub (Int.dvd_add (mulDvd _ _ A hu) (mulDvd _ _ B hv))
      (mulDvd _ _ u hfirst)
    have heq : (u*f+e)*A+(u*e+f)*B-(f*A+e*B)*u = f*B+e*A := by
      rw [Int.add_mul, Int.add_mul, Int.add_mul]
      have h₁ : u*f*A=f*A*u := by ac_rfl
      have h₂ : u*e*B=e*B*u := by ac_rfl
      rw [h₁,h₂]
      omega
    rwa [heq] at h
  have hdiff : b ∣ D+u*G-A := by
    apply cancelPower f b x y _ 1 hbez
    rw [Int.pow_succ,Int.pow_zero,Int.one_mul]
    have heq : (D+u*G-A)*f = (u*f+e)*G := by
      rw [Int.sub_mul,Int.add_mul,Int.add_mul, Int.mul_comm D f,Int.mul_comm A f]
      have h₁ : u*G*f=u*f*G := by ac_rfl
      rw [h₁]
      omega
    rw [heq]
    exact mulDvd _ _ G hu
  refine ⟨hfirst, ?_, ?_⟩
  · have heq : f*B+e*(D+u*G) = f*B+e*A+(D+u*G-A)*e := by
      rw [Int.mul_comm (D+u*G-A) e,Int.mul_sub]
      omega
    rw [heq]
    exact Int.dvd_add hswap (mulDvd _ _ e hdiff)
  · have heq : f*(D+u*G)+e*u*A = (u*e+f)*A+(D+u*G-A)*f := by
      rw [Int.mul_comm (D+u*G-A) f,Int.mul_sub,Int.add_mul,Int.mul_comm e u]
      omega
    rw [heq]
    exact Int.dvd_add (mulDvd _ _ A hv) (mulDvd _ _ f hdiff)

end Height634

#print axioms Height634.grid
#print axioms Height634.apex
#print axioms Height634.both
#print axioms Height634.noIntegerAverage

#print axioms Height634.obstruction

#print axioms Height634.shortCover
#print axioms Height634.nonintegralBase

#print axioms Height634.branchBalance
