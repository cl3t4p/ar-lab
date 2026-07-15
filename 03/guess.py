from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

A,B,C,D = MultiSymbols("A,B,C,D",INT)

def IsDigit(node):
    return And(1<=A,A<=9)

props = []

props.append(
    And(
        IsDigit(A),
        IsDigit(B),
        IsDigit(C),
        IsDigit(D),
    )
)

props.append(
    And(
        (A+C).Equals(D),
        (A*B).Equals(C),
        (C-B).Equals(B),
        (A*Int(4)).Equals(D)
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
