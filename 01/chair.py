from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms


props : list[FNode] = []

A1,A2,A3,B1,B2,B3,C1,C2,C3 = MultiSymbols("A1,A2,A3,B1,B2,B3,C1,C2,C3",BOOL)

# A does not want to sit next to C.
props.append(
    Not(Or(
        A1.And(C2),
        A2.And(C3),
        A2.And(C1),
        A3.And(C2),
    )
    )
)

# A does not want to sit one the leftmost chair.
props.append(
        Not(A1)
)

# B does not want to sit immediately to the right of C
props.append(
    Not(Or(
        C1.And(B2),
        C2.And(B3)
    ))
)

# At least one for each chair
props.append(
    And(
        ExactlyOne(
            A1,A2,A3
        ),
        ExactlyOne(
            B1,B2,B3
        ),
        ExactlyOne(
            C1,C2,C3
        )
    )
)
props.append(
    And(
        ExactlyOne(
            A1,B1,C1
        ),
    ExactlyOne(
        A2,B2,C2
    ),
        ExactlyOne(
            A3,B3,C3
        )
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
