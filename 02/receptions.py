from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def MultiSymbols(symbols: str, typename = BOOL) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

A1,A2,A3,A4,A5 = MultiSymbols("A1,A2,A3,A4,A5")
B1,B2,B3,B4,B5 = MultiSymbols("B1,B2,B3,B4,B5")
C1,C2,C3,C4,C5 = MultiSymbols("C1,C2,C3,C4,C5")
D1,D2,D3,D4,D5 = MultiSymbols("D1,D2,D3,D4,D5")
E1,E2,E3,E4,E5 = MultiSymbols("E1,E2,E3,E4,E5")

guest = ["A","B","C","D","E"]

needs = []

needs.append(And(
    ExactlyOne(A1,A2,A3,A4,A5),
    ExactlyOne(B1,B2,B3,B4,B5),
    ExactlyOne(C1,C2,C3,C4,C5),
    ExactlyOne(D1,D2,D3,D4,D5),
    ExactlyOne(E1,E2,E3,E4,E5),
))

needs.append(And(
    ExactlyOne(A1,B1,C1,D1,E1),
    ExactlyOne(A2,B2,C2,D2,E2),
    ExactlyOne(A3,B3,C3,D3,E3),
    ExactlyOne(A4,B4,C4,D4,E4),
    ExactlyOne(A5,B5,C5,D5,E5),
))


props = {}

# Guest A would like 1,2
props["A"]=Or(
        A1,
        A2)

# Guest B would like to choose a room with an even number
props["B"]=Or(
        B1,
        B3,
        B5
    )

# Guest C would like the first room
props["C"] = C1

#Guest D has the same as b
props["D"] = Or(
        D1,
        D2,
        D3
    )

#props["E"] =Or(E1,E5)







with Solver("msat",unsat_cores_mode="named") as solver:
    solver: MathSAT5Solver = solver
    for need in needs:
        solver.add_assertion(need,"Basic")
    for key,val in props.items():
        solver.add_assertion(val,named=f"Guest {key}")
        if not solver.solve():
            print(f"unsat on {key}")
            print(solver.get_named_unsat_core())
            exit(0)
    print("sat")
    print(solver.get_model())