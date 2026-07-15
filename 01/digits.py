from pysmt.shortcuts import *
from pysmt.fnode import FNode
from pysmt.solvers.msat import MathSAT5Solver


def MultiSymbols(symbols: str, typename) -> list[FNode]:
    syms = []
    for name in symbols.split(","):
        syms.append(Symbol(name.strip(), typename))
    return syms

d = {}
# d[number,index]
for index in range(1,3):
    for number in range(1,5):
        key = index*10+number
        d[key] = Symbol(f"d{key}",BOOL)

props : list[FNode] = []


# 1,2 one number is correct and well placed
props.append(
    Or(
        And(
            d[11],
            ~d[12],
            ~d[21],
            ~d[22]
        ),
        And(
            d[22],
            ~d[12],
            ~d[21],
            ~d[11]
        )
    )
)

# 14 nothings is correct
props.append(
    And(
        ~d[11],
        ~d[24],
        ~d[21],
        ~d[14]
    )
)

# 41 one number is correct but wrongly placed
props.append(
    Or(
        And(
            d[13],
            ~d[23],
            ~d[24],
            ~d[14]
        ),
        And(
            d[24],
            ~d[14],
            ~d[13],
            ~d[23]
        )
    )
)

props.append(
    And(
    ExactlyOne(
        d[11],d[12],d[13],d[14]
    ),
        ExactlyOne(
            d[21],d[22],d[23],d[24]
        )
    )
)

# Check if the only solution 32
props.append(
    ~And(
        d[22],d[13]
    )
)

# Solution is unique

with Solver("msat") as solver:
    solver: MathSAT5Solver = solver
    for prop in props:
        solver.add_assertion(prop)
    if solver.solve():
        print("sat")
        print("model : ", solver.get_model())
    else:
        print("unsat")
