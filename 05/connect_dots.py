from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms


def getKey(ix,iy):
    return ix*10+iy


def isValid(node):
    return And(Int(1)<=node,node<=Int(4))

R = Int(1)
Y = Int(2)
B = Int(3)
G = Int(4)

p = {}
for i_x in range(1,6):
    for i_y in range(1,6):
        p[getKey(i_x,i_y)] = Symbol(f"p_{i_x}_{i_y}",INT)


constraint = []

constraint.append(
    And(
        [isValid(n) for n in p.values()]
    )
)
# Define static
constraint.append(
    And(
        p[11].Equals(R),
        p[21].Equals(Y),
        p[42].Equals(B),
        p[23].Equals(B),
        p[33].Equals(Y),
        p[24].Equals(G),
        p[45].Equals(R),
        p[55].Equals(G)
    )
)

props = []

props.append(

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
