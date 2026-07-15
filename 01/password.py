from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver




def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

d = {}
for number in range(1,5):
    for index in range(1,4):
        key = number*10+index
        d[key] = Symbol(f"d[{number}_{index}]",BOOL)

props : list[FNode] = []

# The password should be even
props.append(
    Or(
        d[43],
        d[23]
    )
)

# We cannot use the same digit three times
props.append(
    Not(Or(
        And(d[11],d[12],d[13]),
        And(d[21], d[22], d[23]),
        And(d[31], d[32], d[33]),
        And(d[41], d[42], d[43]),
    ))
)

props.append(
    Not(Or(
        And(d[11],d[12]),And(d[12],d[13]),
        And(d[21],d[22]),And(d[22],d[23]),
        And(d[31], d[32]), And(d[32], d[33]),
        And(d[41], d[42]), And(d[42], d[43]),
    ))
)

props.append(
    And(
        ExactlyOne(
            d[11],d[21],d[31],d[41],
        ),
        ExactlyOne(
            d[12], d[22], d[32], d[42],
        )
    )
)

# unique 212
props.append(
    Not(And(d[21],d[12],d[23]))
)

# Solution not unique


with Solver("msat") as solver:
    solver: MathSAT5Solver = solver
    for prop in props:
        solver.add_assertion(prop)
    if solver.solve():
        print("sat")
        print("model : ", solver.get_model())
    else:
        print("unsat")
