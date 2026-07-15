from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms


def get_key(x,y):
    return x*10+y

for s_x in range(1,5):
    for s_y in range(1,5):
        key = get_key(s_x,s_y)
        c[key] = Symbol(f"c_{s_x},{s_y}",INT)

def isValid(_node):
    return And(1<=_node,_node<=16)

props = []

for node in c.values():
    props.append(isValid(node))

props.append(
    AllDifferent(c.values())
)

# Points
props.append(
    And(
        c[22] < c[14],
        c[14] < c[31],
        c[31] < c[41],
        c[41] < c[44],
    )
)


def UP(start):
    return start-1
def DO(start):
    return start+1
def LE(start):
    return start-10
def RI(start):
    return start+10


def eqn(start,*near_val):
    ors = []
    for near in near_val:
        ors.append(
            Or(
                (c[start] + Int(1)).Equals(c[near(start)]),
            )
        )
    return Or(
        Or(
        ors
        ),
        c[start].Equals(Int(16))
    )

props.append(
    And(
        #FIRST ROW
        eqn(11,RI,DO),
        eqn(21,LE,DO),
        eqn(31,RI,DO),
        eqn(41,LE,DO),

        #SECOND ROW
        eqn(12,UP,DO,RI),
        eqn(22,UP,DO,LE),
        eqn(32,UP,DO,RI),
        eqn(42,UP,DO,LE),

        #THIRD ROW
        eqn(13,UP,DO,RI),
        eqn(23,UP,DO,RI,LE),
        eqn(33,UP,DO,RI,LE),
        eqn(43,UP,DO,LE),

        #FOURTH ROW
        eqn(14,UP,RI),
        eqn(24,UP,LE),
        eqn(34,UP,RI),
        eqn(44, UP, LE),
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
