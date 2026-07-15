from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def IsMult(x,n):
    k = FreshSymbol(INT)
    return Equals(x, Int(n) * k)




def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

L=32

a,b,c=MultiSymbols("a,b,c",BVType(L))

props = []

props.append(
    And(
        IsMult(BVToNatural(a),5),
        a.BVOr(b).Equals(BV(2022,L)),
        a.BVSub(b).BVUGE(BV(1000,L)),
        c.Equals((a.BVAdd(b)).BVSub(BV(2,L))),
        BVULE(BVMul(a,c),BV(0x0017c1cc,L))
    )
)

# Code Here


with Solver("msat") as solver:
    solver: MathSAT5Solver = solver
    for prop in props:
        solver.add_assertion(prop)
    if solver.solve():
        print("sat")
        print("model : ", solver.get_model())
    else:
        print("unsat")
