from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms


props = []

A,B,C,D = MultiSymbols("A,B,C,D",BOOL)

# Code Here
props.append(
And(
            And(A,~B),
            And(A,~C),
            And(A,~D),
            And(D,~C),
            And(B,~C),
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
