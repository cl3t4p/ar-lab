from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

A,B,C = MultiSymbols("A,B,C",BOOL)

props : list[FNode] = []

# A said B is guilty and C is innocent
props.append(
    And(
        B,
        ~C
    )
)
# B if A is guilty then C is also guilty
props.append(
        A.Implies(C)
)
# C i am innocent and one of the other is the cheater
props.append(
    And(
        ~C,
        Or(
            B,
            C
        )
    )
)


with Solver("msat") as solver:
    solver: MathSAT5Solver = solver
    for prop in props:
        solver.add_assertion(prop)
    if solver.solve():
        print("sat")
        print("model : ", solver.get_model())
    else:
        print("unsat")
