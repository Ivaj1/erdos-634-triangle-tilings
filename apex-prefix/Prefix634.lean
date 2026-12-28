import Std

/-!
Erdős 634.  Ivaj.  Arithmetic and angular checks for the apex prefix.
Lean 4.12.0, standard library.  No analytic or planar axioms are added.
The types make explicit which incidence and count identities are inputs.
-/
namespace Prefix634

/-- The unique coefficients in an alpha,beta angle are integers.
Group I uses pi = 3*alpha+2*beta, gamma = 2*alpha+beta.
Group II uses pi = 3*alpha+beta, gamma = 2*alpha. -/
def CanFill (d p q : Int) : Prop :=
  ∃ x y z : Int, 0 ≤ x ∧ 0 ≤ y ∧ 0 ≤ z ∧ x+2*z=p ∧ y+d*z=q

theorem missingCoefficient (d p q : Int) (hd : 0 ≤ d)
    (h : p < 0 ∨ q < 0) : ¬ CanFill d p q := by
  rintro ⟨x,y,z,hx,hy,hz,h₁,h₂⟩
  have := Int.mul_nonneg hd hz
  omega

theorem noTwoGamma (d : Int) (hd : 0 ≤ d) :
    ¬ CanFill d (3-2-2) (d+1-d-d) :=
  missingCoefficient d _ _ hd (by omega)

theorem initialGap (d : Int) (hd : 0 ≤ d) :
    ¬ CanFill d (3-2-2) (d+1-d) :=
  missingCoefficient d _ _ hd (by omega)

theorem alphaFan (x y z n : Nat) (ha : x+2*z=n) (hb : y+z=0) :
    x=n ∧ y=0 ∧ z=0 := by omega

theorem threeAngles (x y z : Nat) (ha : x+2*z=3) (hb : y+z=0) :
    x=3 ∧ y=0 ∧ z=0 := alphaFan x y z 3 ha hb

/-- A left-end check with a gamma in a sector of alpha+2 beta would
require an unfillable difference, in either order of the angles. -/
theorem noGammaNeighbor : ¬ CanFill 1 (1-2) (2-1) :=
  missingCoefficient 1 _ _ (by omega) (by omega)

theorem blockMeeting (d x y z : Nat) (hd : d=0 ∨ d=1)
    (ha : x+2*z=1) (hb : y+d*z=d+1) :
    x=1 ∧ y=d+1 ∧ z=0 := by
  rcases hd with rfl | rfl <;> simp at * <;> omega

theorem parityOfPairFan (p q x y z : Nat) (hp : p ≤ 1) (hq : q ≤ 1)
    (ha : x+2*z+2*p+2*q=6) (hb : y+z+2+1+1=4) :
    y=0 ∧ z=0 ∧ x=(3-2*p)+(3-2*q) := by omega

/-- An actual negation of the universal straddle condition produces
an actual supplied b-prefix and a missing straddle at its end. -/
theorem firstClamp (n : Nat) (supply straddle : Nat → Prop)
    (h : ¬ ∀ i, 1 ≤ i → i ≤ n → supply i → straddle i) :
    ∃ i, 1 ≤ i ∧ i ≤ n ∧ supply i ∧ ¬ straddle i := by
  apply Classical.byContradiction
  intro h'
  apply h
  intro i hi hin hs
  apply Classical.byContradiction
  intro hbad
  exact h' ⟨i,hi,hin,hs,hbad⟩

/-- Earlier conflict at a first bridge alignment (formula (2)). -/
theorem transfer (e u m s v u₀ m₀ k j s₀ w r v' : Nat)
    (h : u+m+s+v ≤ e) (h₁ : u₀+m₀+k+j ≤ u+s) (h₂ : u₀+m₀ < u)
    (hs : s₀ ≤ j) (hw : w ≤ m) (hr : r ≤ k) (hv : v' ≤ w+v) :
    u₀+m₀ < u+m ∧ u₀+m₀+s₀+v'+r ≤ e ∧ v'+r ≤ e := by omega

theorem stripBudget (f e u m k h i : Nat)
    (h₀ : u+m+k+h < f) (h₁ : i ≤ h) (h₂ : 2*e>f) :
    m+i ≤ f-1-u ∧ u+k < f ∧ (e ≤ k → u+m+i < e) ∧ (e ≤ m → k < e) := by
  omega

theorem singleLong (e f h w : Nat) (he : 2*e>f) (hw : e ≤ w)
    (hb : h+1+w < f) : h+1 ≤ f-1-e ∧ h+1 < e ∧ w-e < e := by omega

/-- Part I §4. The third conflict needs only the indicated allowances on
the opposing run. These are the short-turn estimates for a new bridge. -/
theorem opposedTurn (e u m s t d w : Nat)
    (bound : u+m+s+(t+d) ≤ e) (hs : 1 ≤ s) (hw : w ≤ m) :
    1 ≤ e-(t+d)-w ∧ d+(e-(t+d)-w) ≤ e-t ∧
    t+w ≤ t+d+w ∧ t+d+w < e := by omega

/-- Part I §6. A supplied q-step transverse clamp at the far end of
the overrun fits the early conflict bound on the reversed vertical run.
The existence of a clamp and the incidence assertions are geometric. -/
theorem transverseClamp (f e h w T q d : Nat) (he : f < 2*e)
    (hb : h+1+w < f) (hw : e ≤ w) (hT : T ≤ h+1)
    (hq : q ≤ w-e) (hd : d ≤ T) :
    T+q ≤ f-1-e ∧ T+q < e ∧ d ≤ e-q ∧ q < e := by omega

theorem exceptionalMirror (e f u m k s j i u' m' N : Nat)
    (h : u+m+k+j < f) (he : 2*e>f) (hs : s ≤ j)
    (hu' : u' ≤ u+s) (hm' : m' ≤ m) (hn : N ≤ k) (hl : e ≤ N)
    (hi : i ≤ N-e) :
    u'+m'+i ≤ f-1-e ∧ u'+m'+i < e ∧ u+s+m+N < f := by omega

theorem columnDescent (e u m i u' m' : Nat)
    (h : u+m+i ≤ e) (hm : 0 < m' ∧ m' < m) (hu : u' ≤ u+1) :
    u'+m'+i ≤ e ∧ m'+i ≤ m+i-1 := by omega

theorem coverCounts (e f h t k x z : Int)
    (he : 0 < e) (hef : e < f) (hk : k < f)
    (hx : 0 ≤ x) (hz : 0 ≤ z) (hh : 0 ≤ h)
    (eq₁ : x=h*e+t*f) (eq₂ : k=z+h*f+t*e) :
    h=0 ∧ 0 ≤ t ∧ (k < e → x=0 ∧ z=k) ∧
      (f < 2*e → (x=0 ∧ z=k) ∨ (x=f ∧ z=k-e)) := by
  have hh0 : h=0 := by
    apply Classical.byContradiction
    intro hn
    have hpos : 0<h := by omega
    have htt : 1 ≤ h+t := by
      apply Classical.byContradiction
      intro hbad
      have hhf := Int.mul_lt_mul_of_pos_left hef hpos
      have := Int.mul_le_mul_of_nonneg_right (show t ≤ -h by omega) (show 0 ≤ f by omega)
      rw [Int.neg_mul] at this
      omega
    have h₁ := Int.mul_le_mul_of_nonneg_right htt (show 0 ≤ e by omega)
    have h₂ := Int.mul_le_mul_of_nonneg_right (show 1 ≤ h by omega) (show 0 ≤ f-e by omega)
    rw [Int.one_mul, Int.add_mul] at h₁
    rw [Int.one_mul, Int.mul_sub] at h₂
    omega
  subst h
  rw [Int.zero_mul, Int.zero_add] at eq₁
  rw [Int.zero_mul, Int.add_zero] at eq₂
  have ht : 0 ≤ t := by
    apply Classical.byContradiction
    intro hn
    have htf := Int.mul_lt_mul_of_pos_right (show t < 0 by omega) (show 0<f by omega)
    rw [Int.zero_mul] at htf
    omega
  refine ⟨rfl,ht,?_,?_⟩
  · intro hshort
    have ht0 : t=0 := by
      apply Classical.byContradiction
      intro hn
      have hte := Int.mul_le_mul_of_nonneg_right (show 1 ≤ t by omega) (show 0≤e by omega)
      rw [Int.one_mul] at hte
      omega
    subst t
    simp at eq₁ eq₂
    omega
  · intro twice
    have ht1 : t=0 ∨ t=1 := by
      apply Classical.byContradiction
      intro hn
      have hte := Int.mul_le_mul_of_nonneg_right (show 2 ≤ t by omega) (show 0≤e by omega)
      omega
    rcases ht1 with rfl | rfl <;> simp at eq₁ eq₂ <;> omega

theorem shortA (e f j h x z t : Int) (he : 0<e) (hef : e<f)
    (hj : j<f) (hh : 0≤h) (hx : 0≤x) (hz : 0≤z)
    (h₁ : j=x+t*f-h*e) (h₂ : t*e=h*f+z) :
    h=0 ∧ z=0 ∧ x=j := by
  have ht : t=0 ∨ h<t := by
    by_cases h0 : h=0
    · subst h
      rw [Int.zero_mul] at h₂
      by_cases ht : t<0
      · have := Int.mul_lt_mul_of_pos_right ht he
        rw [Int.zero_mul] at this
        omega
      · omega
    · have := Int.mul_lt_mul_of_pos_left hef (show 0<h by omega)
      have ht : h<t := Int.lt_of_mul_lt_mul_right (show h*e<t*e by omega) (by omega)
      omega
  have ht0 : t=0 := by
    apply Classical.byContradiction
    intro hn
    have htf := Int.mul_le_mul_of_nonneg_right (show h+1≤t by omega) (show 0≤f by omega)
    rw [Int.add_mul, Int.one_mul] at htf
    have hcmp := Int.mul_le_mul_of_nonneg_left (show e≤f by omega) hh
    omega
  subst t
  rw [Int.zero_mul] at h₁ h₂
  have hh0 : h=0 := by
    apply Classical.byContradiction
    intro hn
    have := Int.mul_pos (show 0<h by omega) (show 0<f by omega)
    omega
  subst h
  rw [Int.zero_mul] at h₁ h₂
  omega

theorem lowerEnds (e f j k m : Nat) (h : 3*e < f)
    (hj : e < j) (hk : e < k) (hm : f ≤ m)
    (hdis : j+m ≤ 4*e ∨ k+m ≤ 4*e) : False := by omega

/-- Force the f-th step from the first step and the geometric extension rule.
The extension rule for walks is an explicit assumption of this arithmetic lemma. -/
theorem prefixInduction (f : Nat) (hf : 1 ≤ f) (Reach : Nat → Prop) (init : Reach 1)
    (extend : ∀ k, 1 ≤ k → k < f → Reach k → Reach (k+1)) : Reach f := by
  have aux : ∀ k, k+1 ≤ f → Reach (k+1) := by
    intro k
    induction k with
    | zero => intro _; exact init
    | succ k ih =>
      intro h
      exact extend (k+1) (by omega) (by omega) (ih (by omega))
  have hx := aux (f-1) (by omega)
  rw [show f-1+1=f by omega] at hx
  exact hx

/-- Cancel a single coprime integer via a Bezout certificate. -/
private theorem cancel (e f u v x : Int) (hb : u*e+v*f=1) (hx : f ∣ x*e) :
    f ∣ x := by
  obtain ⟨m,hm⟩ := hx
  refine ⟨m*u + v*x, ?_⟩
  have eq := congrArg (fun z : Int => z*x) hb
  change (u*e+v*f)*x=1*x at eq
  rw [Int.add_mul,Int.one_mul] at eq
  rw [show u*e*x=x*e*u by ac_rfl, hm] at eq
  rw [Int.mul_add]
  exact Eq.trans eq.symm (by ac_rfl)

private theorem splitB (e f u v p t : Int)
    (hb : u*e+v*f=1) (hp : p=e ∨ p=f)
    (h : p ∣ t*(f*f-e*e)) : p ∣ t := by
  rw [Int.mul_sub] at h
  rcases hp with hpe | hpf
  · subst p
    have hx : e ∣ t*(e*e) := ⟨t*e,by ac_rfl⟩
    have hy := Int.dvd_add h hx
    rw [Int.sub_add_cancel, ← Int.mul_assoc] at hy
    have hv : v*f+u*e=1 := by omega
    exact cancel f e v u t hv (cancel f e v u (t*f) hv hy)
  · subst p
    have hx : f ∣ t*(f*f) := ⟨t*f,by ac_rfl⟩
    have hy := Int.dvd_sub hx h
    rw [show t*(f*f)-(t*(f*f)-t*(e*e))=t*(e*e) by omega,
        ← Int.mul_assoc] at hy
    exact cancel e f u v t hb (cancel e f u v (t*e) hb hy)

/-- Counts are x,y,z in the order a,b,c. The lengths are p*e, f^2-e^2,
p*f. This covers p=f in the beta shape and p=e in the double-angle shape. -/
theorem reduceWall (e f u v p j k l x y z : Int) (he : 0<e) (hef : e<f)
    (hb : u*e+v*f=1) (hp : p=e ∨ p=f) (hl : l<p) (hy : 0≤y)
    (wall : j*(p*e)+k*(p*f)+l*(f*f-e*e)=x*(p*e)+y*(f*f-e*e)+z*(p*f)) :
    ∃ h, 0≤h ∧ y=l+p*h ∧ j*e+k*f=x*e+h*(f*f-e*e)+z*f := by
  have hpp : 0<p := by omega
  have div : p ∣ (y-l)*(f*f-e*e) := by
    refine ⟨j*e+k*f-x*e-z*f, ?_⟩
    rw [Int.sub_mul, Int.mul_sub p, Int.mul_sub p, Int.mul_add p]
    rw [show p*(j*e)=j*(p*e) by ac_rfl, show p*(k*f)=k*(p*f) by ac_rfl,
        show p*(x*e)=x*(p*e) by ac_rfl, show p*(z*f)=z*(p*f) by ac_rfl]
    omega
  obtain ⟨h,hh⟩ := splitB e f u v p (y-l) hb hp div
  have hh0 : 0≤h := by
    apply Classical.byContradiction
    intro bad
    have hcmp := Int.mul_le_mul_of_nonneg_left (show h ≤ -1 by omega) (show 0≤p by omega)
    rw [Int.mul_neg,Int.mul_one] at hcmp
    omega
  refine ⟨h,hh0,by omega,?_⟩
  apply Int.eq_of_mul_eq_mul_left (show p ≠ 0 by omega)
  rw [Int.mul_add, Int.mul_add, Int.mul_add]
  rw [show p*(j*e)=j*(p*e) by ac_rfl, show p*(k*f)=k*(p*f) by ac_rfl,
      show p*(x*e)=x*(p*e) by ac_rfl, show p*(z*f)=z*(p*f) by ac_rfl,
      ← Int.mul_assoc p h, ← hh, Int.sub_mul]
  omega

theorem pureB (e f u v p l x y z : Int) (he : 0<e) (hef : e<f)
    (hb : u*e+v*f=1) (hp : p=e ∨ p=f) (hl : l<p)
    (hx : 0≤x) (hy : 0≤y) (hz : 0≤z)
    (wall : l*(f*f-e*e)=x*(p*e)+y*(f*f-e*e)+z*(p*f)) :
    x=0 ∧ y=l ∧ z=0 := by
  obtain ⟨h,hh,hy',hr⟩ := reduceWall e f u v p 0 0 l x y z he hef hb hp hl hy
    (by simpa only [Int.zero_mul,Int.zero_add] using wall)
  have hb0 : 0 < f*f-e*e := by
    have := Int.mul_lt_mul_of_pos_left hef he
    have := Int.mul_lt_mul_of_pos_right hef (show 0<f by omega)
    omega
  have := Int.mul_nonneg hx (show 0≤e by omega)
  have := Int.mul_nonneg hz (show 0≤f by omega)
  have := Int.mul_nonneg hh (show 0≤f*f-e*e by omega)
  rw [Int.zero_mul,Int.zero_mul] at hr
  have hz0 : z=0 := by
    apply Classical.byContradiction
    intro bad
    have := Int.mul_pos (show 0<z by omega) (show 0<f by omega)
    omega
  have hx0 : x=0 := by
    apply Classical.byContradiction
    intro bad
    have := Int.mul_pos (show 0<x by omega) he
    omega
  have hh0 : h=0 := by
    apply Classical.byContradiction
    intro bad
    have := Int.mul_pos (show 0<h by omega) hb0
    omega
  subst h
  rw [Int.mul_zero] at hy'
  omega

theorem pureA (e f u v p j x y z : Int) (he : 0<e) (hef : e<f)
    (hb : u*e+v*f=1) (hp : p=e ∨ p=f) (hj : j<p)
    (hx : 0≤x) (hy : 0≤y) (hz : 0≤z)
    (wall : j*(p*e)=x*(p*e)+y*(f*f-e*e)+z*(p*f)) :
    x=j ∧ y=0 ∧ z=0 := by
  obtain ⟨h,hh,hy',hr⟩ := reduceWall e f u v p j 0 0 x y z he hef hb hp (by omega) hy
    (by simpa only [Int.zero_mul,Int.add_zero] using wall)
  rw [Int.zero_mul,Int.add_zero,Int.mul_sub] at hr
  have eq : (j-x+h*e)*e=f*(h*f+z) := by
    rw [Int.add_mul,Int.sub_mul,Int.mul_add,Int.mul_assoc h e e,
        show f*(h*f)=h*(f*f) by ac_rfl,Int.mul_comm f z]
    omega
  obtain ⟨t,ht⟩ := cancel e f u v (j-x+h*e) hb ⟨h*f+z,eq⟩
  have ht' : t*e=h*f+z := by
    apply Int.eq_of_mul_eq_mul_left (show f ≠ 0 by omega)
    rw [← Int.mul_assoc,← ht]
    exact eq
  have h1 : j=x+t*f-h*e := by rw [Int.mul_comm t f]; omega
  obtain ⟨hh0,hz0,hx0⟩ := shortA e f j h x z t he hef (by omega) hh hx hz h1 ht'
  subst h
  rw [Int.mul_zero] at hy'
  omega

theorem mixedC (e f u v p k l x y z : Int) (he : 0<e) (hef : e<f)
    (hb : u*e+v*f=1) (hp : p=e ∨ p=f) (hk : k<p) (hl : l<p)
    (hx : 0≤x) (hy : 0≤y) (hz : 0≤z)
    (wall : k*(p*f)+l*(f*f-e*e)=x*(p*e)+y*(f*f-e*e)+z*(p*f)) :
    y=l ∧ (k<e → x=0 ∧ z=k) ∧
      (f<2*e → (x=0 ∧ z=k) ∨ (x=f ∧ z=k-e)) := by
  obtain ⟨h,hh,hy',hr⟩ := reduceWall e f u v p 0 k l x y z he hef hb hp hl hy
    (by simpa only [Int.zero_mul,Int.zero_add] using wall)
  rw [Int.zero_mul,Int.zero_add,Int.mul_sub] at hr
  have eq : (x-h*e)*e=f*(k-z-h*f) := by
    rw [Int.sub_mul,Int.mul_sub,Int.mul_sub,Int.mul_assoc h e e,
        show f*(h*f)=h*(f*f) by ac_rfl, Int.mul_comm f k, Int.mul_comm f z]
    omega
  obtain ⟨t,ht⟩ := cancel e f u v (x-h*e) hb ⟨k-z-h*f,eq⟩
  have ht' : t*e=k-z-h*f := by
    apply Int.eq_of_mul_eq_mul_left (show f ≠ 0 by omega)
    rw [← Int.mul_assoc,← ht]
    exact eq
  have h1 : x=h*e+t*f := by rw [Int.mul_comm t f]; omega
  obtain ⟨hh0,_,hlo,hhi⟩ := coverCounts e f h t k x z he hef (by omega) hx hz hh h1 (by omega)
  subst h
  rw [Int.mul_zero] at hy'
  exact ⟨by omega,hlo,hhi⟩

end Prefix634

#print axioms Prefix634.firstClamp
#print axioms Prefix634.transfer
#print axioms Prefix634.exceptionalMirror
#print axioms Prefix634.coverCounts
#print axioms Prefix634.shortA
#print axioms Prefix634.lowerEnds
#print axioms Prefix634.prefixInduction

#print axioms Prefix634.pureA
#print axioms Prefix634.pureB
#print axioms Prefix634.mixedC

#print axioms Prefix634.opposedTurn
#print axioms Prefix634.transverseClamp
