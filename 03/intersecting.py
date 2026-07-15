from pysmt.constants import Fraction
from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

x,y = MultiSymbols("x,y",REAL)
Ax = Real(1)
Ay = Fraction(3,2)
Bx = Fraction(1,2)
By = Real(7)

props = []

props.append(
    ((y-Ay)*(Bx-Ax)).Equals((x-Ax)*(By-Ay))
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
