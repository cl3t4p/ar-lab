from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def IsMultiple(x,y):
    k = FreshSymbol(INT)
    return Equals(x, Times(Int(y), k))


def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

A,B,C = MultiSymbols("A,B,C",INT)

def isDigit(node):
    return And(Int(0)<=node,node<=Int(9))

props = []


props.append(
And(    isDigit(A),
    isDigit(B),
    isDigit(C),)
)
props.append(
    And(
        A.NotEquals(0),
        C.NotEquals(0),
    )
)
props.append(
    And(IsMultiple(A*Int(100)+B*Int(0)+C,4),
        IsMultiple(C*Int(100)+B*Int(0)+A,4),)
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
