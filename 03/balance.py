from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

L,R,C,T,x,y,z = MultiSymbols("L,R,C,T,x,y,z",INT)

props = []

props.append(
    Int(58).Equals(x)
)
props.append(
    And(
        x.Equals(y + (L + L) + z),
        y.Equals(C+R+L+L+L+C),
        z.Equals(R+R+C+T),
    )
)

props.append(
    And(
        Equals(R + R, C + T),
        Equals(C+R,L+L+L+C),
        Equals(z + L + L, y)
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
