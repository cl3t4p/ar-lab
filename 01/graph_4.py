from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

e = {}
for letter in ["a","b","c","d"]:
    for color in range(1,4):
        key = f"{letter}{color}"
        e[key] = Symbol(f"e[{key}]",BOOL)

props = []
def not_sim(let1,let2):
    return Or(
    And(e[f"{let1}1"],~e[f"{let2}1"]),
    And(e[f"{let1}2"],~e[f"{let2}2"]),
    And(e[f"{let1}3"],~e[f"{let2}3"]),
    )



props.append(
And(
    not_sim("a","b"),
    not_sim("a","c"),
    not_sim("a","d"),
    not_sim("c","b"),
    not_sim("c","d"),
)
)

props.append(
    And(
        ExactlyOne(
            e["a1"],e["a2"],e["a3"],
        ),
        ExactlyOne(
            e["b1"], e["b2"], e["b3"],
        ),
        ExactlyOne(
            e["c1"], e["c2"], e["c3"],
        ),
        ExactlyOne(
            e["d1"], e["d2"], e["d3"],
        ),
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
