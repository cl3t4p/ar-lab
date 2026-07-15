from time import sleep

from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def MultiSymbol(symbols : str,type) -> list[FNode]:
    symbls = []
    for symbol in symbols.split(","):
        symbls.append(Symbol(symbol,type))
    return symbls


def create_bands_slot(letter):
    slots = {}
    for i in range(18,24):
        slots[i] = Symbol(f"{letter}_{i}:00-{i+1}:00",BOOL)
    return slots

B = create_bands_slot("B")
A = create_bands_slot("A")
R = create_bands_slot("R")
K = create_bands_slot("K")
bands = [B,A,R,K]

needs = []


needs.append(
    And(
        [ExactlyOne(
            [band[i] for band in bands]
        )for i in range(18,24)]
    )
)

props = {}

#B from 19:00 to 21:00 or from 22:00 to 24:00
props['B'] = ExactlyOne(And(B[19],B[20]),And(B[22],B[23]))

# A 3 consecutive hours no matter what
props['A'] = ExactlyOne(
        And(A[18],A[19],A[20]),
        And(A[19],A[20],A[21]),
        And(A[20],A[21],A[22]),
        And(A[21], A[22], A[23]),
    )

# Rolling stonks from 18:00 to 19:00 or from 23:00 to 24:00
props["R"] = ExactlyOne(R[18],R[23])

# Kanji 1 hour among all the slots, excluding the first and the last slot
props["K"] = ExactlyOne(
    K[19],K[20],K[21],K[22]
)


filename = "exe_1.smt2"

# Generate declarations and hard constraints
write_smtlib(And(*needs), filename)

# Read the generated SMT-LIB file
with open(filename, "r") as file:
    smt_content = file.read()

# write_smtlib places (check-sat) at the end.
# Replace it so that maximize appears before check-sat.
smt_content = smt_content.rsplit("(check-sat)", 1)[0]

with open(filename, "w") as file:
    file.write(smt_content)
    file.write("\n")
    file.write("(set-option :produce-models true)\n")
    file.write(f"(assert {to_smtlib(props['A'])})\n")

    for name in ["B", "R", "K"]:
        file.write(
            f"(assert-soft {to_smtlib(props[name])} "
            f":weight 1 :id band-penalty)\n"
        )

    file.write("(minimize band-penalty)\n")
    file.write("(check-sat)\n")
    file.write("(get-objectives)\n")
    file.write("(get-model)\n")
    file.write("(exit)\n")

# For optimathsat we cannot use it in pysmt for now
exit()

with Solver("msat",unsat_cores_mode='named') as solver:
    solver : MathSAT5Solver = solver
    for need in needs:
        solver.add_assertion(need,"Requirements")
    if solver.solve():
        print("sat req")
    else:
        print("no sat req")
        exit()

    for key,prop in props.items():
        solver.add_assertion(prop,key)
        if not solver.solve():
            print(f"unsat for {key}")
            print(solver.get_named_unsat_core())
            exit()
    print("sat")
    print(solver.get_model())

