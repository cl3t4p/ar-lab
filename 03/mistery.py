from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

g={}

def get_key(x,y):
    return x*10+y

for s_x in range(1,4):
    for y_x in range(1,4):
        key = get_key(s_x,y_x)
        g[key] = Symbol(f"g_{s_x}_{y_x}",INT)

def OnlyTile(node):
    return Or(
        node.Equals(Int(2)),
        node.Equals(Int(3)),
        node.Equals(Int(7))
    )



g[31] = Int(7)
props = []

# Every row contains exactly one 2, one 3 and one 7
for y in range(1, 4):
    props.append(
        AllDifferent(
            g[get_key(1, y)],
            g[get_key(2, y)],
            g[get_key(3, y)],
        )
    )


# Every column contains exactly one 2, one 3 and one 7
for x in range(1, 4):
    props.append(
        AllDifferent(
            g[get_key(x, 1)],
            g[get_key(x, 2)],
            g[get_key(x, 3)],
        )
    )


props.append(
    And(
        Int(5).Equals(g[23] + g[33]),
        Int(42).Equals(g[21] * g[22] * g[31] * g[32]),
        Int(12).Equals(g[11]+g[12]+g[13]),
        LE(g[11],g[12])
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
