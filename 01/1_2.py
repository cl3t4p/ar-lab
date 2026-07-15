from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def MultiSymbols(symbols: str, typename)-> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

x1,x2,x3,x4,x5,a,b,c,o1,o2 = MultiSymbols("x1,x2,x3,x4,x5,a,b,c,o1,o2",BOOL)

props : list[FNode] = []

props.append(
    o1.Iff(
        Or(
            a & b
            ,
            And(Or(c,b),And(c,b))
        )
    )
)

props.append(
    And(
        o2.Iff(b.And(a.Or(c))),
    )
)
props.append(
    Not(o1.Iff(o2))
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
