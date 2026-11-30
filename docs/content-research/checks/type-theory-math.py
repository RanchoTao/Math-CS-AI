import argparse
from itertools import product
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory


LEAN = """
universe u v
def pack {A : Type u} {B : A → Type v} (f : (a : A) → B a) (a : A) : Sigma B :=
  ⟨a, f a⟩
example {A : Type u} {B : A → Type v} (f : (a : A) → B a) (a : A) :
    (pack f a).2 = f a := rfl

example : (fun n : Nat => decide ((n+2)=5)) 3 = true := rfl
example (y : Nat) : ((fun x : Nat => fun _z : Nat => x) y) 13 = y := rfl

def Payload : Bool → Type
  | false => Nat
  | true => Bool
def payload : (b : Bool) → Payload b
  | false => (7 : Nat)
  | true => true
example : payload false = (7 : Nat) := rfl
example : payload true = true := rfl
def samplePack : Sigma Payload := pack payload false
example : samplePack.1 = false := rfl
example : samplePack.2 = (7 : Nat) := rfl

example : (3 : Nat)+0=3 := rfl
example (n : Nat) : n+0=n := rfl
example (n : Nat) : 0+n=n := Nat.zero_add n

def transport {A : Type u} (B : A → Type v) {a b : A} (h : a=b) : B a → B b := by
  cases h
  exact id
example {A : Type u} (B : A → Type v) {a : A} (x : B a) : transport B rfl x = x := rfl
def start : Fin (1+2) := ⟨2, by decide⟩
def finish : Fin 3 := transport Fin (show 1+2=3 from rfl) start
example : finish.val = 2 := rfl
example : finish = ⟨2, by decide⟩ := rfl

#check (Nat : Type)
#check (Type : Type 1)
#check (Type 1 : Type 2)

theorem functionsEqual : (fun n : Nat => 0+n) = (fun n : Nat => n+0) :=
  funext (fun n => (Nat.zero_add n).trans (Nat.add_zero n).symm)
#print axioms functionsEqual
"""


def verify_lean(executable):
    executable = str(Path(executable).resolve())
    with TemporaryDirectory() as temp:
        root = Path(temp)
        positive = root / 'Dependent.lean'
        positive.write_text(LEAN, encoding='utf-8')
        checked = run([executable, str(positive)], capture_output=True, encoding='utf-8', errors='replace')
        if checked.returncode:
            raise RuntimeError(checked.stdout + checked.stderr)
        assert 'sorryAx' not in checked.stdout
        print(checked.stdout.strip())
        negative = {
            'TY-E07': LEAN + '\ndef invalid : Sigma Payload := ⟨false, true⟩\n',
            'TY-E08': 'example (n : Nat) : 0+n=n := rfl\n',
            'TY-E11': '#check (Type : Type)\n',
        }
        for index, (label, program) in enumerate(negative.items()):
            path = root / f'Negative{index}.lean'
            path.write_text(program, encoding='utf-8')
            failure = run([executable,str(path)], capture_output=True, encoding='utf-8', errors='replace')
            assert failure.returncode != 0 and 'error:' in failure.stdout, label
            print(label, 'Lean rejected invalid form')


def count_families(sizes):
    fibers = [range(n) for n in sizes]
    dependent_pairs = [(i,x) for i,fiber in enumerate(fibers) for x in fiber]
    return len(dependent_pairs),len(list(product(*fibers)))


def check(label, actual, expected):
    assert actual == expected, (label,actual,expected)
    print(label,actual)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--lean-exe', help='Optional path to Lean for checking judgments and negative examples')
    args = parser.parse_args()
    if args.lean_exe:
        verify_lean(args.lean_exe)
    check('TY example Sigma and Pi', count_families([2,3]), (5,6))
    g = lambda n: n == 5
    check('TY-E01', g(3+2), True)
    constant = lambda y: lambda _z: y
    check('TY-E02 constant result', [constant(7)(z) for z in [5,8]], [7,7])
    check('TY-E03 Pi', count_families([2,1,3])[1], 6)
    check('TY-E04 original Sigma, extended Sigma and Pi', (count_families([2,1,3])[0],count_families([2,1,3,4])), (6,(10,24)))
    check('TY-E05 empty fiber', count_families([3,0]), (3,0))
    payload = {False:7,True:True}
    check('TY-E06 payloads and distinct types', [(value,type(value)) for value in payload.values()], [(7,int),(True,bool)])
    check('TY-E07 example pack', (False,payload[False]), (False,7))
    check('TY-E08 closed calculation', 3+0, 3)
    check('TY-E09 identity branch', (lambda x: x)(2), 2)
    value, target = 2, 1+2
    check('TY-E10 index and value', (target,value,0<=value<target), (3,2,True))
    if not args.lean_exe:
        print('TY-E11 use --lean-exe to check universe judgments')
    check('TY-E12 finite instances of pointwise equality', all(0+n==n+0 for n in range(6)), True)


if __name__ == '__main__':
    main()
