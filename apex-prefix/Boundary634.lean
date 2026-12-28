import Std

/-!
Ivaj. Erdős 634. Combinatorics of the edge words in Parts I and IV.
No upper bound on word length. The angle and incidence hypotheses
used to turn a geometric configuration into a word are proved on paper.
-/

namespace Boundary634

/-- A side c is neutral. Every other side presents gamma at exactly one end. -/
inductive Edge where
  | c | left | right
  deriving DecidableEq

/-- The incoming flag is true at the first corner or immediately
after a right-facing gamma. At the last corner gamma is forbidden. -/
def Legal : Bool → List Edge → Prop
  | flag, [] => flag = false
  | flag, t :: xs => (flag = true → t ≠ .left) ∧ Legal (decide (t = .right)) xs

def DoublyStopped (xs : List Edge) : Prop :=
  ∃ (a b : List Edge) (m : Nat),
    xs = a ++ List.replicate (m+1) .c ++ b ∧
    (a=[] ∨ ∃ r, a=r++[.right]) ∧ (b=[] ∨ ∃ r, b=.left::r)

private theorem snocRep {α : Type} (x : α) (n : Nat) :
    List.replicate (n+1) x = List.replicate n x ++ [x] := by
  induction n with
  | zero => rfl
  | succ n ih => rw [List.replicate_succ] at ih
                 rw [List.replicate_succ, List.replicate_succ]
                 exact congrArg (List.cons x) ih

/-- m neutral sides are already available from a left stop. -/
private theorem findBlock (xs : List Edge) :
    ∀ m : Nat, Legal (decide (m=0)) xs →
      DoublyStopped (List.replicate m .c ++ xs) := by
  induction xs with
  | nil =>
    intro m h
    cases m with
    | zero => simp [Legal] at h
    | succ n => exact ⟨[], [], n, by simp, Or.inl rfl, Or.inl rfl⟩
  | cons x xs ih =>
    intro m h
    cases x with
    | c =>
      have h' : Legal (decide (m+1=0)) xs := by simpa [Legal] using h
      have r := ih (m+1) h'
      rw [snocRep, List.append_assoc] at r
      exact r
    | left =>
      cases m with
      | zero => simp [Legal] at h
      | succ n =>
        exact ⟨[], .left::xs, n, by simp, Or.inl rfl, Or.inr ⟨xs,rfl⟩⟩
    | right =>
      have h' : Legal (decide (0=0)) xs := by simpa [Legal] using h
      have r := ih 0 h'
      change DoublyStopped xs at r
      obtain ⟨a,b,n,ha,hs,ht⟩ := r
      refine ⟨List.replicate m .c ++ [.right] ++ a,b,n,?_,?_,ht⟩
      · rw [ha]
        simp only [List.append_assoc,List.cons_append,List.nil_append]
      · right
        rcases hs with rfl | ⟨w,rfl⟩
        · exact ⟨List.replicate m .c, by simp⟩
        · exact ⟨List.replicate m .c ++ [.right] ++ w,by simp⟩

theorem stoppedBlock (xs : List Edge) (h : Legal true xs) : DoublyStopped xs :=
  findBlock xs 0 h

/-- true = C1, false = C2. Either there is a C2 C1 junction or the
entire word has one forward run and one backward run, allowing zero. -/
theorem orientations (xs : List Bool) :
    (∃ a b : List Bool, xs=a++[false,true]++b) ∨
    ∃ i j : Nat, xs=List.replicate i true ++ List.replicate j false := by
  induction xs with
  | nil => exact Or.inr ⟨0,0,rfl⟩
  | cons x xs ih =>
    rcases ih with ⟨a,b,rfl⟩ | ⟨i,j,rfl⟩
    · exact Or.inl ⟨x::a,b,rfl⟩
    cases x with
    | true => exact Or.inr ⟨i+1,j,by rw [List.replicate_succ]; rfl⟩
    | false =>
      cases i with
      | zero => exact Or.inr ⟨0,j+1,by simp [List.replicate_succ]⟩
      | succ i =>
        exact Or.inl ⟨[],List.replicate i true ++ List.replicate j false,
            by rw [List.replicate_succ]; rfl⟩

inductive Letter where
  | A1 | A2 | B1 | B2 | C1 | C2
  deriving DecidableEq

def Bad (t : Letter) := t=.A2 ∨ t=.B2
def EndsAlpha (xs : List Letter) :=
  ∃ u : List Letter, xs=u++[.B2] ∨ xs=u++[.C2]

/-- The two local conclusions of the long-cover argument, Part I §6.
Before a gamma start, the preceding letter must end in alpha.
Stripping a positive suffix of C2 still leaves such an ending.
This is automatic within a C2 run. At the beginning of a maximal
run it is the clamped standard match and the test at the left end. -/
structure CoverRules (xs : List Letter) : Prop where
  prev : ∀ p t q, xs=p++(t::q) → Bad t → EndsAlpha p
  reverse : ∀ p (n : Nat) t q,
    xs=p++List.replicate (n+1) .C2++(t::q) → Bad t → EndsAlpha p

/-- Successive stripping would eventually require a B2 to the left. -/
private theorem priorB (p : List Letter)
    (h : ∀ (n : Nat) (u : List Letter),
      p = u ++ List.replicate n .C2 → EndsAlpha u) :
    Letter.B2 ∈ p := by
  suffices ∀ n : Nat, ∀ w : List Letter, w.length = n →
      (∀ i : Nat, ∀ u : List Letter, w=u++List.replicate i .C2 → EndsAlpha u) →
      Letter.B2 ∈ w from this _ p rfl h
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro w size hw
    obtain ⟨a,ha⟩ := hw 0 w (by simp)
    rcases ha with ha|ha
    · rw [ha]; simp
    · have lt : a.length<n := by rw [ha] at size; simp at size; omega
      have m : Letter.B2 ∈ a := by
        apply ih a.length lt a rfl
        intro i u eq
        apply hw (i+1) u
        rw [ha,eq,snocRep,List.append_assoc]
      rw [ha]
      simp [m]

/-- All gamma starts are absent, for any length. -/
theorem noGammaStart (xs : List Letter) (h : CoverRules xs) :
    ∀ t ∈ xs, ¬Bad t := by
  have factor : ∀ (n : Nat) (p : List Letter) t q,
      p.length=n → xs=p++(t::q) → Bad t → False := by
    intro n
    induction n using Nat.strongRecOn with
    | ind n ih =>
      intro p t q size eq ht
      have bridge : ∀ (i : Nat) (u : List Letter),
          p=u++List.replicate i .C2 → EndsAlpha u := by
        intro i u hu
        rw [hu] at eq
        cases i with
        | zero => simp at eq; exact h.prev u t q eq ht
        | succ i => exact h.reverse u i t q eq ht
      obtain ⟨b,r,he⟩ := List.append_of_mem (priorB p bridge)
      have lt : b.length<n := by rw [he] at size; simp at size; omega
      exact ih b.length lt b .B2 (r++(t::q)) rfl
        (by rw [eq,he,List.append_assoc]; rfl) (Or.inr rfl)
  intro t ht bad
  obtain ⟨p,q,eq⟩ := List.append_of_mem ht
  exact factor p.length p t q rfl eq bad

end Boundary634

#print axioms Boundary634.stoppedBlock
#print axioms Boundary634.orientations
#print axioms Boundary634.noGammaStart
