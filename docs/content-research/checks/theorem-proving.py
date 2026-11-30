import argparse
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


LEAN = """
theorem reorderImplication (P Q R : Prop) : (P ∧ Q) → (Q → R) → R ∧ P :=
  fun hpq hqr => And.intro (hqr hpq.right) hpq.left

theorem numericExample (a b : Nat) (h : a = b) : 2*a+3 = 2*b+3 :=
  congrArg (fun n : Nat => 2*n+3) h
example (a b : Nat) (h : a = b) : 2*a+3 = 2*b+3 := by rw [h]
example : 2*(4 : Nat)+3 = 11 := rfl

theorem tpE01 (P Q : Prop) : (P ∧ Q) → Q := fun h => h.right
theorem tpE02 (P Q : Prop) (h : Q ∧ P) : P ∧ Q := And.intro h.right h.left
theorem tpE03 (P : Prop) : P → ¬P → False := fun hp hnp => hnp hp
theorem tpE04 (f : Nat → Nat) (a b : Nat) (h : a = b) : f b = f a :=
  congrArg f h.symm
example (f : Nat → Nat) (a b : Nat) (h : a = b) : f b = f a := by rw [h]

def toll : Nat → Nat
  | 0 => 3
  | Nat.succ n => toll n + 2
theorem tpE05 : toll 4 = 11 := rfl

def stripes : List Bool → Nat
  | [] => 1
  | _ :: xs => Nat.succ (stripes xs)
theorem tpE06 (xs : List Bool) : stripes xs = Nat.succ xs.length := by
  induction xs with
  | nil => rfl
  | cons _x xs ih => simp [stripes, ih]
example : stripes [true, false] = 3 := rfl

theorem tpE07 : ¬ (∀ n : Nat, n+1 = n) := by
  intro h
  have counterexample : ¬ ((2 : Nat)+1 = 2) := by decide
  exact counterexample (h 2)

def shiftCount : List Bool → Nat → Nat
  | [], a => a
  | _ :: xs, a => shiftCount xs (a+1)
theorem tpE08 (xs : List Bool) : ∀ a, shiftCount xs a = a+xs.length := by
  induction xs with
  | nil =>
    intro a
    rfl
  | cons x xs ih =>
    intro a
    calc
      shiftCount (x :: xs) a = shiftCount xs (a+1) := rfl
      _ = (a+1) + xs.length := ih (a+1)
      _ = a + (xs.length+1) := by rw [Nat.add_assoc, Nat.add_comm 1 xs.length]
      _ = a + (x :: xs).length := rfl
example : shiftCount [true] 4 = 5 := rfl

theorem tpE09 (xs ys : List Bool) : (xs++ys).length = xs.length+ys.length := by
  simp only [List.length_append]
example (xs ys : List Bool) : (xs++ys).length = xs.length+ys.length := by simp
example : ([true, false] ++ [true]).length = 3 := rfl

def idNat : Nat → Nat := fun n => n
noncomputable def chooseOne {α : Type} (h : Nonempty α) : α := Classical.choice h

theorem tpE11 : ∀ n : Nat, n ≤ 4 → n ≤ 4 := fun _ h => h
example : ¬ ((5 : Nat) ≤ 4) := by decide

theorem tpE12 : ∀ n : Nat, 0+n=n := fun n => Nat.zero_add n

#print axioms reorderImplication
#print axioms numericExample
#print axioms tpE01
#print axioms tpE02
#print axioms tpE03
#print axioms tpE04
#print axioms tpE05
#print axioms tpE06
#print axioms tpE07
#print axioms tpE08
#print axioms tpE09
#print axioms idNat
#print axioms chooseOne
#print axioms tpE11
#print axioms tpE12
"""


def verify_lean(executable):
    executable = str(Path(executable).resolve())
    with TemporaryDirectory() as temp:
        root = Path(temp)
        positive = root / 'Positive.lean'
        positive.write_text(LEAN, encoding='utf-8')
        checked = subprocess.run([executable, str(positive)], encoding='utf-8', errors='replace', capture_output=True, check=True)
        assert 'sorryAx' not in checked.stdout
        assert "'idNat' does not depend on any axioms" in checked.stdout
        assert 'Classical.choice' in checked.stdout
        print(checked.stdout.strip())
        negative = root / 'WrongDirection.lean'
        negative.write_text('example : ∀ n : Nat, 0+n=n := fun n => Nat.add_zero n\n', encoding='utf-8')
        rejected = subprocess.run([executable, str(negative)], encoding='utf-8', errors='replace', capture_output=True)
        assert rejected.returncode != 0 and 'type mismatch' in rejected.stdout
        print('TP-E12 Lean rejected reversed addition lemma')


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(label, actual)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--lean-exe', help='Optional path to a Lean executable for checking the formal proofs')
    args = parser.parse_args()
    if args.lean_exe:
        verify_lean(args.lean_exe)
    check('TP example arithmetic', (2*4+3,2*4+3), (11,11))
    proof_pair = ('proofP','proofQ')
    check('TP-E01 right projection', proof_pair[1], 'proofQ')
    reverse_pair = ('proofQ','proofP')
    check('TP-E02 rearrangement', (reverse_pair[1],reverse_pair[0]), proof_pair)
    check('TP-E03 truth-table consistency', all(not (p and not p) for p in [False,True]), True)
    f, a, b = lambda n: n*n-2, 3, 3
    check('TP-E04 equality instance', f(b)==f(a), True)
    toll = lambda n: 3 if n == 0 else toll(n-1)+2
    check('TP-E05', toll(4), 11)
    stripes = lambda xs: 1 if not xs else 1+stripes(xs[1:])
    check('TP-E06', stripes([True,False]), 3)
    check('TP-E07 witness', (2+1,2), (3,2))
    shift_count = lambda xs,a: a if not xs else shift_count(xs[1:],a+1)
    check('TP-E08', shift_count([True],4), 5)
    check('TP-E09', len([True,False]+[True]), 3)
    if not args.lean_exe:
        print('TP-E10 requires --lean-exe for proof-kernel verification')
    check('TP-E11 counterexample', 5<=4, False)
    check('TP-E12 concrete instance of zero_add', 0+8, 8)


if __name__ == '__main__':
    main()
